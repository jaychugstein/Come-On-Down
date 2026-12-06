# Draws the 128x64 title screen (a picture on the FX chip): a slot machine. COME ON on a sign across the top, between a coin
# and a die, and DOWN across the four reels, each letter stopped at a slightly different height as if they're still spinning.
# Two pictures: the game swaps them slowly, so the bulbs chase, the reels jump, the die changes and the lever pulls.
from PIL import Image, ImageDraw, ImageFont
import os
POP = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'   # Poppins, SIL Open Font License

def fit(text, font_path, width, height):                                 # the biggest size that fits in width x height
    size = 6
    while True:
        f = ImageFont.truetype(font_path, size + 1); l, t, r, b = f.getbbox(text)
        if r - l > width or b - t > height: return ImageFont.truetype(font_path, size)
        size += 1
def centred(d, t, cx, cy, f, fill):
    l, tp, r, b = f.getbbox(t); d.text((cx - (r - l) // 2 - l, cy - (b - tp) // 2 - tp), t, font=f, fill=fill)

DOLLAR = ['.#.', '###', '#..', '###', '..#', '###', '.#.']
PIPS = {2: [(1, 1), (6, 6)], 5: [(1, 1), (6, 1), (4, 4), (1, 6), (6, 6)]}   # the die's dots (each 2x2, on a 10x10 die)
def draw(phase=0):
    im = Image.new('1', (128, 64), 0); d = ImageDraw.Draw(im)
    d.rounded_rectangle([2, 2, 125, 61], radius=4, outline=1)          # the border
    d.rounded_rectangle([21, 5, 97, 16], radius=3, fill=1)             # the sign, with COME ON on it
    centred(d, 'COME ON', 59, 10, fit('COME ON', POP, 72, 9), 0)
    d.ellipse([8, 6, 18, 16], fill=1)                                  # a coin on its left
    for j, row in enumerate(DOLLAR):
        for i, c in enumerate(row):
            if c == '#': d.point((12 + i, 8 + j), 0)
    d.rounded_rectangle([101, 6, 110, 15], radius=2, fill=1)           # and a die on its right
    for px, py in PIPS[5 if phase else 2]: d.rectangle([101 + px, 6 + py, 102 + px, 7 + py], 0)
    d.rounded_rectangle([8, 19, 110, 59], radius=3, outline=1)         # the machine
    for k, x in enumerate(range(12, 108, 6)):                          # its bulbs: every other one lit, swapping
        if (k + phase) % 2 == 0: d.rectangle([x, 21, x + 1, 22], 1)
        else: d.point((x, 21), 1)
    f = fit('W', POP, 16, 15)                                          # (every reel letter the size of the W)
    drop = [(-3, 2, -1, 3), (2, -2, 3, -1)][phase]                     # how far each reel's letter sits off the middle
    for i, ch in enumerate('DOWN'):
        x0 = 13 + i * 24; d.rectangle([x0, 25, x0 + 20, 53], outline=1)
        win = Image.new('1', (17, 21), 1); centred(ImageDraw.Draw(win), ch, 8, 10 + drop[i], f, 0)
        im.paste(win, (x0 + 2, 29))
        for yy in (27, 51): d.line([(x0 + 4, yy), (x0 + 16, yy)], 1)  # the reel's curve, above and below
    d.line([(10, 39), (11, 39)], 1); d.line([(107, 39), (108, 39)], 1)   # the pay line
    d.line([(115, 40), (118, 40)], 1); d.rectangle([111, 37, 114, 43], fill=1)   # the lever: up, then pulled down
    if phase == 0: d.line([(118, 40), (118, 24)], 1); d.line([(119, 40), (119, 24)], 1); d.ellipse([115, 18, 122, 25], fill=1)
    else: d.line([(118, 40), (118, 50)], 1); d.line([(119, 40), (119, 50)], 1); d.ellipse([115, 49, 122, 56], fill=1)
    return im
def pack(im):                                                             # in the screen's own layout: 8 rows of 128 bytes, each byte 8 pixels down
    return bytes(sum((im.getpixel((x, p * 8 + j)) & 1) << j for j in range(8)) for p in range(8) for x in range(128))
if __name__ == '__main__':
    for ph in (0, 1): draw(ph).convert('L').resize((512, 256), Image.NEAREST).save(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'title_preview_%d.png' % ph))
