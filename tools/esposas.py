"""Esposas exploradoras de tumbas: trança comprida, regata verde-água, shorts marrom,
coldres nas coxas, coturno e mochila. Gera noivas.png (labirinto) e noiva_costas_N.png (batalha)."""
import os
from PIL import Image, ImageDraw
import make_assets as M

OUT = M.OUT
SKIN = (236, 190, 150, 255)
SKIN_D = (206, 156, 118, 255)
TOP = (64, 170, 168, 255)
TOP_D = (40, 128, 128, 255)
TOP_HI = (110, 206, 200, 255)
SHORTS = (128, 92, 60, 255)
SHORTS_D = (98, 68, 44, 255)
STRAP = (58, 40, 30, 255)
BOOT = (66, 46, 34, 255)
PACK = (150, 112, 70, 255)
PACK_D = (112, 82, 52, 255)
# time 0 = morena (cabelo castanho-escuro), time 1 = loira
HAIRS = [((70, 42, 28, 255), (112, 72, 46, 255)), ((226, 178, 70, 255), (248, 214, 120, 255))]

FRONT = [  # metade esquerda; a direita é espelhada
    "........", "....HHHH", "...HHkkH", "..HHHHHH", "..HHHsss", "..Hsssss", "..Hsesss", "...sssss",
    "....sssm", "......ss", "...sgttt", "..s.gttt", "..s.tttt", "..suuuuu", "....gss.", "....bbb."]
BACK = [
    "........", "....HHHH", "...HHkkH", "..HHHHHH", "..HHHHkH", "..HHHHHH", "..HHHHHH", "...HHHHH",
    "....sHHk", ".....ssH", "...saaak", "..s.aaaH", "..s.aaak", "..suuuuH", "....gss.", "....bbb."]
SIDE = [  # olhando para a esquerda; walker() espelha
    "................", "......HHHH......", ".....HHkkHH.....", "....HHHHHHHH....", "....sssHHHHH....",
    "...ssssHHHHH....", "...sesssHHHH....", "...sssssHHH.....", "....msssHHk.....", ".....ss..Hk.....",
    ".....tttaaH.....", ".....stttaak....", ".....stttaH.....", ".....uuuu.......", "......gss.......",
    "......bbb......."]


def pal(team):
    h, hk = HAIRS[team]
    return {'H': h, 'k': hk, 's': SKIN, 'S': SKIN_D, 'e': (40, 30, 24, 255), 'm': (196, 96, 96, 255),
            't': TOP, 'T': TOP_D, 'u': SHORTS, 'U': SHORTS_D, 'g': STRAP, 'b': BOOT, 'a': PACK}


def _mirror(half):
    return [r + r[::-1] for r in half]


def _img(rows, p):
    im = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    for y, r in enumerate(rows):
        assert len(r) == 16, (y, r)
        for x, ch in enumerate(r):
            if ch != '.':
                im.putpixel((x, y), p[ch])
    return M.outline(im)


def _set(rows, y, row):
    rows = list(rows)
    rows[y] = row
    return rows


def walker(team):
    p = pal(team)
    front, back = _mirror(FRONT), _mirror(BACK)
    fa = _set(_set(front, 15, "...bbb....bbb..."), 14, "....gss...ssg...")
    fb = _set(_set(front, 15, "....bbb....bbb.."), 14, ".....gss...ssg..")
    ba = _set(back, 15, "...bbb....bbb...")
    bb = _set(back, 15, "....bbb....bbb..")
    sa = _set(_set(SIDE, 15, "....bbb..bbb...."), 14, ".....gss.ss.....")
    sb = _set(_set(SIDE, 15, "......bbbb......"), 14, "......gss.......")
    side, sa, sb = ([r[::-1] for r in f] for f in (SIDE, sa, sb))
    frames = [front, back, side, front, fa, fb, ba, bb, sa, sb]
    row = Image.new("RGBA", (160, 16), (0, 0, 0, 0))
    for k, rows in enumerate(frames):
        row.paste(_img(rows, p), (k * 16, 0))
    return row


def back_view(team):
    """32x32: a esposa de costas na batalha (trança, mochila, regata, braços)."""
    hair, hair_hi = HAIRS[team]
    im = Image.new("RGBA", (32, 32), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # braços (separados do corpo) e ombros
    d.polygon([(9, 19), (6, 21), (3, 31), (8, 31), (9, 24)], fill=SKIN)
    d.polygon([(22, 19), (25, 21), (28, 31), (23, 31), (22, 24)], fill=SKIN)
    d.line([(6, 24), (5, 30)], fill=SKIN_D)
    d.line([(25, 24), (26, 30)], fill=SKIN_D)
    # regata
    d.polygon([(10, 19), (13, 18), (18, 18), (21, 19), (22, 31), (9, 31)], fill=TOP)
    d.line([(10, 21), (9, 31)], fill=TOP_D)
    d.line([(21, 21), (22, 31)], fill=TOP_D)
    # mochila pequena
    d.rectangle([11, 23, 20, 30], fill=PACK)
    d.rectangle([11, 23, 20, 24], fill=PACK_D)
    d.line([(12, 18), (11, 30)], fill=STRAP)
    d.line([(19, 18), (20, 30)], fill=STRAP)
    d.point([(13, 27), (18, 27)], fill=(210, 180, 90, 255))  # fivelas
    # pescoço e cabeça
    d.rectangle([13, 13, 18, 18], fill=SKIN_D)
    d.ellipse([10, 2, 21, 16], fill=hair)
    d.point([(10, 10), (21, 10)], fill=SKIN)  # pontinha das orelhas
    for pts in [[(12, 5), (15, 3)], [(17, 4), (19, 7)], [(12, 9), (13, 6)], [(15, 8), (17, 6)]]:
        d.line(pts, fill=hair_hi)
    # trança descendo pelas costas, por cima da mochila
    for i, y in enumerate(range(14, 28, 3)):
        d.ellipse([14, y, 17, y + 3], fill=hair)
        d.point([(15 + (i % 2), y + 1)], fill=hair_hi)
    d.rectangle([14, 29, 17, 30], fill=STRAP)  # elástico da ponta
    return M.outline(im)


if __name__ == "__main__":
    sheet = Image.new("RGBA", (160, 32), (0, 0, 0, 0))
    for t in (0, 1):
        sheet.paste(walker(t), (0, t * 16))
        back_view(t).save(os.path.join(OUT, f"noiva_costas_{t}.png"))
    sheet.save(os.path.join(OUT, "noivas.png"))
    print("ok")
