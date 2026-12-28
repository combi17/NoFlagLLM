"""Draws the NoFlagLLM icon: a white flag on a red stop sign. Usage: python make_logo.py <output folder>"""
import math
import sys
from PIL import Image, ImageDraw

out = sys.argv[1]
S = 2048
RED, WHITE = (206, 44, 40, 255), (255, 255, 255, 255)
im = Image.new('RGBA', (S, S), (0, 0, 0, 0))
d = ImageDraw.Draw(im)


def octagon(apothem, color):
    r = apothem / math.cos(math.pi / 8)
    d.polygon([(S / 2 + r * math.cos(math.pi / 8 + i * math.pi / 4),
                S / 2 + r * math.sin(math.pi / 8 + i * math.pi / 4)) for i in range(8)], fill=color)


# Stop sign: red edge, white ring, red face.
octagon(1004, RED)
octagon(944, WHITE)
octagon(844, RED)

# Flag: pole, then a waving cloth.
x0, x1, top, height, wave = 700, 1500, 540, 600, 75
d.rounded_rectangle([590, 440, 730, 1610], radius=70, fill=WHITE)
xs = range(x0, x1 + 1, 4)
edge = [(x, top + wave * math.sin(2 * math.pi * (x - x0) / (x1 - x0))) for x in xs]
d.polygon(edge + [(x, y + height) for x, y in reversed(edge)], fill=WHITE)

sizes = [16, 20, 24, 32, 40, 48, 64, 128, 256]
frames = [im.resize((n, n), Image.LANCZOS) for n in sizes]
frames[-1].save(out + '/app.png')
frames[-1].save(out + '/app.ico', sizes=[(n, n) for n in sizes], append_images=frames[:-1])
