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
    """Retrato 48x48: rosto fino e comprido, cabelo escuro cacheado curto, barba curta, sorrisão, de terno."""
    S2 = (238, 188, 152, 255)
    im = Image.new("RGBA", (48, 48), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # terno, camisa branca e gravata borboleta
    d.ellipse([2, 37, 45, 64], fill=TUX)
    d.polygon([(19, 38), (28, 38), (24, 48)], fill=WHITE)
    d.line([(18, 39), (14, 47)], fill=(70, 70, 96, 255))
    d.line([(29, 39), (33, 47)], fill=(70, 70, 96, 255))
    d.polygon([(20, 39), (23, 40), (20, 42)], fill=(200, 40, 60, 255))
    d.polygon([(27, 39), (24, 40), (27, 42)], fill=(200, 40, 60, 255))
    d.point([(9, 43), (10, 43), (9, 44)], fill=WHITE)
    d.point([(10, 44)], fill=(240, 120, 160, 255))
    # pescoço
    d.rectangle([19, 31, 28, 39], fill=SKIN_D)
    # orelhas
    d.ellipse([11, 20, 14, 27], fill=SKIN)
    d.ellipse([33, 20, 36, 27], fill=SKIN)
    d.point([(12, 23), (35, 23)], fill=SKIN_D)
    # cabelo cacheado curto: base + cachinhos em volta
    d.ellipse([12, 4, 35, 21], fill=HAIR)
    for (cx, cy) in [(14, 6), (18, 4), (22, 3), (26, 3), (30, 4), (33, 7), (12, 10), (35, 11), (12, 15), (35, 16)]:
        d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=HAIR)
    # rosto fino
    d.ellipse([14, 10, 33, 39], fill=SKIN)
    d.rectangle([14, 15, 33, 27], fill=SKIN)
    d.polygon([(14, 15), (16, 11), (21, 9), (24, 11), (28, 9), (32, 11), (34, 15), (33, 17), (30, 13), (24, 13), (18, 13), (15, 17)], fill=HAIR)
    for (x, y) in [(16, 6), (20, 5), (25, 5), (29, 6), (14, 11), (33, 11), (19, 9), (27, 9)]:
        d.point([(x, y)], fill=HAIR_HI)
    d.point([(20, 14), (21, 15), (26, 14)], fill=HAIR)  # cachinhos na testa
    # sobrancelhas grossas
    d.line([(16, 17), (19, 16), (22, 17)], fill=HAIR, width=2)
    d.line([(25, 17), (28, 16), (31, 17)], fill=HAIR, width=2)
    # olhos castanhos sorrindo
    for cx in (17, 27):
        d.rectangle([cx, 20, cx + 3, 21], fill=(250, 246, 240, 255))
        d.rectangle([cx + 1, 20, cx + 2, 21], fill=(70, 40, 24, 255))
        d.point([(cx + 1, 20)], fill=(255, 255, 255, 255))
        d.line([(cx, 22), (cx + 3, 22)], fill=SKIN_D)
    # nariz
    d.line([(23, 22), (22, 26)], fill=SKIN_D)
    d.line([(21, 27), (25, 27)], fill=SKIN_D)
    d.point([(24, 24)], fill=S2)
    # barba curta em todo o queixo
    d.polygon([(14, 23), (15, 30), (18, 35), (21, 38), (24, 39), (27, 38), (30, 35), (33, 30), (33, 23), (32, 28), (29, 30), (24, 29), (18, 30), (15, 28)], fill=BEARD)
    d.line([(18, 28), (29, 28)], fill=BEARD)  # bigode
    # sorrisão com dentes
    d.chord([18, 26, 29, 35], 0, 180, fill=(110, 36, 40, 255))
    d.rectangle([19, 30, 28, 31], fill=WHITE)
    d.line([(21, 33), (26, 33)], fill=(176, 70, 76, 255))
    return M.outline(im)


if __name__ == "__main__":
    walker().save(os.path.join(OUT, "noivo_eu_mundo.png"))
    portrait().save(os.path.join(OUT, "noivo_eu.png"))
    print("ok")
