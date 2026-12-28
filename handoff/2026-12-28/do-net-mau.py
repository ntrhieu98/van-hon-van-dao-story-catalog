"""Flag V4 sprites whose ink or color drifts from the approved male.

Usage: python3 handoff/2026-12-28/do-net-mau.py FRAME.png...
Standard library only. Reads 8-bit RGBA PNG. A pass still needs a check by eye.
"""
import colorsys
import struct
import sys
import zlib

MAX_BLACK = 3.0  # percent of pixels darker than the ink; the approved male has 1.0 to 1.4


def load(path):
    data = open(path, 'rb').read()
    pos, packed = 8, b''
    while pos < len(data):
        size, kind = struct.unpack('>I4s', data[pos:pos + 8])
        body = data[pos + 8:pos + 8 + size]
        if kind == b'IHDR':
            width, height, depth, color, _, _, interlace = struct.unpack('>IIBBBBB', body)
        elif kind == b'IDAT':
            packed += body
        pos += size + 12
    if (depth, color, interlace) != (8, 6, 0):
        sys.exit(f'{path}: need an 8-bit RGBA PNG without interlacing')
    raw, stride, before, pixels = zlib.decompress(packed), width * 4, bytearray(width * 4), {}
    for y in range(height):
        start = y * (stride + 1)
        mode, row = raw[start], bytearray(raw[start + 1:start + 1 + stride])
        for x in range(stride):
            a, b, c = (row[x - 4], before[x], before[x - 4]) if x > 3 else (0, before[x], 0)
            near = min((abs(b - c), 0, a), (abs(a - c), 1, b), (abs(a + b - 2 * c), 2, c))[2]
            row[x] = (row[x] + (0, a, b, (a + b) // 2, near)[mode]) & 255
        for x in range(width):
            if row[x * 4 + 3] > 200:
                pixels[x, y] = tuple(row[x * 4:x * 4 + 3])
        before = row
    return pixels


def middle(values):
    return sorted(values)[len(values) // 2]


def luma(c):
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]


bad = 0
for path in sys.argv[1:] or sys.exit(__doc__):
    art = load(path)
    if not art:
        sys.exit(f'{path}: no solid pixels')
    edge = [c for (x, y), c in art.items()
            if not {(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)} <= art.keys()]
    ink = '#%02x%02x%02x' % tuple(middle([c[i] for c in edge]) for i in range(3))
    black = 100 * sum(luma(c) < 16 for c in art.values()) / len(art)
    lit = [colorsys.rgb_to_hsv(*(v / 255 for v in c))[1] for c in art.values() if luma(c) > 60] or [0]
    bad += black > MAX_BLACK
    print(f'{"FAIL" if black > MAX_BLACK else "ok  "} black {black:4.1f}%  edge {ink}  saturation {middle(lit):.2f}  {path}')
sys.exit(bad > 0)
