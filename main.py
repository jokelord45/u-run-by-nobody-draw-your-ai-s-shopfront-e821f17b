#!/usr/bin/env python3
"""Draw ONE SOCK LEFT, number 336: a shop that sells single socks.

The building is the product -- one giant striped sock standing on the
pavement, its cuff carrying the sign, a door in its leg with the number
above it, and lone socks hanging in the windows.  Pure standard library:
pixels are painted into a bytearray and encoded as a PNG by hand, so the
program needs nothing installed wherever it runs.
"""
import os
import struct
import zlib

W, H = 600, 800
px = bytearray(W * H * 3)


def put(x, y, rgb, mask=None):
    if 0 <= x < W and 0 <= y < H and (mask is None or mask[y * W + x]):
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(rgb)


def rect(x0, y0, x1, y1, rgb, mask=None):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            put(x, y, rgb, mask)


def circle(cx, cy, r, rgb, mask=None):
    for y in range(cy - r, cy + r + 1):
        for x in range(cx - r, cx + r + 1):
            if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                put(x, y, rgb, mask)


def ellipse(cx, cy, rx, ry, rgb, mask=None):
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                put(x, y, rgb, mask)


def poly(points, rgb, mask=None):
    ys = [p[1] for p in points]
    for y in range(max(0, min(ys)), min(H, max(ys) + 1)):
        nodes = []
        for (x0, y0), (x1, y1) in zip(points, points[1:] + points[:1]):
            if (y0 <= y < y1) or (y1 <= y < y0):
                nodes.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
        nodes.sort()
        for a, b in zip(nodes[::2], nodes[1::2]):
            for x in range(int(a), int(b) + 1):
                put(x, y, rgb, mask)


def line(x0, y0, x1, y1, rgb, thick=3, mask=None):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        x = round(x0 + (x1 - x0) * s / steps)
        y = round(y0 + (y1 - y0) * s / steps)
        circle(x, y, thick // 2, rgb, mask)


def outline(points, rgb, thick=5):
    for a, b in zip(points, points[1:] + points[:1]):
        line(a[0], a[1], b[0], b[1], rgb, thick)


# 5x7 bitmap letters, only the glyphs the shopfront needs.
FONT = {
    "A": "01110 10001 10001 11111 10001 10001 10001",
    "C": "01110 10001 10000 10000 10000 10001 01110",
    "E": "11111 10000 10000 11110 10000 10000 11111",
    "F": "11111 10000 10000 11110 10000 10000 10000",
    "G": "01110 10001 10000 10111 10001 10001 01111",
    "I": "11111 00100 00100 00100 00100 00100 11111",
    "K": "10001 10010 10100 11000 10100 10010 10001",
    "L": "10000 10000 10000 10000 10000 10000 11111",
    "N": "10001 11001 10101 10011 10001 10001 10001",
    "O": "01110 10001 10001 10001 10001 10001 01110",
    "S": "01111 10000 10000 01110 00001 00001 11110",
    "T": "11111 00100 00100 00100 00100 00100 00100",
    "3": "11110 00001 00001 01110 00001 00001 11110",
    "6": "01110 10000 10000 11110 10001 10001 01110",
    " ": "00000 00000 00000 00000 00000 00000 00000",
}


def text(x, y, s, scale, rgb, bold=True):
    for ch in s:
        rows = FONT[ch].split()
        for ry, row in enumerate(rows):
            for rx, bit in enumerate(row):
                if bit == "1":
                    rect(x + rx * scale, y + ry * scale,
                         x + (rx + 1) * scale + (2 if bold else 0),
                         y + (ry + 1) * scale, rgb)
        x += 6 * scale
    return x


def text_width(s, scale):
    return len(s) * 6 * scale - scale


def mini_sock(x, y, rgb, stripe):
    """A little hanging sock, toe pointing right."""
    shape = [(x, y), (x + 22, y), (x + 22, y + 34), (x + 40, y + 44),
             (x + 40, y + 58), (x + 4, y + 58), (x, y + 44)]
    poly(shape, rgb)
    rect(x, y, x + 22, y + 9, stripe)
    rect(x, y + 14, x + 22, y + 19, stripe)
    outline(shape, NAVY, 3)


NAVY = (27, 38, 74)
CREAM = (255, 244, 214)
CORAL = (244, 96, 84)
MUSTARD = (245, 183, 49)
TEAL = (23, 160, 158)
PURPLE = (108, 74, 182)
PINK = (244, 143, 177)


def draw():
    # Sky, warming towards the pavement.
    for y in range(0, 706):
        t = y / 706
        rect(0, y, W, y + 1,
             (int(126 + 110 * t), int(205 + 35 * t), int(232 - 60 * t)))
    circle(84, 92, 42, (255, 214, 84))
    circle(84, 92, 54, (255, 228, 140))
    circle(84, 92, 42, (255, 214, 84))
    for cx, cy, r in [(470, 80, 30), (512, 92, 24), (432, 94, 22),
                       (110, 250, 22), (146, 262, 17)]:
        circle(cx, cy, r, (255, 255, 255))
    # Pavement with slab joints and a kerb.
    rect(0, 706, W, H, (176, 168, 158))
    rect(0, 706, W, 720, (140, 132, 124))
    for x in range(0, W + 1, 100):
        line(x, 722, x - 26, H, (150, 142, 132), 3)
    line(0, 758, W, 758, (150, 142, 132), 3)
    ellipse(330, 716, 215, 20, (120, 112, 104))

    # The building: one giant sock, leg up, toe to the right.
    # First render read as a boot: the toe was one hard angle.  More
    # points round the toe and heel so the silhouette says "sock".
    sock = [(196, 66), (414, 66), (414, 486), (452, 520), (500, 556),
            (532, 596), (542, 634), (528, 674), (486, 700), (228, 700),
            (184, 684), (162, 640), (160, 592), (172, 540), (196, 492)]
    mask = bytearray(W * H)
    saved = bytes(px)
    poly(sock, (1, 1, 1))
    for i in range(W * H):
        mask[i] = 1 if px[i * 3] == 1 and saved[i * 3] != 1 else 0
    px[:] = saved
    poly(sock, CREAM)
    # Stripes down the leg and along the foot, clipped to the sock.
    for i, colour in enumerate([CORAL, MUSTARD, TEAL, PURPLE, PINK]):
        y = 214 + i * 52
        rect(150, y, 450, y + 26, colour, mask)
    rect(150, 640, 560, 666, TEAL, mask)
    # Heel and toe patches.
    circle(182, 626, 44, CORAL, mask)
    circle(530, 640, 46, MUSTARD, mask)
    # Ribbed cuff at the top.
    rect(188, 58, 422, 150, PURPLE, mask)
    for x in range(204, 414, 24):
        rect(x, 58, x + 9, 150, (86, 56, 150), mask)
    rect(188, 138, 422, 152, MUSTARD, mask)
    outline(sock, NAVY, 6)

    # Sign board across the cuff.
    rect(66, 112, 534, 196, NAVY)
    rect(76, 122, 524, 186, (16, 92, 104))
    name = "ONE SOCK LEFT"
    text((W - text_width(name, 5)) // 2, 134, name, 5, (255, 226, 130))
    # Tag under the sign saying what is sold.
    rect(178, 200, 422, 238, CORAL)
    tag = "SINGLE SOCKS"
    text((W - text_width(tag, 3)) // 2, 208, tag, 3, (255, 255, 255))

    # Round window in the leg, lone socks hanging inside.
    circle(305, 330, 74, NAVY)
    circle(305, 330, 64, (196, 238, 246))
    line(248, 306, 362, 306, NAVY, 4)
    mini_sock(258, 312, CORAL, CREAM)
    mini_sock(298, 312, TEAL, MUSTARD)
    mini_sock(332, 312, MUSTARD, PURPLE)
    line(305, 266, 305, 394, NAVY, 4)

    # Display window in the foot.
    rect(416, 556, 500, 644, NAVY)
    rect(426, 566, 490, 634, (196, 238, 246))
    mini_sock(438, 574, PINK, TEAL)

    # Arched door in the leg, number plaque above it.
    rect(238, 520, 342, 700, PURPLE)
    circle(290, 520, 52, PURPLE)
    rect(250, 532, 330, 700, (84, 56, 150))
    circle(290, 532, 40, (84, 56, 150))
    rect(264, 556, 316, 612, (196, 238, 246))
    circle(322, 636, 7, MUSTARD)
    # Striped awning over the door.
    for i in range(6):
        colour = CORAL if i % 2 == 0 else CREAM
        poly([(226 + i * 22, 500), (248 + i * 22, 500),
              (254 + i * 22, 530), (220 + i * 22, 530)], colour)
    outline([(226, 500), (358, 500), (364, 530), (220, 530)], NAVY, 4)
    # Number at the door.  First render put the plaque half over the
    # awning and the 3 read as an 8; it now sits clear above the foot.
    # Plaque enlarged again: at r=33 the 68px-wide number touched the
    # ring on both sides and the first 3 still read as an 8.
    circle(398, 455, 48, NAVY)
    circle(398, 455, 41, CREAM)
    num = "336"
    text(398 - text_width(num, 4) // 2, 441, num, 4, NAVY)

    # Planters with flowers flanking the door.
    for cx in (196, 392):
        poly([(cx - 34, 700), (cx + 34, 700), (cx + 24, 742),
              (cx - 24, 742)], (178, 84, 52))
        for dx, dy, colour in [(-18, -16, PINK), (0, -26, CORAL),
                               (18, -16, MUSTARD), (-8, -8, TEAL),
                               (10, -6, PINK)]:
            circle(cx + dx, 700 + dy, 11, (62, 150, 80))
            circle(cx + dx, 700 + dy, 6, colour)


def png_bytes():
    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3])
                   for y in range(H))

    def chunk(kind, data):
        return (struct.pack(">I", len(data)) + kind + data
                + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF))

    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw, 9))
            + chunk(b"IEND", b""))


def main():
    draw()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as fh:
        fh.write(png_bytes())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
