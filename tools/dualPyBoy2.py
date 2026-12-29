#!/usr/bin/env python3
"""Dual-ROM PyBoy comparison tool with translation coverage logging.

GB2 (Giwaku no Gouka Ressha) version. Runs an original ROM (left) and a translated ROM (right) side by side,
feeding the same input to both. Every time the game starts reading a script message, its id (the ORIGINAL
bank:address, e.g. 0A:40D3, the same id used in translation/bNN.txt) is appended to `translation-coverage.txt`,
one id per line, once per id, across runs.

    CONAN2_ROM=original.gb python3 dualPyBoy2.py original.gb translated.gb
    python3 dualPyBoy2.py original.gb translated.gb --coverage my-run.txt --coverage-from both

Message ids are taken from msgset.py, which reads the original ROM given by $CONAN2_ROM (default: the left ROM).

Needs PyBoy >= 2.0 (uses button_press/button_release, tick(count, render, sound), hook_register),
Pillow with Tk support, and (for audio) pysdl2, which PyBoy already depends on.
"""
import argparse
import ctypes
import os
import sys
import time

from pyboy import PyBoy

# ---------------------------------------------------------------------------------------------
# Game specific constants (Meitantei Conan: Giwaku no Gouka Ressha, bank 0 code).
# 0x0F3E is the text byte fetch routine. In the translated ROM it is `JP $0061` (the redirect hook), so
# the address is executed in both ROMs. When it runs, $FFB7 = text bank and $FFB9:$FFB8 = text pointer.
# The first fetch of a message always happens at its ORIGINAL address (pointer tables are unchanged;
# in the translated ROM that is the stub), possibly after its leading {FC xx}/{FB xx} was consumed by a
# peek routine. So (bank, ptr) is looked up among message starts and start+prefix positions.
# In the translated ROM, a message reached by reading on past the previous FF is read from the relocated
# copy: those positions are found by following every stub in the translated ROM (load_copy_map), so both
# ROMs log every message. (Before Dec 2026 this needed <rom>.map next to the ROM; without it, a run logged
# from the right ROM only missed every follow-on message, e.g. 0B:766E/7725/7743 after 0B:7618.)
# ---------------------------------------------------------------------------------------------
MSG_HOOK_BANK, MSG_HOOK_ADDR = 0, 0x0F3E
VAR_BANK, VAR_LO, VAR_HI = 0xFFB7, 0xFFB8, 0xFFB9
START_IDS = {}            # (bank, addr) -> 'BB:AAAA'; filled by load_message_starts()
COPY_IDS = {}             # same for the English copies (read from the translated ROM stubs); only the right ROM uses them
JP_TEXT = {}              # 'BB:AAAA' -> rendered original Japanese
PREFIX = {}               # 'BB:AAAA' -> length of the FC/FB prefix kept in front of the stub


def load_message_starts(original_rom):
    os.environ.setdefault('CONAN2_ROM', original_rom)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from msgset import build
    from relocate import prefix_len
    from script2 import render
    _, msgs = build()
    for (b, a), (l, t) in msgs.items():
        sid = '%02X:%04X' % (b, a)
        START_IDS[(b, a)] = sid
        START_IDS.setdefault((b, a + prefix_len(t)), sid)
        PREFIX[sid] = prefix_len(t)
        JP_TEXT[sid] = render(t)
    return len(msgs)


def load_copy_map(translated_rom):
    """Where each English copy lives in the translated ROM: id -> (bank, addr). Read straight from the ROM by
    following every stub (original address + prefix = B8 bank lo hi, pointing past the same prefix in the copy),
    so no side file is needed and it can never belong to another build. <rom>.map (written by build_patch2.py),
    if present, is only cross-checked."""
    import json
    rom = open(translated_rom, 'rb').read()
    found = {}
    for (b, a), sid in START_IDS.items():
        p = PREFIX.get(sid)
        if p is None or (b, a) != (int(sid[:2], 16), int(sid[3:], 16)):
            continue                                  # only the real start entries
        o = b * 0x4000 + a - 0x4000 + p
        if o + 3 < len(rom) and rom[o] == 0xB8:
            nb, na = rom[o + 1], rom[o + 2] | rom[o + 3] << 8
            found[sid] = (nb, na - p)
    if not found:
        print('[COVERAGE] %s has no redirect stubs: is it really the translated ROM?' % translated_rom)
    path = translated_rom + '.map'
    if os.path.exists(path):
        bad = [k for k, (mb, ma, mp) in json.load(open(path)).items() if k in found and found[k] != (mb, ma)]
        if bad:
            print('[COVERAGE] %s does not match this ROM (%d ids differ): ignored, using the ROM itself' % (path, len(bad)))
    for sid, (b, a) in found.items():
        COPY_IDS[(b, a)] = sid
        COPY_IDS.setdefault((b, a + PREFIX[sid]), sid)
    return len(found)


_EN = None
def english_text(rom, sid):
    """Render the English actually stored in the translated ROM (follows the stub at the original address)."""
    global _EN
    from script2 import tokenize
    from fonttool2 import CODES
    if _EN is None: _EN = {v: k for k, v in CODES.items()}
    b, a = int(sid[:2], 16), int(sid[3:], 16)
    o = b * 0x4000 + a - 0x4000
    for _ in range(4):                                  # skip FC/FB prefix, follow B8 redirect
        if rom[o] == 0xB8:
            nb, lo, hi = rom[o + 1], rom[o + 2], rom[o + 3]; o = nb * 0x4000 + (lo | hi << 8) - 0x4000; break
        if rom[o] in (0xFB, 0xFC): o += 2; continue
        break
    try: t, _ = tokenize(rom, o, 4000)
    except Exception as ex: return '<%s>' % ex
    out = []
    for x in t:
        if x[0] == 'ch': out.append(_EN.get(x[1], '<%02X>' % x[1]))
        elif x[1] == 0xFD: out.append(' ')
        elif x[1] == 0xFF: break
        elif x[1] == 0xFE: out.append(' | ')
        elif x[1] == 0xFB: out.append('<%02X>' % x[2])
    return ''.join(out)

FRAME_TIME = 1 / 59.7275          # Game Boy frame rate
TURBO_FRAMES = 8                  # emulated frames per UI update while turbo is on

# Tk keysym -> PyBoy button name
KEY_TO_BUTTON = {
    "Up": "up", "Down": "down", "Left": "left", "Right": "right",
    "a": "a", "s": "b", "Return": "start", "KP_Enter": "start", "BackSpace": "select",
}


def norm_key(keysym):
    """Letters are case-insensitive (Shift / Caps Lock must not break Z/X or the hotkeys)."""
    return keysym.lower() if len(keysym) == 1 else keysym


# ---------------------------------------------------------------------------------------------
def parse_ids(text):
    """Ids from a coverage/revised file: one per line; blank lines and # comments are ignored."""
    ids = (line.split("#")[0].strip() for line in text.splitlines())
    return {i for i in ids if i}


class Coverage:
    """Append-only log of message ids. Ids already in the file are never written twice."""

    def __init__(self, path, revised_path):
        self.path = path
        self.seen = set()
        self.new = set()                       # ids first seen during this run
        self.revised = set()                   # ids already revised
        self.revise_notified = set()           # unrevised ids already announced during this run
        needs_newline = False
        if os.path.exists(path):
            with open(path, "rb") as f:
                raw = f.read()
            needs_newline = bool(raw) and not raw.endswith(b"\n")
            self.seen = parse_ids(raw.decode("utf-8", "replace"))
        self._fh = open(path, "a", buffering=1, encoding="utf-8")   # line buffered: survives a crash
        if needs_newline:
            self._fh.write("\n")
        if os.path.exists(revised_path):
            with open(revised_path, "rb") as f:
                self.revised = parse_ids(f.read().decode("utf-8", "replace"))

    def record(self, sid):
        """-> (is_new, to_revise). to_revise is True only the first time in a run for an unrevised id."""
        is_new = sid not in self.seen
        if is_new:
            self.seen.add(sid)
            self.new.add(sid)
            self._fh.write(sid + "\n")
        to_revise = sid not in self.revised and sid not in self.revise_notified
        if to_revise:
            self.revise_notified.add(sid)
        return is_new, to_revise

    def close(self):
        if not self._fh.closed:
            self._fh.close()


class Emu:
    """One PyBoy instance plus its input/audio/coverage state."""

    def __init__(self, name, path):
        self.name = name
        self.path = path
        # window="null": we draw frames ourselves. NOTE the null window never opens an audio
        # device, so audio is played by AudioOut below.
        self.pb = PyBoy(path, window="null", sound_emulated=True, sound_volume=100)
        self.pb.set_emulation_speed(0)         # we do the pacing; PyBoy's own limiter would sleep
        self.attached = True                   # receives user input
        self.audible = False                   # audio is being produced for this emulator
        self.coverage = None
        self.on_message = None
        self._last = None
        self._fetches = 0
        self.rom_bytes = open(path, 'rb').read()

    def attach_coverage(self, coverage, on_message=None):
        self.coverage = coverage
        self.on_message = on_message
        self.pb.hook_register(MSG_HOOK_BANK, MSG_HOOK_ADDR, self._message_hook, None)

    def _message_hook(self, _ctx):
        m = self.pb.memory
        key = (m[VAR_BANK], m[VAR_LO] | (m[VAR_HI] << 8))
        self._fetches += 1
        sid = START_IDS.get(key) or (COPY_IDS.get(key) if self.name == 'right' else None)
        if sid is None:                        # not at the start of a message
            return
        # the same message is reached at start, start+prefix (after FB xx) and, in the translated ROM, at the copy
        # after the redirect: all within a few fetches. A real repeat comes after the whole message was read.
        if sid == self._last and self._fetches <= 8:
            return
        self._last = sid; self._fetches = 0
        is_new, to_revise = self.coverage.record(sid)
        if self.on_message:
            self.on_message(self.name, sid, is_new, to_revise)

    def stop(self):
        self.pb.stop()


class AudioOut:
    """Plays one emulator's sound through SDL (what PyBoy's own window would do)."""

    def __init__(self, sample_rate=48000, volume=100):
        import sdl2
        self.sdl2 = sdl2
        self.volume = max(0, min(100, volume))
        if sdl2.SDL_InitSubSystem(sdl2.SDL_INIT_AUDIO) < 0:
            raise RuntimeError(sdl2.SDL_GetError().decode())
        self._want = sdl2.SDL_AudioSpec(sample_rate, sdl2.AUDIO_S8, 2, 512)   # keep alive
        self._have = sdl2.SDL_AudioSpec(0, 0, 0, 0)
        self.dev = sdl2.SDL_OpenAudioDevice(None, 0, self._want, self._have, 0)
        if self.dev < 2:
            raise RuntimeError(sdl2.SDL_GetError().decode())
        sdl2.SDL_PauseAudioDevice(self.dev, 0)

    def push(self, pb):
        sound = pb.sound
        if not sound.raw_buffer_head:
            return
        samples = sound.ndarray
        if self.volume != 100:
            samples = (samples.astype("int16") * self.volume // 100).astype("int8")
        data = samples.tobytes()
        queued = self.sdl2.SDL_GetQueuedAudioSize(self.dev)
        if queued > len(data) * 6:             # drifted ahead (turbo, slow UI): drop the backlog
            self.sdl2.SDL_ClearQueuedAudio(self.dev)
        self.sdl2.SDL_QueueAudio(self.dev, data, len(data))

    def clear(self):
        self.sdl2.SDL_ClearQueuedAudio(self.dev)

    def close(self):
        self.sdl2.SDL_CloseAudioDevice(self.dev)


# ---------------------------------------------------------------------------------------------
class DualRunner:
    """Everything except the GUI: two emulators, shared input, audio selection, coverage."""

    def __init__(self, left_rom, right_rom, coverage_path, revised_path, coverage_from="right",
                 audio=True, volume=100):
        self.emus = []
        try:
            self.emus.append(Emu("left", left_rom))
            self.emus.append(Emu("right", right_rom))
        except Exception:
            self.close()
            raise
        self.held = set()                      # buttons the user is holding right now
        self.last_message = None               # (emulator name, id)
        self.coverage = Coverage(coverage_path, revised_path)
        self.seq = {}; self.il = 0; self.ir = 0
        self.verbose_both = False
        for emu in self.emus:
            if coverage_from in (emu.name, "both"):
                emu.attach_coverage(self.coverage, self._on_message)
        self.audio = None
        if audio:
            try:
                self.audio = AudioOut(self.emus[0].pb.sound.sample_rate, volume)
            except Exception as ex:            # no SDL / no audio device: run silently
                print("[AUDIO] disabled: %s" % ex)
        self.audio_state = 1 if self.audio else 0     # 0 muted, 1 left, 2 right
        self._apply_audio_state()

    # -- coverage -------------------------------------------------------------------------
    def _on_message(self, who, sid, is_new, to_revise=False):
        self.last_message = (who, sid)
        seq = self.seq.setdefault(who, [])
        seq.append(sid)
        tag = 'NEW' if is_new else '   '
        color, reset = ("\033[32m", "\033[0m") if is_new else ("", "")      # green, as in dualPyBoy.py
        if who == 'left' or self.verbose_both:
            print("%s[MSG] %s %-5s %s  JP: %s%s" % (color, tag, who, sid, JP_TEXT.get(sid, '?'), reset))
        if who == 'right':
            emu = self.emus[1] if len(self.emus) > 1 else self.emus[0]
            print("%s[MSG] %s %-5s %s  EN: %s%s" % (color, tag, who, sid, english_text(emu.rom_bytes, sid), reset))
        if to_revise:
            print("\033[36m[COVERAGE] revise %s (%s ROM)\033[0m" % (sid, who))
        # both ROMs get the same input, so they must request the same messages in the same order
        l, r = self.seq.get('left', []), self.seq.get('right', [])
        while self.il < len(l) and self.ir < len(r):
            a, b = l[self.il], r[self.ir]
            if a == b:
                self.il += 1; self.ir += 1; continue
            if self.ir and b == r[self.ir - 1]:
                print("[DIVERGENCE] translated ROM shows %s AGAIN (original ROM went on to %s)" % (b, a))
                self.ir += 1; continue
            if self.il and a == l[self.il - 1]:
                print("[DIVERGENCE] original ROM shows %s again (translated ROM went on to %s)" % (a, b))
                self.il += 1; continue
            print("[DIVERGENCE] message #%d: original ROM %s, translated ROM %s" % (self.il + 1, a, b))
            print("             JP %s: %s" % (a, JP_TEXT.get(a, '?')))
            print("             JP %s: %s" % (b, JP_TEXT.get(b, '?')))
            self.il += 1; self.ir += 1

    # -- audio ----------------------------------------------------------------------------
    def _apply_audio_state(self):
        for i, emu in enumerate(self.emus):
            emu.audible = self.audio is not None and self.audio_state == i + 1
        if self.audio:
            self.audio.clear()

    def cycle_audio(self):
        if not self.audio:
            print("[AUDIO] not available")
            return
        self.audio_state = (self.audio_state + 1) % 3
        self._apply_audio_state()
        print("[AUDIO] %s" % ("muted", "left ROM", "right ROM")[self.audio_state])

    # -- input ----------------------------------------------------------------------------
    def press(self, button):
        self.held.add(button)
        for emu in self.emus:
            if emu.attached:
                emu.pb.button_press(button)

    def release(self, button):
        self.held.discard(button)
        for emu in self.emus:
            if emu.attached:
                emu.pb.button_release(button)

    def release_all(self):
        for button in list(self.held):
            self.release(button)

    def set_attached(self, index, attached):
        """Detach/re-attach input. Held buttons are released on detach and re-pressed on attach,
        so a button can never get stuck on the emulator that was detached while it was held."""
        emu = self.emus[index]
        if emu.attached == attached:
            return
        emu.attached = attached
        for button in self.held:
            (emu.pb.button_press if attached else emu.pb.button_release)(button)

    # -- emulation ------------------------------------------------------------------------
    def step(self, frames=1):
        """Advance both emulators; only the last frame is rendered. False if a ROM stopped."""
        for n in range(frames):
            last = n == frames - 1
            for emu in self.emus:
                if not emu.pb.tick(1, last, emu.audible):
                    return False
                if emu.audible and frames == 1:
                    self.audio.push(emu.pb)
        return True

    def frames(self):
        return [emu.pb.screen.image for emu in self.emus]

    # -- save states (one name -> NAME.left.state + NAME.right.state) ----------------------
    @staticmethod
    def _state_paths(base):
        for suffix in (".left.state", ".right.state", ".state"):
            if base.endswith(suffix):
                base = base[: -len(suffix)]
        return base + ".left.state", base + ".right.state"

    def save_states(self, base):
        paths = self._state_paths(base)
        for emu, path in zip(self.emus, paths):
            with open(path, "wb") as f:
                emu.pb.save_state(f)
        return paths

    def load_states(self, base):
        paths = self._state_paths(base)
        for emu, path in zip(self.emus, paths):
            with open(path, "rb") as f:
                emu.pb.load_state(f)
        self.release_all()
        return paths

    def close(self):
        for emu in self.emus:
            try:
                emu.stop()
            except Exception:
                pass
        if getattr(self, "audio", None):
            self.audio.close()
            self.audio = None
        if getattr(self, "coverage", None):
            self.coverage.close()


# ---------------------------------------------------------------------------------------------
class App:
    HELP = ("Arrows = D-pad, A = A, S = B, Enter = Start, Backspace = Select\n"
            "[M] audio: muted/left/right   [1] left input   [2] right input   [T] turbo\n"
            "[Z] save states   [L] load states   (yellow = audio, green = input attached, red = detached)")

    def __init__(self, runner, scale=3):
        import tkinter as tk
        from PIL import ImageTk
        self.tk, self.ImageTk = tk, ImageTk
        self.runner = runner
        self.scale = scale
        self.turbo = False
        self.paused = False                    # True while a file dialog is open
        self.closing = False
        self.pending_release = {}              # keysym -> after() id (autorepeat debounce)
        self.dirty_title = True

        self.root = tk.Tk()
        self.root.title("PyBoy Dual-ROM Comparison Tool")
        w, h = 160 * scale, 144 * scale
        frame = tk.Frame(self.root, bg="black")
        frame.pack(padx=10, pady=10)
        self.audio_frames, self.input_frames, self.canvases, self.items, self.photos = [], [], [], [], [None, None]
        for col in range(2):
            outer = tk.Frame(frame, bg="grey", bd=4)
            outer.grid(row=0, column=col, padx=10)
            inner = tk.Frame(outer, bg="green", bd=4)
            inner.pack()
            canvas = tk.Canvas(inner, width=w, height=h, bg="black", highlightthickness=0)
            canvas.pack()
            self.items.append(canvas.create_image(0, 0, anchor=tk.NW))    # created once, updated per frame
            self.audio_frames.append(outer)
            self.input_frames.append(inner)
            self.canvases.append(canvas)
        self.status = tk.Label(self.root, text="", font=("Courier", 10))
        self.status.pack()
        tk.Label(self.root, text=self.HELP, justify=tk.CENTER, font=("Arial", 9)).pack(pady=5)

        self.root.bind("<KeyPress>", self.on_key_press)
        self.root.bind("<KeyRelease>", self.on_key_release)
        self.root.bind("<FocusOut>", lambda e: runner.release_all())
        self.root.protocol("WM_DELETE_WINDOW", self.close)
        self.refresh_borders()
        self.next_time = time.perf_counter()
        self.loop()

    # -- helpers --------------------------------------------------------------------------
    def refresh_borders(self):
        r = self.runner
        for i in range(2):
            self.audio_frames[i].config(bg="yellow" if r.emus[i].audible else "grey")
            self.input_frames[i].config(bg="green" if r.emus[i].attached else "red")

    def update_status(self):
        cov = self.runner.coverage
        last = self.runner.last_message
        self.status.config(text="coverage: %d new this run / %d total in %s   last: %s%s" % (
            len(cov.new), len(cov.seen), os.path.basename(cov.path),
            last[1] if last else "-", "   [TURBO]" if self.turbo else ""))

    # -- input ----------------------------------------------------------------------------
    def on_key_press(self, event):
        key = norm_key(event.keysym)
        # X11 autorepeat sends KeyRelease+KeyPress pairs: cancel the pending release instead.
        if key in self.pending_release:
            self.root.after_cancel(self.pending_release.pop(key))
            return
        r = self.runner
        if key == "m":
            r.cycle_audio(); self.refresh_borders()
        elif key in ("1", "2"):
            i = int(key) - 1
            r.set_attached(i, not r.emus[i].attached)
            self.refresh_borders()
            print("[INPUT] %s ROM input attached: %s" % (r.emus[i].name, r.emus[i].attached))
        elif key == "t":
            self.turbo = not self.turbo
            r.audio and r.audio.clear()
        elif key == "z":
            self.with_dialog(self.save_states)
        elif key == "l":
            self.with_dialog(self.load_states)
        elif key in KEY_TO_BUTTON:
            r.press(KEY_TO_BUTTON[key])
        self.update_status()

    def on_key_release(self, event):
        key = norm_key(event.keysym)
        if key in KEY_TO_BUTTON:
            self.pending_release[key] = self.root.after(15, self._do_release, key)

    def _do_release(self, key):
        self.pending_release.pop(key, None)
        self.runner.release(KEY_TO_BUTTON[key])

    # -- states ---------------------------------------------------------------------------
    def with_dialog(self, fn):
        self.paused = True
        self.runner.release_all()
        try:
            fn()
        except Exception as ex:
            print("[ERROR] %s" % ex)
        finally:
            self.paused = False
            self.next_time = time.perf_counter()

    def save_states(self):
        from tkinter import filedialog
        base = filedialog.asksaveasfilename(
            defaultextension=".state", title="Save state (writes NAME.left.state and NAME.right.state)",
            filetypes=[("PyBoy state", "*.state"), ("All files", "*.*")])
        if base:
            print("[SAVE] %s" % ", ".join(self.runner.save_states(base)))

    def load_states(self):
        from tkinter import filedialog
        base = filedialog.askopenfilename(
            title="Load state (pick NAME.left.state or NAME.right.state; both are loaded)",
            filetypes=[("PyBoy state", "*.state"), ("All files", "*.*")])
        if base:
            print("[LOAD] %s" % ", ".join(self.runner.load_states(base)))

    # -- main loop ------------------------------------------------------------------------
    def loop(self):
        if self.closing:
            return
        if not self.paused:
            n = TURBO_FRAMES if self.turbo else 1
            if not self.runner.step(n):
                print("[INFO] emulation stopped by ROM")
                self.close()
                return
            for i, img in enumerate(self.runner.frames()):
                if self.scale != 1:
                    img = img.resize((160 * self.scale, 144 * self.scale), 0)   # 0 = NEAREST
                self.photos[i] = self.ImageTk.PhotoImage(img)                     # keep a reference
                self.canvases[i].itemconfig(self.items[i], image=self.photos[i])
            if self.runner.last_message != getattr(self, "_shown", None):
                self._shown = self.runner.last_message
                self.update_status()
        now = time.perf_counter()
        if self.turbo:
            delay = 1
            self.next_time = now
        else:
            self.next_time += FRAME_TIME
            if self.next_time < now - 0.25:    # fell far behind: do not try to catch up
                self.next_time = now
            delay = max(1, int((self.next_time - now) * 1000))
        self.root.after(delay, self.loop)

    def close(self):
        if self.closing:
            return
        self.closing = True
        self.runner.close()
        self.root.destroy()

    def run(self):
        self.root.mainloop()


# ---------------------------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser(description="Dual-ROM PyBoy comparison tool with translation coverage")
    ap.add_argument("left_rom", help="original ROM")
    ap.add_argument("right_rom", help="translated ROM")
    ap.add_argument("--coverage", default="translation-coverage.txt",
                    help="file the BB:AAAA message ids are appended to (default: %(default)s)")
    ap.add_argument("--revised", default="translation-revised.txt",
                    help="file the revised BB:AAAA message ids are read from (default: %(default)s)")
    ap.add_argument("--coverage-from", choices=("right", "left", "both"), default="both",
                    help="which ROM's message reads are logged (default: both)")
    ap.add_argument("--scale", type=int, default=3, help="window zoom factor (default 3)")
    ap.add_argument("--no-audio", action="store_true", help="do not open an audio device")
    ap.add_argument("--volume", type=int, default=100, help="audio volume 0-100")
    args = ap.parse_args()
    n = load_message_starts(args.left_rom)
    print("[COVERAGE] %d known messages, %d English copy entry points" % (n, load_copy_map(args.right_rom)))
    runner = DualRunner(args.left_rom, args.right_rom, args.coverage, args.revised, args.coverage_from,
                        audio=not args.no_audio, volume=args.volume)
    try:
        App(runner, max(1, args.scale)).run()
    finally:
        runner.close()


if __name__ == "__main__":
    main()
