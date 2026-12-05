"""Desenhos dos obstáculos do labirinto (16x16): louça suja e toalha de banho molhada.

Rodar:  python3 tools/obstaculos.py   (gera assets/louca.png e assets/toalha.png)
"""
import make_assets as M


def draw_louca(d):
    # pilha de pratos sujos com um copo e um garfo
    for y, w in ((12, 6), (10, 5), (8, 5)):
        d.ellipse([8 - w, y - 1, 8 + w, y + 2], fill=(236, 236, 240, 255), outline=(150, 160, 180, 255))
    d.point([(5, 9), (10, 11), (7, 12), (11, 8)], fill=(150, 110, 60, 255))  # restos de comida
    d.point([(6, 11), (9, 9)], fill=(200, 70, 50, 255))  # molho
    d.rectangle([11, 2, 14, 7], fill=(190, 225, 240, 255), outline=(120, 150, 180, 255))  # copo
    d.line([(3, 2), (5, 7)], fill=(170, 175, 190, 255))  # garfo
    d.point([(2, 2), (4, 1)], fill=(170, 175, 190, 255))
    d.point([(2, 14), (13, 14)], fill=(110, 190, 230, 255))  # pingos de água


def draw_toalha(d):
    # toalha embolada no chão, com poça d'água
    d.ellipse([0, 10, 15, 15], fill=(110, 180, 230, 200))
    d.polygon([(2, 11), (4, 4), (9, 3), (13, 6), (14, 12), (8, 13)], fill=(240, 120, 160, 255))
    d.line([(4, 6), (12, 8)], fill=(255, 200, 220, 255))  # listra
    d.line([(4, 9), (13, 10)], fill=(255, 200, 220, 255))
    d.polygon([(9, 3), (13, 6), (11, 7), (8, 5)], fill=(200, 80, 120, 255))  # dobra
    d.point([(6, 2), (11, 1), (15, 8)], fill=(150, 210, 245, 255))  # gotas


if __name__ == "__main__":
    M.icon("louca", draw_louca)
    M.icon("toalha", draw_toalha)
    print("assets/louca.png e assets/toalha.png")
