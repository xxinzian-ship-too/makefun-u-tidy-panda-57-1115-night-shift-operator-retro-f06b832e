"""Night Shift Operator: retro-futuristic mission patch (1024x1024 PNG). handwritten dec17

A high-contrast circular mission patch: a headset operator silhouette
under a crescent moon and orbit ring, stars, and crisp block lettering
reading NIGHT SHIFT and 03:00. Drawn with a small standard-library
rasteriser (2x supersampled) and written as entry.png into
$MAKEFUN_OUTPUT_DIR.
"""

import os
import struct
import zlib

S = 2
W = H = 1024
buf = bytearray(W * S * H * S * 3)

FONT = {
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "C": ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "F": ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    "G": ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "I": ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    "N": ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "0": ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    "3": ("11110", "00001", "00001", "01110", "00001", "00001", "11110"),
    ":": ("00000", "00100", "00100", "00000", "00100", "00100", "00000"),
    " ": ("00000",) * 7,
}


def put(x, y, color):
    if 0 <= x < W * S and 0 <= y < H * S:
        i = (y * W * S + x) * 3
        buf[i:i + 3] = bytes(color)


def rect(x0, y0, x1, y1, color):
    for y in range(int(y0 * S), int(y1 * S)):
        row = bytes(color) * (int(x1 * S) - int(x0 * S))
        start = y * W * S * 3 + int(x0 * S) * 3
        buf[start:start + len(row)] = row


def ellipse(cx, cy, rx, ry, color):
    for y in range(int((cy - ry) * S), int((cy + ry) * S) + 1):
        for x in range(int((cx - rx) * S), int((cx + rx) * S) + 1):
            dx = (x / S - cx) / rx
            dy = (y / S - cy) / ry
            if dx * dx + dy * dy <= 1.0:
                put(x, y, color)


def circle(cx, cy, r, color):
    ellipse(cx, cy, r, r, color)


def ring(cx, cy, rx, ry, thick, color):
    for y in range(int((cy - ry) * S), int((cy + ry) * S) + 1):
        for x in range(int((cx - rx) * S), int((cx + rx) * S) + 1):
            dx = (x / S - cx) / rx
            dy = (y / S - cy) / ry
            d = dx * dx + dy * dy
            inner = 1.0 - thick / min(rx, ry)
            if inner * inner <= d <= 1.0:
                put(x, y, color)


def line(x0, y0, x1, y1, thick, color):
    steps = max(int(abs(x1 - x0)), int(abs(y1 - y0)), 1) * 2
    for i in range(steps + 1):
        t = i / steps
        circle(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, thick / 2, color)


def polygon(points, color):
    ys = [p[1] for p in points]
    for y in range(int(min(ys) * S), int(max(ys) * S) + 1):
        yy = y / S
        nodes = []
        for i in range(len(points)):
            x0, y0 = points[i]
            x1, y1 = points[(i + 1) % len(points)]
            if (y0 <= yy < y1) or (y1 <= yy < y0):
                nodes.append(x0 + (yy - y0) / (y1 - y0) * (x1 - x0))
        nodes.sort()
        for i in range(0, len(nodes) - 1, 2):
            rect(nodes[i], yy, nodes[i + 1], yy + 1 / S, color)


def text(cx, y, string, scale, color):
    width = len(string) * 6 * scale - scale
    x = cx - width / 2
    for ch in string:
        glyph = FONT[ch]
        for row in range(7):
            for col in range(5):
                if glyph[row][col] == "1":
                    rect(x + col * scale, y + row * scale,
                         x + (col + 1) * scale, y + (row + 1) * scale, color)
        x += 6 * scale


def star(cx, cy, r, color):
    polygon([(cx, cy - r), (cx + r * 0.28, cy - r * 0.28), (cx + r, cy),
             (cx + r * 0.28, cy + r * 0.28), (cx, cy + r),
             (cx - r * 0.28, cy + r * 0.28), (cx - r, cy),
             (cx - r * 0.28, cy - r * 0.28)], color)


def draw():
    navy = (16, 24, 52)
    deep = (10, 16, 38)
    cream = (250, 240, 214)
    orange = (244, 128, 52)
    teal = (64, 196, 188)
    gold = (250, 196, 72)
    rect(0, 0, W, H, deep)
    # patch disc with stitched rings
    circle(512, 512, 478, orange)
    circle(512, 512, 452, cream)
    circle(512, 512, 430, navy)
    ring(512, 512, 452, 452, 5, (196, 92, 36))
    # retro horizon bands inside the patch
    for i, col in enumerate(((28, 44, 92), (24, 60, 104), (20, 80, 112))):
        ellipse(512, 880 + i * 6, 430, 300 - i * 46, col)
    # stars
    for x, y, r in ((220, 300, 16), (300, 196, 12), (700, 180, 14), (806, 300, 18),
                    (760, 430, 11), (252, 452, 11), (620, 250, 10), (410, 170, 10),
                    (170, 560, 12), (856, 560, 12)):
        star(x, y, r, cream)
    for x, y in ((350, 280), (660, 340), (560, 150), (280, 560), (740, 540), (460, 230)):
        circle(x, y, 5, gold)
    # crescent moon top right
    circle(782, 336, 62, gold)
    circle(810, 316, 54, navy)
    # orbit ring with satellite
    ring(512, 470, 340, 118, 9, teal)
    circle(824, 416, 18, cream)
    rect(848, 402, 892, 430, orange)
    rect(776, 402, 808, 430, orange)
    circle(824, 416, 8, navy)
    # operator silhouette: head, headset, shoulders
    skin = (244, 196, 150)
    suit = (32, 92, 120)
    ellipse(512, 700, 238, 190, suit)          # shoulders / torso
    polygon([(360, 880), (664, 880), (620, 640), (404, 640)], suit)
    rect(478, 560, 546, 650, skin)             # neck
    ellipse(512, 452, 118, 132, skin)          # head
    ellipse(512, 392, 122, 84, (44, 36, 54))   # hair cap
    ellipse(512, 452, 104, 112, skin)
    ellipse(512, 378, 116, 62, (44, 36, 54))
    # calm closed eyes + small smile
    line(448, 462, 486, 462, 9, (44, 36, 54))
    line(540, 462, 578, 462, 9, (44, 36, 54))
    line(486, 530, 512, 544, 8, (176, 92, 72))
    line(512, 544, 540, 530, 8, (176, 92, 72))
    circle(436, 508, 18, (244, 160, 138))
    circle(590, 508, 18, (244, 160, 138))
    # headset band, ear cups, boom mic
    ring(512, 452, 140, 148, 20, orange)
    ellipse(512, 470, 118, 128, skin)
    ellipse(512, 392, 118, 72, (44, 36, 54))
    line(448, 462, 486, 462, 9, (44, 36, 54))
    line(540, 462, 578, 462, 9, (44, 36, 54))
    line(486, 530, 512, 544, 8, (176, 92, 72))
    line(512, 544, 540, 530, 8, (176, 92, 72))
    circle(436, 508, 18, (244, 160, 138))
    circle(590, 508, 18, (244, 160, 138))
    rect(356, 420, 402, 512, orange)
    rect(622, 420, 668, 512, orange)
    rect(366, 440, 392, 492, navy)
    rect(632, 440, 658, 492, navy)
    line(640, 512, 580, 566, 13, orange)
    circle(572, 570, 17, navy)
    circle(572, 570, 9, gold)
    # collar, zip, mission stripes
    polygon([(452, 640), (512, 716), (572, 640), (612, 640), (512, 772), (412, 640)], cream)
    line(512, 716, 512, 880, 10, navy)
    rect(392, 760, 472, 782, orange)
    rect(552, 760, 632, 782, teal)
    star(512, 800, 26, gold)
    # lettering bands
    text(512, 142, "NIGHT SHIFT", 7, cream)
    text(512, 898, "03:00", 11, gold)
    text(512, 212, "OPERATOR", 6, teal)
    # clip everything to the patch disc
    for y in range(H):
        dy = y - 512
        if abs(dy) >= 478:
            rect(0, y, W, y + 1, deep)
        else:
            half = (478 * 478 - dy * dy) ** 0.5
            rect(0, y, 512 - half, y + 1, deep)
            rect(512 + half, y, W, y + 1, deep)


def write_png(path):
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        for x in range(W):
            acc = [0, 0, 0]
            for dy in range(S):
                base = ((y * S + dy) * W * S + x * S) * 3
                for dx in range(S):
                    i = base + dx * 3
                    acc[0] += buf[i]
                    acc[1] += buf[i + 1]
                    acc[2] += buf[i + 2]
            raw += bytes((acc[0] // 4, acc[1] // 4, acc[2] // 4))

    def chunk(tag, data):
        return (struct.pack(">I", len(data)) + tag + data
                + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(bytes(raw), 6))
           + chunk(b"IEND", b""))
    with open(path, "wb") as fh:
        fh.write(png)
    return len(png)


def main():
    draw()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    size = write_png(os.path.join(out_dir, "entry.png"))
    print("entry.png %dx%d %d bytes" % (W, H, size))


if __name__ == "__main__":
    main()
