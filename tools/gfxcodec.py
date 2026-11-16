#!/usr/bin/env python3
"""GB2 tile graphics codec (bank0 routine 0x087B; output buffer per tile $C880, destination $C8A0/1).

Block: [n] [mode bytes: ceil((n+1)/4)]  [tile data...]      -> n+1 tiles of 16 bytes
  (the routine skips ((n>>2)&0x3F)+1 bytes after the header, which equals ceil((n+1)/4) for n < 256)
mode per tile = 2 bits, MSB first in each mode byte:
  0: 16 zero bytes
  1: 16 raw bytes
  2: 16-bit mask = data[0] | data[1]<<8, bit 15 -> byte 0 ... bit 0 -> byte 15; a set bit takes the next data byte,
     a clear bit gives 0
  3: as 2, then for j in 0..13 (sequential): b[j+2] ^= b[j]  (each pixel row XOR the row above)"""

def decode(R, off):
    n = R[off] + 1
    mlen = ((R[off] >> 2) & 0x3F) + 1
    modes = R[off + 1: off + 1 + mlen]
    p = off + 1 + mlen
    out = bytearray()
    for i in range(n):
        mode = (modes[i // 4] >> (6 - 2 * (i % 4))) & 3
        if mode == 0:
            t = bytearray(16)
        elif mode == 1:
            t = bytearray(R[p:p + 16]); p += 16
        else:
            mask = R[p] | R[p + 1] << 8; p += 2
            t = bytearray(16)
            for k in range(16):
                if mask & (0x8000 >> k): t[k] = R[p]; p += 1
            if mode == 3:
                for j in range(14): t[j + 2] ^= t[j]
        out += t
    return bytes(out), p - off          # data, compressed size

def _masked(t):
    mask = 0; data = bytearray()
    for k in range(16):
        if t[k]: mask |= 0x8000 >> k; data.append(t[k])
    return bytes([mask & 0xFF, mask >> 8]) + bytes(data)

def encode(data):
    assert len(data) % 16 == 0 and 0 < len(data) <= 256 * 16
    n = len(data) // 16
    modes = bytearray((n + 3) // 4); body = bytearray()
    for i in range(n):
        t = data[16 * i:16 * i + 16]
        if not any(t):
            mode, enc = 0, b''
        else:
            d = bytearray(t)
            # inverse of the sequential XOR: d[j+2] = t[j+2] ^ t[j]
            d = bytearray(t[:2]) + bytearray(t[j + 2] ^ t[j] for j in range(14))
            cands = [(16, 1, bytes(t)), (len(_masked(t)), 2, _masked(t)), (len(_masked(d)), 3, _masked(d))]
            size, mode, enc = min(cands, key=lambda c: (c[0], c[1]))
        modes[i // 4] |= mode << (6 - 2 * (i % 4))
        body += enc
    return bytes([n - 1]) + bytes(modes) + bytes(body)

if __name__ == '__main__':
    import random
    rnd = random.Random(1)
    for trial in range(200):
        n = rnd.randint(1, 64)
        data = bytes(rnd.choice([0, 0, 0, rnd.randint(0, 255)]) for _ in range(16 * n))
        enc = encode(data); dec, size = decode(enc, 0)
        assert dec == data and size == len(enc), trial
    print('round-trip OK')
