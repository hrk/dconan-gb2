"""ROM expansion + text redirect (GB2).

Mechanism: bank0 fetch routine 0x0F3E is replaced by JP $0061 (free space 0x0061-0x00FF).
The new fetch treats code B8 as REDIRECT: B8 bank lo hi -> text pointer ($FFB7/$FFB8/$FFB9) := (bank, hi:lo).
Every original message keeps its leading FC/FB prefix (so the routines that peek at the first token still
work) followed by B8 bank lo hi pointing past the same prefix in the relocated copy. Relocated messages
keep their original order inside each contiguous run, so code that continues past an FF still works.
No pointer table is rewritten."""
REDIRECT = 0xB8
FETCH_AT = 0x0F3E
HOOK_AT = 0x0061
HOOK = bytes.fromhex(
    'E5'          # push hl
    'F0B8 6F F0B9 67 F0B7 EA0021'   # 0062: hl=(B9:B8), switch to text bank
    '2A FEB8 200B'                  # ld a,(hl+); cp $B8; jr nz,+11
    '2A E0B7 2A E0B8 7E E0B9 18E5'  # redirect: bank, lo, hi; jr 0062
    '47 7D E0B8 7C E0B9 F08E EA0021 78 E1 C9')  # store ptr, restore bank, ret
ORIG_FETCH = bytes.fromhex('E5F0B86FF0B967F0B7EA00212A47')
# Code that sets only the text ADDRESS ($FFB8/9) to a hardcoded message, relying on the text bank still being 0B.
# After a redirect $FFB7 holds a relocated bank, so these are replaced by CALL helper (helper also sets $FFB7).
# (site, bank, addr): original bytes at site = 3E lo E0 B8 3E hi E0 B9 (8 bytes) -> CD helper + 5 x NOP.
ADDR_ONLY_SITES = [(0x29E6, 0x0B, 0x580E),   # tutorial: continue with 0B:580E
                   (0x2AAE, 0x0B, 0x5856)]   # tutorial: continue with 0B:5856

def fix_header(R):
    c = 0
    for i in range(0x134, 0x14D): c = (c - R[i] - 1) & 0xFF
    R[0x14D] = c
    g = (sum(R) - R[0x14E] - R[0x14F]) & 0xFFFF
    R[0x14E] = g >> 8; R[0x14F] = g & 0xFF

def prefix_len(t):
    """bytes of leading FC xx / FB xx tokens (what the peek routines may consume)."""
    n = 0
    for x in t:
        if x[0] == 'c' and x[1] in (0xFB, 0xFC): n += len(x) - 1
        else: break
    return n

def runs_of(msgs):
    """group {(bank,addr): (len, toks)} into contiguous runs [(bank, [(addr,len,toks),...])]."""
    runs = []
    for (b, a) in sorted(msgs):
        l, t = msgs[(b, a)]
        if runs and runs[-1][0] == b and runs[-1][1][-1][0] + runs[-1][1][-1][1] == a:
            runs[-1][1].append((a, l, t))
        else:
            runs.append((b, [(a, l, t)]))
    return runs

def build(orig, msgs, new_bytes=None, first_bank=0x10, nbanks=32, bank_end=0x8000):
    """orig: original ROM bytes; msgs: {(bank,addr): (len, toks)};
    new_bytes: {(bank,addr): bytes} replacement content (full message incl. prefix and FF), default = original."""
    from script2 import detokenize
    assert len(orig) == 0x40000
    R = bytearray(orig) + bytearray(b'\xFF' * (nbanks * 0x4000 - len(orig)))
    R[0x148] = {16: 3, 32: 4}[nbanks]
    assert bytes(R[FETCH_AT:FETCH_AT + len(ORIG_FETCH)]) == ORIG_FETCH, 'fetch routine not as expected'
    assert all(x == 0xFF for x in R[HOOK_AT:HOOK_AT + len(HOOK)]), 'hook area not free'
    R[HOOK_AT:HOOK_AT + len(HOOK)] = HOOK
    R[FETCH_AT:FETCH_AT + 3] = bytes([0xC3, HOOK_AT & 0xFF, HOOK_AT >> 8])
    helper_at = HOOK_AT + len(HOOK)
    for site, tbank, taddr in ADDR_ONLY_SITES:
        lo, hi = taddr & 0xFF, taddr >> 8
        orig_code = bytes([0x3E, lo, 0xE0, 0xB8, 0x3E, hi, 0xE0, 0xB9])
        assert bytes(R[site:site + 8]) == orig_code, 'unexpected code at %04X' % site
        helper = bytes([0x3E, tbank, 0xE0, 0xB7, 0x3E, lo, 0xE0, 0xB8, 0x3E, hi, 0xE0, 0xB9, 0xC9])
        assert helper_at + len(helper) <= 0x100 and all(x == 0xFF for x in R[helper_at:helper_at + len(helper)])
        R[helper_at:helper_at + len(helper)] = helper
        R[site:site + 8] = bytes([0xCD, helper_at & 0xFF, helper_at >> 8, 0, 0, 0, 0, 0])
        helper_at += len(helper)
    bank, pos = first_bank, 0x4000
    placed = {}
    def put(data):
        nonlocal bank, pos
        o = bank * 0x4000 + pos - 0x4000
        R[o:o + len(data)] = data
        pos += len(data)
    for b, run in runs_of(msgs):
        for idx, (a, l, t) in enumerate(run):
            data = (new_bytes or {}).get((b, a)) or bytes(orig[b * 0x4000 + a - 0x4000: b * 0x4000 + a - 0x4000 + l])
            from msgset import is_split
            assert data[-1] == 0xFF or is_split(t)
            assert len(data) <= 0x4000 - 4, 'message too long for a bank %02X:%04X' % (b, a)
            if pos + len(data) > bank_end - 4:
                # does not fit: start a new bank. Inside a run, chain the previous copy to this one with a redirect
                # placed right after the previous FF (for code that continues reading past an FF).
                nb = bank + 1
                if nb >= nbanks: raise ValueError('out of ROM space')
                if idx > 0:
                    assert pos + 4 <= bank_end
                    put(bytes([REDIRECT, nb, 0x00, 0x40]))
                bank, pos = nb, 0x4000
            p = prefix_len(t)
            so = b * 0x4000 + a - 0x4000
            assert data[:p] == bytes(orig[so:so + p]), 'prefix changed %02X:%04X' % (b, a)
            tgt = pos + p
            stub = bytes(orig[so:so + p]) + bytes([REDIRECT, bank, tgt & 0xFF, tgt >> 8])
            if len(stub) > l:   # too short to redirect (e.g. 'FE FF'): must stay unchanged in place
                assert data == bytes(orig[so:so + l]), 'message %02X:%04X too short to redirect but changed' % (b, a)
            else:
                R[so:so + len(stub)] = stub
            placed[(b, a)] = (bank, pos)
            put(data)
        # reserve room so a later split inside the next run always has space for its 4-byte redirect
        if pos > bank_end - 4: bank, pos = bank + 1, 0x4000
    fix_header(R)
    return R, placed, (bank, pos)
