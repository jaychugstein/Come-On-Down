# Draws the 128x64 title screen (a picture on the FX chip): COME ON DOWN in big bold letters inside a marquee of lights.
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
POP = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'   # Poppins, SIL Open Font License
SUITS = ["""
....#....
...###...
..#####..
.#######.
#########
#########
.##.#.##.
....#....
...###...""", """
.##...##.
####.####
#########
#########
.#######.
..#####..
...###...
....#....
.........""", """
....#....
...###...
..#####..
.#######.
#########
.#######.
..#####..
...###...
....#....""", """
...###...
..#####..
..#####..
...###...
##.###.##
#########
##..#..##
....#....
...###..."""]
def fit(text, font_path, width, height):
    size = 8
    while True:
        f = ImageFont.truetype(font_path, size + 1); l, t, r, b = f.getbbox(text)
        if r - l > width or b - t > height: return ImageFont.truetype(font_path, size)
        size += 1
def draw(phase=0):                                                         # two pictures: every other bulb is lit, and the game swaps them slowly
    im = Image.new('1', (128, 64), 0); d = ImageDraw.Draw(im)
    def bulb(k, x, y): d.rectangle([x, y, x + 1, y + 1], 1) if (k + phase) % 2 == 0 else d.point((x + (x > 64), y + (y > 32)), 1)   # lit, or just a dot
    for k, x in enumerate(range(1, 126, 7)): bulb(k, x, 0); bulb(k + 1, x + 3, 62)   # bulbs round the edge
    for k, y in enumerate(range(5, 60, 7)): bulb(k + 1, 0, y); bulb(k, 126, y + 3)
    def text(t, cy, w, h, path=POP):
        f = fit(t, path, w, h); l, tp, r, b = f.getbbox(t); d.text((64 - (r - l) // 2 - l, cy - (b - tp) // 2 - tp), t, font=f, fill=1)
    text('COME ON', 12, 100, 13)
    text('DOWN', 35, 112, 27)
    for i, suit in enumerate(SUITS):                                      # spade, heart, diamond, club along the bottom
        for y, row in enumerate(suit.strip().split()):
            for x, c in enumerate(row):
                if c == '#': d.point((24 + i * 24 + x, 51 + y), 1)
    return im
def pack(im):                                                             # in the screen's own layout: 8 rows of 128 bytes, each byte 8 pixels down
    return bytes(sum((im.getpixel((x, p * 8 + j)) & 1) << j for j in range(8)) for p in range(8) for x in range(128))
if __name__ == '__main__':
    draw().convert('L').resize((512, 256), Image.NEAREST).save('/tmp/claude-0/-home-claude/49fb13ae-6b6b-5afd-b74e-937abad25348/scratchpad/title.png')
