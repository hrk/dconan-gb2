"""GB2 (Giwaku no Gouka Ressha) character table.
Text code -> (glyph index, mark) per bank0 routine 0x0E6F; glyph g is at bank2:0x4C40+16*g (file 0x8C40).
mark: '' none, '゛' dakuten, '゜' handakuten (drawn as a separate tile on the row above)."""
GLYPH = {}
for i in range(10): GLYPH[i] = str(i)
for i in range(26): GLYPH[0x0A + i] = chr(ord('A') + i)
for g, ch in zip(range(0x24, 0x40), 'ー・！（）？、。　＋『』．～’”《》×○ｚｓ［］人大日入'):
    GLYPH[g] = ch
SEQ = ('ぁぃぅぇぉゃゅょっあいうえおなにぬねのまみむめもやゆよらりるれろわんを'
       'かきくけこさしすせそたちつてとはひふへほァィゥェォャュョッアイウエオナニヌネノ'
       'マミムメモヤユヨラリルレロワンヲカキクケコサシスセソタチツテトハヒフヘホ')
for i, ch in enumerate(SEQ): GLYPH[0x50 + i] = ch
VOICED = dict(zip('かきくけこさしすせそたちつてとはひふへほカキクケコサシスセソタチツテトハヒフヘホ',
                  'がぎぐげござじずぜぞだぢづでどばびぶべぼガギグゲゴザジズゼゾダヂヅデドバビブベボ'))
SEMI = dict(zip('はひふへほハヒフヘホ', 'ぱぴぷぺぽパピプペポ'))

def code_to_glyph(c):
    if c < 0x14: return (c + 0xAA) & 0xFF, '゛'
    if c < 0x19: return c + 0xA5, '゜'
    if c < 0x58: return c + 0x30, ''
    if c < 0x6C: return c + 0x1B, '゛'
    if c < 0x71: return c + 0x16, '゜'
    if c < 0xC0: return (c - 0x78) & 0xFF, ''
    return c - 0x39, ''

def char(c):
    g, m = code_to_glyph(c)
    ch = GLYPH.get(g)
    if ch is None: return None
    if m == '゛': return VOICED.get(ch)
    if m == '゜': return SEMI.get(ch)
    return ch
