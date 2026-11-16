"""Small 1-px-stroke capitals (5x7, 'I' 3 wide) for graphic headers, matching the thin kana of the original headers."""
G = {
 'P': ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
 'R': ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
 'O': [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
 'F': ["#####", "#....", "#....", "####.", "#....", "#....", "#...."],
 'I': ["###", ".#.", ".#.", ".#.", ".#.", ".#.", "###"],
 'L': ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
 'E': ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
 'C': [".###.", "#...#", "#....", "#....", "#....", "#...#", ".###."],
 'U': ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
 'T': ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
}
def render(word, width, top=0):
    """-> 8 rows of `width` pixels (0/1), word centred."""
    w = sum(len(G[c][0]) for c in word) + len(word) - 1
    x = (width - w) // 2
    rows = [[0] * width for _ in range(8)]
    for c in word:
        for y, line in enumerate(G[c]):
            for i, ch in enumerate(line):
                if ch == '#': rows[top + y][x + i] = 1
        x += len(G[c][0]) + 1
    return rows
def to_tiles(rows):
    """8 x (8n) bitmap -> n tiles, colour 3 (both planes)."""
    n = len(rows[0]) // 8; out = []
    for t in range(n):
        b = bytearray()
        for y in range(8):
            v = 0
            for x in range(8):
                if rows[y][8 * t + x]: v |= 0x80 >> x
            b += bytes([v, v])
        out.append(bytes(b))
    return out
if __name__ == '__main__':
    for w in ('PROFILE', 'CULPRIT'):
        for r in render(w, 48): print(''.join('#' if v else '.' for v in r))
