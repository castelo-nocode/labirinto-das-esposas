"""Boneco do Bruno: cabelo escuro ondulado penteado pra trás, óculos retangulares pretos,
bigode marcado, cavanhaque e barba curta, sorrisão, camisa azul velha."""
import os
from PIL import Image, ImageDraw
import make_assets as M

OUT = M.OUT
SKIN = (232, 182, 148, 255)
SKIN_D = (204, 150, 118, 255)
SKIN_HI = (244, 204, 174, 255)
HAIR = (44, 30, 24, 255)
HAIR_HI = (82, 58, 44, 255)
BEARD = (70, 48, 36, 255)
BEARD_L = (150, 110, 86, 255)
STUBBLE = (128, 92, 70, 255)
GLASS = (22, 22, 28, 255)
LENS = (226, 232, 236, 255)
IRIS = (92, 70, 40, 255)
SHIRT = (74, 112, 176, 255)
SHIRT_D = (52, 84, 142, 255)
SHIRT_HI = (104, 140, 198, 255)
PRINT = (226, 222, 204, 255)
MOUTH = (120, 40, 44, 255)
WHITE = (250, 250, 246, 255)

PAL = {'H': HAIR, 'k': HAIR_HI, 's': SKIN, 'S': SKIN_D, 'o': GLASS, 'w': LENS, 'e': (40, 26, 20, 255),
       'b': BEARD, 'm': WHITE, 't': SHIRT, 'T': SHIRT_D, 'c': PRINT, 'p': (58, 66, 92, 255), 'f': (60, 40, 30, 255)}

FRONT = [  # metade esquerda; a direita é espelhada
    "........", "....HHHH", "...HHkkH", "..HHHHkH", "..HHssss", "..Hooooo", "..sowesS", "..sooooo",
    "..bssbbb", "...bsmmm", "....bbbb", ".ttttttt", ".stttTcc", ".stttttt", "..pppppp", "...fff.."]
BACK = [
    "........", "....HHHH", "...HHkkH", "..HHHHkH", "..HHHkHH", "..HHHHHH", "..HHHHHH", "..sHHHHH",
    "..bsssss", "...sssss", "....ssss", ".ttttttt", ".stttccc", ".stttttt", "..pppppp", "...fff.."]
SIDE = [  # desenhado olhando para a esquerda; walker() espelha
    "................", "......HHHHH.....", ".....HkkHHHH....", "....HHHHkHHHH...", "....ssssHHHHH...",
    "...oooooSHHHH...", "...owesooosHH...", "..ssooooSsHHH...", "...bbbssssbH....", "...mmbbssbb.....",
    "....bbbbbb......", "....tttttttt....", "....tstttttt....", "....tstttttt....", ".....pppppp.....",
    ".....fff.ff....."]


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
    fa = _set(_set(front, 15, "..fff......ff..."), 13, ".stttttttttttts.")
    fb = _set(_set(front, 15, "...ff......fff.."), 13, ".stttttttttttts.")
    ba = _set(back, 15, "..fff......ff...")
    bb = _set(back, 15, "...ff......fff..")
    sa = _set(SIDE, 15, "...fff....ff....")
    sb = _set(SIDE, 15, ".....ff.fff.....")
    side, sa, sb = ([r[::-1] for r in f] for f in (SIDE, sa, sb))
    frames = [front, back, side, front, fa, fb, ba, bb, sa, sb]
    sheet = Image.new("RGBA", (160, 16), (0, 0, 0, 0))
    for k, rows in enumerate(frames):
        sheet.paste(_img(rows), (k * 16, 0))
    return sheet


def portrait():
    """Retrato 48x48."""
    im = Image.new("RGBA", (48, 48), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # ---- camisa azul velha (gola redonda) com a estampa na frente
    d.ellipse([1, 36, 46, 64], fill=SHIRT)
    d.ellipse([4, 42, 43, 64], fill=SHIRT_D)
    d.ellipse([5, 40, 42, 64], fill=SHIRT)
    for (x, y) in [(8, 41), (39, 41), (6, 45), (41, 45)]:
        d.point([(x, y)], fill=SHIRT_HI)
    # pescoço + gola
    d.rectangle([19, 30, 28, 39], fill=SKIN_D)
    d.ellipse([17, 35, 30, 41], fill=SKIN_D)
    d.arc([16, 34, 31, 42], 0, 180, fill=SHIRT_D)
    # estampa "Original para Bohemios": duas linhas de letrinhas
    for x in range(15, 33):
        if x % 3 != 2:
            d.point([(x, 44)], fill=PRINT)
    for x in range(18, 30):
        if x % 3 != 0:
            d.point([(x, 46)], fill=PRINT)
    # ---- orelhas pequenas, coladas na cabeça
    d.ellipse([11, 20, 14, 27], fill=SKIN)
    d.ellipse([33, 20, 36, 27], fill=SKIN)
    d.point([(12, 23), (12, 24), (35, 23), (35, 24)], fill=SKIN_D)
    # ---- cabelo curto, penteado pra trás (pouco volume)
    d.ellipse([13, 4, 34, 19], fill=HAIR)
    d.rectangle([13, 11, 14, 19], fill=HAIR)
    d.rectangle([33, 11, 34, 19], fill=HAIR)
    # rosto fino e comprido
    d.ellipse([14, 9, 33, 39], fill=SKIN)
    d.rectangle([14, 14, 33, 27], fill=SKIN)
    # linha do cabelo alta (penteado pra trás)
    d.polygon([(14, 13), (16, 9), (20, 7), (24, 8), (28, 7), (32, 9), (34, 13), (33, 16), (30, 11), (24, 10), (18, 11), (15, 16)], fill=HAIR)
    # ondas
    for pts in [[(16, 7), (19, 5), (22, 6)], [(24, 5), (27, 5), (30, 6)], [(18, 8), (21, 7)], [(26, 7), (29, 8)], [(13, 12), (13, 16)], [(34, 12), (34, 16)]]:
        d.line(pts, fill=HAIR_HI)
    # ---- sobrancelhas
    d.line([(16, 15), (19, 14), (22, 15)], fill=HAIR, width=2)
    d.line([(25, 15), (28, 14), (31, 15)], fill=HAIR, width=2)
    # ---- óculos retangulares de armação preta grossa
    for x0 in (14, 25):
        d.rectangle([x0, 17, x0 + 8, 23], fill=LENS)
        d.rectangle([x0, 17, x0 + 8, 23], outline=GLASS)
        d.line([(x0, 18), (x0 + 8, 18)], fill=GLASS)
    d.line([(22, 19), (25, 19)], fill=GLASS)
    d.line([(12, 19), (14, 19)], fill=GLASS)
    d.line([(33, 19), (35, 19)], fill=GLASS)
    # olhos sorrindo
    for cx in (17, 28):
        d.rectangle([cx, 20, cx + 2, 21], fill=IRIS)
        d.point([(cx + 1, 20)], fill=(30, 20, 14, 255))
        d.point([(cx, 20)], fill=WHITE)
        d.line([(cx - 1, 22), (cx + 3, 22)], fill=SKIN_D)
    # ---- nariz
    d.line([(23, 22), (22, 26)], fill=SKIN_D)
    d.line([(21, 27), (25, 27)], fill=SKIN_D)
    d.point([(24, 24)], fill=SKIN_HI)
    # ---- barba curta (contorno do queixo), bigode e cavanhaque
    d.polygon([(14, 24), (15, 30), (18, 35), (21, 38), (24, 39), (27, 38), (30, 35), (33, 30), (33, 24), (32, 29), (29, 33), (24, 35), (18, 33), (15, 29)], fill=STUBBLE)
    for (x, y) in [(16, 27), (31, 27), (17, 30), (30, 30), (20, 35), (27, 35)]:
        d.point([(x, y)], fill=BEARD)
    d.line([(18, 29), (21, 28), (26, 28), (29, 29)], fill=BEARD, width=2)  # bigode marcado
    # sorrisão com dentes
    d.chord([19, 27, 28, 34], 0, 180, fill=MOUTH)
    d.rectangle([20, 31, 27, 31], fill=WHITE)
    d.line([(21, 32), (26, 32)], fill=(236, 230, 220, 255))
    d.line([(22, 33), (25, 33)], fill=(176, 70, 76, 255))  # língua
    d.rectangle([22, 35, 25, 38], fill=BEARD)  # cavanhaque
    d.point([(23, 34), (24, 34)], fill=BEARD)
    return M.outline(im)


if __name__ == "__main__":
    walker().save(os.path.join(OUT, "noivo_bruno_mundo.png"))
    portrait().save(os.path.join(OUT, "noivo_bruno.png"))
    print("ok")
