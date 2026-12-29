#!/usr/bin/env python3
"""Build the English GB2 ROM + IPS patch.
usage: CONAN2_ROM=original.gb python3 build_patch2.py [translation_dir] [out_rom] [out_ips]

1. read the original ROM (must match the known SHA-1) and the confirmed message set (msgset.py)
2. read translation/*.txt; for each translated message: encode with fonttool2, validate against the JP
   (rows <= 12 glyphs, identical non-layout control codes, no mark-drawing codes, same leading FC/FB prefix)
3. relocate.build(): expand to 512 KB, redirect hook, copy messages to banks 0x10+, stubs at the originals
4. fonttool2.apply_font(); header + global checksum; write ROM and IPS
Any ERROR line means the build is not releasable (the ROM is still written, with those messages left in JP)."""
import os, sys, re, glob, hashlib
from msgset import build as msgbuild, off
from relocate import build as relocate, fix_header, prefix_len
from translate2 import from_lines, check
from fonttool2 import encode, apply_font
from ips import ips_make

SHA1 = '125db863bad5d48033d0bf94ed808b2b8d34ca2f'
HDR = re.compile(r'^--- ([0-9A-F]{2}):([0-9A-F]{4}) ---')

def read_translations(tdir):
    """-> {(bank, addr): (file, lineno, [lines])} for non-TODO blocks"""
    out = {}
    for path in sorted(glob.glob(os.path.join(tdir, '*.txt'))):
        cur = None
        for n, raw in enumerate(open(path, encoding='utf-8').read().split('\n'), 1):
            line = raw.rstrip('\r')
            m = HDR.match(line)
            if m:
                cur = (int(m.group(1), 16), int(m.group(2), 16))
                if cur in out: raise SystemExit('ERROR %s:%d duplicate block %02X:%04X' % (path, n, *cur))
                out[cur] = (path, n, []); continue
            if cur is None or line.startswith('#'): continue
            out[cur][2].append(line)
    res = {}
    for k, (p, n, lines) in out.items():
        while lines and lines[-1].strip() == '': lines.pop()
        while lines and lines[0].strip() == '': lines.pop(0)
        if not lines or (len(lines) == 1 and lines[0].strip() == 'TODO'): continue
        res[k] = (p, n, lines)
    return res

def main(tdir='../translation', out_rom='../build/conan2_en.gb', out_ips='../build/conan2_en.ips'):
    rom_path = os.environ.get('CONAN2_ROM', 'conan2.gb')
    orig = open(rom_path, 'rb').read()
    if hashlib.sha1(orig).hexdigest() != SHA1: raise SystemExit('ERROR: %s is not the expected original ROM' % rom_path)
    import check_overlap
    if check_overlap.main(): raise SystemExit('ERROR: a message overlaps a pointer table (see above)')
    seeds, msgs = msgbuild()
    tr = read_translations(tdir)
    new = {}; errors = 0; warnings = 0
    for k, (path, n, lines) in sorted(tr.items()):
        where = '%s:%d %02X:%04X' % (os.path.basename(path), n, *k)
        if k not in msgs: print('ERROR', where, 'unknown message id'); errors += 1; continue
        l, jp = msgs[k]
        try: data = from_lines(lines, encode)
        except KeyError as e: print('ERROR', where, 'unsupported character %r' % e.args[0]); errors += 1; continue
        except ValueError as e: print('ERROR', where, 'bad control code: %s' % e); errors += 1; continue
        p = prefix_len(jp)
        if data[:p] != bytes(orig[off(*k):off(*k) + p]):
            print('ERROR', where, 'message must start with the same {FC ..}/{FB ..} codes as the JP'); errors += 1; continue
        if l < p + 4: print('ERROR', where, 'message is too short to relocate; leave it TODO'); errors += 1; continue
        from msgset import is_split
        if is_split(jp):                 # first part of a message cut at an inner entry point: runs on, no FF
            errs, warns = check(jp, data); data = data[:-1]
        else:
            errs, warns = check(jp, data)
        for e in errs: print('ERROR', where, e)
        for w in warns: print('warn ', where, w)
        warnings += len(warns)
        if errs: errors += len(errs); continue
        new[k] = data
    R, placed, end = relocate(orig, msgs, new)
    apply_font(R)
    import nondialogue2
    free = 0x61
    while R[free] != 0xFF or any(R[free:0x100][k] != 0xFF for k in range(0, 0x100 - free)): free += 1
    nondialogue2.apply(R, free)
    import gfxpatch
    gfxpatch.apply(R, 0x7982)
    gfxpatch.apply_headers(R)
    import make_title                      # English title under the logo (fonts/layout in make_title.py)
    make_title.apply(R)
    gfxpatch.apply0(R)
    fix_header(R)
    open(out_rom, 'wb').write(R)
    # message map for dualPyBoy2: id -> [bank of the copy, address of the copy, prefix length]
    import json
    json.dump({'%02X:%04X' % k: [v[0], v[1], prefix_len(msgs[k][1])] for k, v in placed.items()},
              open(out_rom + '.map', 'w'), indent=0)
    open(out_ips, 'wb').write(ips_make(orig, R))
    used = (end[0] - 0x10) * 0x4000 + (end[1] - 0x4000)
    print('translated %d / %d messages | %d errors, %d warnings | text uses banks 10-%02X (%d KB of 256 KB) | %s, %s (%d bytes)'
          % (len(new), len(msgs), errors, warnings, end[0], used // 1024, out_rom, out_ips, os.path.getsize(out_ips)))
    return errors

if __name__ == '__main__':
    sys.exit(1 if main(*sys.argv[1:]) else 0)
