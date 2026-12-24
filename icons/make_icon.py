#!/usr/bin/env python3
"""Windows 95 style "Screenshots" icon: two photos and a camera, hand-placed pixels."""
import os
import struct
import sys
import zlib

OUT = os.path.dirname(os.path.abspath(__file__))
PAL = {'K': '000000', 'D': '808080', 'L': 'C0C0C0', 'W': 'FFFFFF', 'r': '800000',
       'R': 'FF0000', 'o': '808000', 'Y': 'FFFF00', 'g': '008000', 'G': '00FF00',
       't': '008080', 'C': '00FFFF', 'n': '000080', 'B': '0000FF'}

ICON16 = """
....DDDDDDDDDDDK
....DWWWWWWWWWWK
....DWBBBBBBBBWK
DDDDDDDDDDDKBBWK
DWWWWWWWWWWKBBWK
DWCCCCCYYCWKBBWK
DWCCCCCYYCWKggWK
DWCCGCCCCCWKggWK
DWCGGGCCCCWKWWWK
DWGGGggKKKKKKKKK
DWGGKKKWWWKKRRK.
DWggKWWKKKWWWWLK
DWWWKWKWCnKLLLDK
KKKKKWKCBnKLLLDK
....KWLKKKLDDDDK
....KKKKKKKKKKKK
"""

FRONT32 = """
CCCCCCCCCCCCCCCCCC
CCCCCCCCCCCCYYYCCC
CCCWWCCCCCCYWYYYCC
CCWWWWWCCCCYYYYYCC
CCCCCCCCCCCYYYYYCC
CCCCCCCCCCCCYYYCCC
CCCCCGGGCCCCCCCCCC
CCCGGGGGGGCCCCCCCg
CCGGGGGgGgggCCCggg
CGGGGgGggggggggggg
GGGgGggggggggggggg
GgGggggggggggggggg
gggggggggggggggggg
"""
CAM32 = """
....KKKKKKKK.......
...KWWWWWWWLK.KKK..
.KKKWLLLLLLDKKRRrK.
KWWWWWWWWWWWWWWWWWK
KWLLLLKKKKKLLLYYLDK
KWLLLKnnnnnKLLLLLDK
KWDDKnnWCnnnKDDDDDK
KWDDKnWCBnnnKDDDDDK
KWDDKnCBBnBnKDDDDDK
KWDDKnnnnBBnKDDDDDK
KWLLLKnnnnnKLLLLLDK
KWLLLLKKKKKLLLLLLDK
KLDDDDDDDDDDDDDDDDK
KKKKKKKKKKKKKKKKKKK
"""

FRONT48 = """
CCCCCCCCCCCCCCCCCCCCCCCCCCCC
CCCCCCCCCCCCCCCCCCCCCCCCCCCC
CCCCCCCCCCCCCCCCCCCCYYYCCCCC
CCCCCWWWCCCCCCCCCCYYYYYYYCCC
CCCWWWWWWWCCCCCCCCYWWYYYYCCC
CCWWWWWWWWWWCCCCCYYWYYYYYYCC
CCCCCCCCCCCCCCCCCYYYYYYYYYCC
CCCCCCCCCCCCCCCCCYYYYYYYYYCC
CCCCCCCCCCCCCCCCCCYYYYYYYCCC
CCCCCCCCCCCCCCCCCCYYYYYYYCCC
CCCCCCCGGGGCCCCCCCCCYYYCCCCC
CCCCCGGGGGGGGCCCCCCCCCCCCCCC
CCCCGGGGGGGGGgggCCCCCCCCCCgg
CCCGGGGGGGGGgGggggCCCCCCgggg
CCGGGGGGGGGgGgggggCCCCgggggg
CGGGGGGGGgGggggggggggggggggg
GGGGGGGGgGgggggggggggggggggg
GGGGGGgGgggggggggggggggggggg
GGGGgGgggggggggggggggggggggg
GGgGgggggggggggggggggggggggg
gggggggggggggggggggggggggggg
"""
CAM48 = """
.......KKKKKKKKKK...........
......KWWWWWWWWWLK..........
.....KWLLLLLLLLLLDK..KKKKK..
.KKKKKWLLLLLLLLLLDKKKRRRrKK.
KWWWWWWWWWWWWWWWWWWWWWWWWWDK
KWLLLLLLLKKKKKKLLLLLLLLLLLDK
KWLLLLLKKLLLLDKKLLLLKKKKKLDK
KWLLLLKLLKKKKKDDKLLLKWYYKLDK
KWLLLKLLKnnnnnKDDKLLKKKKKLDK
KWLLLKLKnnWWnnnKDKLLLLLLLLDK
KWDDKLKnnWWCnnnnKDKDDDDDDDDK
KWDDKLKnnWCBnnnnKDKDDDDDDDDK
KWDDKLKnnnBBnnBnKDKDDDDDDDDK
KWDDKLKnnnnnnBBnKDKDDDDDDDDK
KWLLLKLKnnnnBBnKDKLLLLLLLLDK
KWLLLKDDKnnnnnKDDKLLLLLLLLDK
KWLLLLKDDKKKKKDDKLLLLLLLLLDK
KWLLLLLKKDDDDDKKLLLLLLLLLLDK
KWLLLLLLLKKKKKLLLLLLLLLLLLDK
KDDDDDDDDDDDDDDDDDDDDDDDDDDK
KKKKKKKKKKKKKKKKKKKKKKKKKKKK
"""


def rows(art):
    r = art.split()
    assert all(len(x) == len(r[0]) for x in r), [(i, len(x)) for i, x in enumerate(r)]
    return r


def put(px, art, x0, y0):
    for y, row in enumerate(rows(art)):
        for x, c in enumerate(row):
            if c != '.':
                px[y0 + y][x0 + x] = c


def frame(px, x0, y0, w, h):
    """White photo card: grey light edge top-left, black outline right/bottom."""
    for y in range(h):
        for x in range(w):
            c = 'K' if x == w - 1 or y == h - 1 else 'D' if x == 0 or y == 0 else 'W'
            px[y0 + y][x0 + x] = c


def photo(px, x0, y0, border, art):
    r = rows(art)
    frame(px, x0, y0, len(r[0]) + 2 * border, len(r) + 2 * border)
    put(px, art, x0 + border, y0 + border)


def evening(art):
    """The rear photo: same size, deep blue sky, hill rising at the right."""
    r = rows(art)
    w, h = len(r[0]), len(r)
    top = [h - 1 - h // 3 - (x - w * 3 // 4) // 2 for x in range(w)]
    return '\n'.join(''.join('g' if y >= top[x] else 'B' for x in range(w)) for y in range(h))


def blank(n):
    return [['.'] * n for _ in range(n)]


def icon16():
    return rows(ICON16)


def icon32():
    px = blank(32)
    photo(px, 8, 0, 3, evening(FRONT32))
    photo(px, 0, 6, 3, FRONT32)
    put(px, CAM32, 13, 18)
    return px


def icon48():
    px = blank(48)
    photo(px, 12, 0, 4, evening(FRONT48))
    photo(px, 0, 9, 4, FRONT48)
    put(px, CAM48, 20, 27)
    return px


def scale(px, k):
    return [[c for c in row for _ in range(k)] for row in px for _ in range(k)]


def write_png(path, px):
    """RGBA PNG with the standard library only."""
    w, h = len(px[0]), len(px)
    raw = b''.join(b'\0' + b''.join(
        bytes(4) if c == '.' else bytes.fromhex(PAL[c]) + b'\xff' for c in row) for row in px)

    def chunk(kind, data):
        return (struct.pack('>I', len(data)) + kind + data
                + struct.pack('>I', zlib.crc32(kind + data)))
    with open(path, 'wb') as f:
        f.write(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 6, 0, 0, 0))
                + chunk(b'IDAT', zlib.compress(raw, 9)) + chunk(b'IEND', b''))


def svg(px):
    n = len(px)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{n}" height="{n}" '
           f'viewBox="0 0 {n} {n}" shape-rendering="crispEdges">']
    for y, row in enumerate(px):
        x = 0
        while x < n:
            e = x
            while e < n and row[e] == row[x]:
                e += 1
            if row[x] != '.':
                out.append(f'<rect x="{x}" y="{y}" width="{e - x}" height="1" fill="#{PAL[row[x]]}"/>')
            x = e
    return '\n'.join(out + ['</svg>', ''])


def main():
    icons = {16: icon16(), 32: icon32(), 48: icon48()}
    for n, px in icons.items():
        assert len(px) == n and all(len(row) == n for row in px)
        write_png(f'{OUT}/icon-{n}.png', px)
    write_png(f'{OUT}/icon-256.png', scale(icons[32], 8))
    with open(f'{OUT}/screenshots.svg', 'w') as f:
        f.write(svg(icons[32]))
    if len(sys.argv) > 1:  # optional contact sheet for checking
        sheet = [['L' if y < 410 else 't' if x < 610 else 'W' for x in range(1220)] for y in range(500)]
        for i, (n, px) in enumerate(icons.items()):
            big = [''.join(r) for r in scale(px, 384 // n)]
            put(sheet, '\n'.join(big), 10 + i * 405, 12)
            small = '\n'.join(''.join(r) for r in px)
            for ox in (20, 630):
                put(sheet, small, ox + i * 80, 430)
        write_png(sys.argv[1], sheet)


if __name__ == '__main__':
    main()
