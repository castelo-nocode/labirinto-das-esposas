"""Boneco do noivo ogro: pele verde, careca, orelhinhas de trombeta, colete marrom sobre camisa clara."""
import os
from PIL import Image, ImageDraw
import make_assets as M

OUT = M.OUT
GREEN = (172, 202, 58, 255)
GREEN_D = (130, 162, 38, 255)
GREEN_HI = (204, 226, 98, 255)
GREEN_DD = (96, 122, 28, 255)
SHIRT = (234, 226, 198, 255)
SHIRT_D = (198, 188, 158, 255)
VEST = (94, 80, 54, 255)
VEST_D = (66, 56, 38, 255)
VEST_HI = (120, 104, 72, 255)
PANTS = (112, 92, 64, 255)
BROW = (104, 74, 36, 255)
IRIS = (128, 66, 22, 255)
BELT = (70, 46, 26, 255)
MOUTH = (70, 30, 30, 255)
OUTL = (7, 24, 33)


# Boneco do labirinto desenhado à mão (16x16), contorno automático.
# g verde, h verde claro, n verde escuro, d buraco da orelha, b sobrancelha, w/e olho, m boca,
# s camisa, v colete, l cinto, f sapato
PAL = {'g': GREEN, 'h': GREEN_HI, 'n': GREEN_D, 'd': GREEN_DD, 'b': BROW, 'w': (246, 242, 226, 255),
       'e': (40, 20, 10, 255), 'm': (88, 60, 24, 255), 's': SHIRT, 'v': VEST, 'V': VEST_D,
       'l': (64, 44, 26, 255), 'f': (96, 64, 40, 255), 'p': (84, 58, 40, 255)}

FRONT = [  # metade esquerda; a direita é espelhada
    "........", ".d...hhh", ".gg.hhhh", "..gggggg", "..gggggg", "..gbbggg", "..gweggg", "..gmgggn",
    "...gmmmm", "...ggggg", ".ssvvvss", ".ssvvsss", ".gsvvsss", "..llllll", "...fff..", "........"]
BACK = [
    "........", ".d...hhh", ".gg.hhhh", "..gggggg", "..gggggg", "..gggggg", "..gggggg", "..gggggg",
    "...ggggg", "...ggggg", ".ssvvvvv", ".ssvvvvV", ".gsvvvvv", "..llllll", "...fff..", "........"]
SIDE = [  # desenhado olhando para a esquerda; walker() espelha
    "................", ".....hhhh.......", "....hhgggggd....", "...gggggggggg...", "..ggggggggggg...",
    "..gbbgggggggg...", "..gwegggggggg...", ".nngggggggggg...", "..gmmmgggggg....", "...gggggggg.....",
    "....ssvvvvvs....", "...ssvvvvvvs....", "...gsvvvvvvv....", "....lllllll.....", "....ffff.ff.....",
    "................"]


def _mirror(half):
    return [r + r[::-1] for r in half]


def _img(rows):
    im = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    for y, r in enumerate(rows):
        assert len(r) == 16, (y, r)
        for x, ch in enumerate(r):
            if ch != '.':
                im.putpixel((x, y), PAL[ch])
    return M.outline(im)


def _set(rows, y, row):
    rows = list(rows)
    rows[y] = row
    return rows


def walker():
    front, back = _mirror(FRONT), _mirror(BACK)
    # passos: um pé à frente, braço do outro lado sobe
    fa = _set(_set(front, 14, "..fff......ff..."), 12, ".ssvvsss.ssvvsg.")
    fb = _set(_set(front, 14, "...ff......fff.."), 12, ".gsvvsss.ssvvss.")
    fa = _set(fa, 12, ".ssvvssssssvvsg.")
    fb = _set(fb, 12, ".gsvvssssssvvss.")
    ba = _set(back, 14, "..fff......ff...")
    bb = _set(back, 14, "...ff......fff..")
    sa = _set(_set(SIDE, 14, "..fff....ff....."), 12, "...ssvvvvvvv....")
    sb = _set(_set(SIDE, 14, "....ff..fff....."), 12, "....gvvvvvvv....")
    # o jogo espera o perfil olhando para a DIREITA (e espelha para a esquerda)
    side, sa, sb = ([r[::-1] for r in f] for f in (SIDE, sa, sb))
    frames = [front, back, side, front, fa, fb, ba, bb, sa, sb]
    sheet = Image.new("RGBA", (160, 16), (0, 0, 0, 0))
    for k, rows in enumerate(frames):
        sheet.paste(_img(rows), (k * 16, 0))
    return sheet


def portrait():
    """Retrato 48x48: rosto largo, bochechas, orelhas de trombeta, colete sobre camisa clara."""
    im = Image.new("RGBA", (48, 48), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # ---- roupa: camisa clara larga e colete marrom aberto
    d.ellipse([0, 34, 47, 60], fill=SHIRT)
    d.ellipse([2, 40, 45, 62], fill=SHIRT_D)
    d.ellipse([3, 38, 44, 62], fill=SHIRT)
    d.polygon([(6, 47), (8, 37), (16, 35), (19, 40), (18, 47)], fill=VEST)
    d.polygon([(41, 47), (39, 37), (31, 35), (28, 40), (29, 47)], fill=VEST)
    for (x, y) in [(9, 40), (12, 38), (14, 43), (10, 45), (16, 45), (35, 38), (38, 41), (33, 43), (36, 45), (31, 46)]:
        d.point([(x, y)], fill=VEST_HI)
    for (x, y) in [(11, 42), (15, 40), (8, 44), (34, 40), (37, 44), (32, 41)]:
        d.point([(x, y)], fill=VEST_D)
    d.line([(18, 40), (18, 47)], fill=VEST_D)
    d.line([(29, 40), (29, 47)], fill=VEST_D)
    # gola rústica da camisa e o cordão
    d.ellipse([15, 33, 33, 41], fill=SHIRT)
    d.arc([15, 33, 33, 41], 20, 160, fill=SHIRT_D)
    d.rectangle([23, 43, 24, 44], fill=(52, 40, 28, 255))  # nó do cordão
    d.point([(22, 45), (22, 46), (25, 45), (25, 46), (21, 42), (26, 42)], fill=(52, 40, 28, 255))
    # ---- orelhas de trombeta (atrás da cabeça)
    for sd in (-1, 1):
        cx = 24
        def X(v):
            return cx + sd * v
        d.line([(X(10), 15), (X(14), 11), (X(16), 8)], fill=GREEN, width=3)
        d.ellipse([min(X(15), X(20)), 4, max(X(15), X(20)), 9], fill=GREEN)
        d.ellipse([min(X(16), X(19)), 5, max(X(16), X(19)), 8], fill=GREEN_DD)
        d.point([(X(13), 13)], fill=GREEN_HI)
    # ---- cabeça: cúpula careca + mandíbula bem larga
    d.ellipse([12, 3, 36, 28], fill=GREEN)
    d.ellipse([9, 14, 39, 40], fill=GREEN)
    d.rectangle([11, 16, 37, 30], fill=GREEN)
    # sombras laterais e da papada
    d.arc([9, 14, 39, 40], 30, 150, fill=GREEN_D)
    d.arc([10, 15, 38, 39], 45, 135, fill=GREEN_D)
    d.line([(10, 22), (10, 30)], fill=GREEN_D)
    d.line([(38, 22), (38, 30)], fill=GREEN_D)
    # brilho na careca e na testa
    d.ellipse([18, 5, 27, 10], fill=GREEN_HI)
    d.point([(16, 9), (29, 7), (30, 8)], fill=GREEN_HI)
    # ---- sobrancelhas grossas
    d.line([(14, 18), (17, 16), (21, 16)], fill=BROW, width=2)
    d.line([(27, 16), (31, 16), (34, 18)], fill=BROW, width=2)
    # ---- olhos castanhos
    for x0 in (15, 28):
        d.rectangle([x0, 19, x0 + 4, 21], fill=(246, 242, 226, 255))
        d.line([(x0, 18), (x0 + 4, 18)], fill=GREEN_DD)
    d.rectangle([17, 19, 19, 21], fill=IRIS)
    d.rectangle([28, 19, 30, 21], fill=IRIS)
    d.point([(18, 20), (29, 20)], fill=(30, 16, 8, 255))
    d.point([(17, 19), (28, 19)], fill=(255, 255, 255, 255))
    d.line([(15, 22), (19, 22)], fill=GREEN_D)
    d.line([(28, 22), (32, 22)], fill=GREEN_D)
    # ---- bochechas grandes (brilho só em cima) e sulco até o sorriso
    d.ellipse([12, 24, 17, 27], fill=GREEN_HI)
    d.ellipse([31, 24, 36, 27], fill=GREEN_HI)
    d.line([(19, 26), (16, 29)], fill=GREEN_D)
    d.line([(29, 26), (32, 28)], fill=GREEN_D)
    # ---- nariz grande e redondo
    d.ellipse([19, 21, 28, 29], fill=GREEN)
    d.arc([19, 21, 28, 29], 10, 170, fill=GREEN_D)
    d.ellipse([21, 22, 25, 25], fill=GREEN_HI)
    d.point([(21, 27), (22, 27), (25, 27), (26, 27)], fill=GREEN_DD)
    # ---- sorriso largo de canto (mais alto do lado direito)
    d.line([(14, 30), (16, 32), (20, 33), (27, 33), (31, 32), (34, 29)], fill=(88, 70, 24, 255))
    d.line([(17, 34), (29, 34)], fill=GREEN_D)
    d.point([(13, 29), (35, 28)], fill=GREEN_D)
    # queixo
    d.ellipse([19, 35, 29, 38], fill=GREEN_HI)
    d.arc([15, 34, 33, 40], 20, 160, fill=GREEN_D)
    return M.outline(im)


if __name__ == "__main__":
    walker().save(os.path.join(OUT, "noivo_ogro_mundo.png"))
    portrait().save(os.path.join(OUT, "noivo_ogro.png"))
    print("ok")
