def ips_make(orig, new):
    out = bytearray(b'PATCH'); n = len(new); i = 0
    o = bytes(orig) + bytes(max(0, n - len(orig)))
    while i < n:
        if o[i] == new[i]: i += 1; continue
        j = i
        while j < n:
            if o[j] != new[j]: j += 1; continue
            # allow small equal gaps to merge records
            k = j
            while k < n and k - j < 6 and o[k] == new[k]: k += 1
            if k < n and k - j < 6 and o[k] != new[k]: j = k
            else: break
        start = i
        if start == 0x454F46: start -= 1
        data = new[start:j]
        for p in range(0, len(data), 0xFFFF):
            ch = data[p:p + 0xFFFF]
            out += (start + p).to_bytes(3, 'big') + len(ch).to_bytes(2, 'big') + ch
        i = j
    out += b'EOF'
    return bytes(out)

