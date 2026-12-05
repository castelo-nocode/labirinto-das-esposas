"""Boneco personalizado (o noivo da foto): cabelo escuro cacheado, barba, sorrisão, de terno."""
import os
from PIL import Image, ImageDraw
import make_assets as M

OUT = M.OUT
SKIN = (226, 170, 130, 255)
SKIN_D = (198, 142, 106, 255)
HAIR = (52, 36, 32, 255)
HAIR_HI = (84, 60, 50, 255)
BEARD = (78, 56, 46, 255)
TUX = (46, 46, 64, 255)
WHITE = (250, 250, 255, 255)
OUTL = (7, 24, 33)


def walker():
    sheet = Image.open(os.path.join(M.SRC, "characters.png")).convert("RGBA")
    g = sheet.crop((0, 9 * 16, 160, 10 * 16))
    px = g.load()
    for col in [c for c in range(10) if c != 3]:
        front = col in (0, 4, 5)
        side = col in (2, 8, 9)
        for y in range(16):
            for x in range(col * 16, col * 16 + 16):
                c = px[x, y]
                if c[3] == 0:
                    continue
                lx = x - col * 16
                if c[:3] == (157, 79, 41):
                    px[x, y] = HAIR_HI if (lx + y) % 5 == 0 and y < 4 else HAIR  # cachos
                elif c[:3] == (63, 16, 20):
                    px[x, y] = WHITE  # sorrisão
                elif c[:3] == (255, 200, 147):
                    if y >= 9 and 2 <= lx <= 13:
                        px[x, y] = TUX
                    elif front and ((y == 8 and 3 <= lx <= 12) or (y == 7 and lx in (3, 4, 11, 12))):
                        px[x, y] = BEARD
                    elif side and y in (7, 8) and lx >= 6:
                        px[x, y] = BEARD
                    else:
                        px[x, y] = SKIN
                elif c[:3] == (144, 192, 240):
                    px[x, y] = TUX
        # cachos saindo pelo topo da cabeça
        for (lx, y) in [(5, 0), (9, 0), (3, 1), (12, 1)]:
            if px[col * 16 + lx, y][3] == 0:
                px[col * 16 + lx, y] = OUTL + (255,)
        if front:
            for y in (9, 10):
                for lx in (7, 8):
                    if px[col * 16 + lx, y][:3] == TUX[:3]:
                        px[col * 16 + lx, y] = WHITE
            px[col * 16 + 7, 9] = (200, 40, 60, 255)
            px[col * 16 + 8, 9] = (200, 40, 60, 255)
    return g


def portrait():
    im = Image.new("RGBA", (32, 32), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.polygon([(3, 31), (7, 23), (24, 23), (28, 31)], fill=TUX)
    d.line([(8, 24), (6, 30)], fill=(70, 70, 96, 255))
    d.line([(23, 24), (25, 30)], fill=(70, 70, 96, 255))
    d.polygon([(13, 23), (18, 23), (16, 31), (15, 31)], fill=WHITE)
    d.rectangle([13, 19, 18, 23], fill=SKIN)
    d.rectangle([13, 23, 18, 24], fill=(200, 40, 60, 255))
    d.point([(9, 26), (10, 26), (9, 27)], fill=WHITE)
    d.point([(10, 27)], fill=(240, 120, 160, 255))
    # cabeça (rosto mais largo)
    d.ellipse([8, 6, 23, 23], fill=SKIN)
    d.rectangle([6, 12, 7, 16], fill=SKIN_D)
    d.rectangle([24, 12, 25, 16], fill=SKIN_D)
    # barba curta em U (costeletas até o queixo)
    d.polygon([(8, 13), (8, 18), (11, 22), (14, 24), (17, 24), (20, 22), (23, 18), (23, 13), (21, 17), (10, 17)], fill=BEARD)
    d.line([(11, 17), (20, 17)], fill=BEARD)  # bigode
    # sorrisão: fileira de dentes brancos
    d.rectangle([11, 18, 20, 21], fill=(110, 36, 40, 255))
    d.rectangle([12, 18, 19, 19], fill=WHITE)
    d.line([(13, 21), (18, 21)], fill=(170, 80, 80, 255))
    # olhos castanhos sorrindo + sobrancelhas grossas
    d.line([(10, 11), (13, 11)], fill=HAIR)
    d.line([(18, 11), (21, 11)], fill=HAIR)
    d.rectangle([11, 13, 12, 14], fill=(70, 36, 24, 255))
    d.rectangle([19, 13, 20, 14], fill=(70, 36, 24, 255))
    d.point([(11, 13), (19, 13)], fill=(255, 255, 255, 255))
    d.point([(10, 15), (21, 15)], fill=(214, 130, 110, 255))
    # cabelo cacheado e bagunçado (baixo, cheio nas laterais)
    d.ellipse([7, 3, 24, 11], fill=HAIR)
    for (cx, cy, r) in [(9, 4, 1), (12, 3, 1), (15, 2, 1), (18, 3, 1), (21, 3, 1), (23, 5, 1), (7, 7, 1), (24, 8, 1), (6, 10, 1), (25, 11, 1)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=HAIR)
    d.rectangle([7, 7, 8, 12], fill=HAIR)
    d.rectangle([23, 7, 24, 12], fill=HAIR)
    for (x, y) in [(11, 5), (15, 4), (19, 5), (9, 7), (22, 7), (17, 6), (13, 7)]:
        d.point([(x, y)], fill=HAIR_HI)
    d.point([(14, 10), (15, 10), (15, 11), (19, 10)], fill=HAIR)  # cachinhos na testa
    return M.outline(im)


if __name__ == "__main__":
    walker().save(os.path.join(OUT, "noivo_eu_mundo.png"))
    portrait().save(os.path.join(OUT, "noivo_eu.png"))
    print("ok")
