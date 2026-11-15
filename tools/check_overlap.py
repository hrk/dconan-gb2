"""Safety check: no message may overlap a known pointer table (a stub there would corrupt the table)."""
from msgset import build, SEED_TABLES, read_table
def main():
    s, m = build(); bad = 0
    for tb, ta, n, xb in SEED_TABLES:
        te = ta + 2 * len(read_table(tb, ta, n))
        for (b, a), (l, t) in m.items():
            if b == tb and a < te and a + l > ta:
                bad += 1; print('OVERLAP message %02X:%04X-%04X table %02X:%04X-%04X' % (b, a, a + l, tb, ta, te))
    print(len(m), 'messages,', bad, 'overlaps')
    return bad
if __name__ == '__main__':
    raise SystemExit(1 if main() else 0)
