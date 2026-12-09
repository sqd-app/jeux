"""Dessine les 10 illustrations de la démo Coup d'œil (SVG originaux) et écrit leur contenu.

    python3 tools/coup_d_oeil_demo.py
→ catalogue/coup-d-oeil/img/01.svg … 10.svg  +  tools/coup_d_oeil_demo.json (lignes de l'onglet Contenu)

Les bonnes réponses sont calculées à partir de ce qui est dessiné : impossible de se tromper.
"""
import json, math, os

ICI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ICI, '..', 'catalogue', 'coup-d-oeil', 'img')
W, H, K = 360, 240, '#000'
RED, BLUE, GREEN, YEL, PURP, ORA, WHITE, PINK = '#E0493C', '#3D6FE0', '#6FB853', '#F5C623', '#9B5DE5', '#F28C28', '#FFFFFF', '#F7A8C4'

def svg(bg, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
            f'<rect width="{W}" height="{H}" fill="{bg}"/>' + ''.join(body) + '</svg>')
def R(x, y, w, h, f, rx=0, sw=3): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{K}" stroke-width="{sw}"/>'
def C(x, y, r, f, sw=3): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{K}" stroke-width="{sw}"/>'
def E(x, y, rx, ry, f, sw=3, rot=0): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{K}" stroke-width="{sw}" transform="rotate({rot} {x} {y})"/>'
def P(d, f='none', sw=3): return f'<path d="{d}" fill="{f}" stroke="{K}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>'
def L(x1, y1, x2, y2, sw=3, c=K): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"/>'
def star(x, y, r, f=YEL):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * .45
        pts.append(f'{x + rr * math.cos(a):.1f},{y + rr * math.sin(a):.1f}')
    return f'<polygon points="{" ".join(pts)}" fill="{f}" stroke="{K}" stroke-width="2.5" stroke-linejoin="round"/>'
def plant(x, y):  # y = bas du pot
    return (P(f'M{x} {y-26} C{x-24} {y-40} {x-22} {y-62} {x-6} {y-60} C{x-4} {y-46} {x-2} {y-36} {x} {y-26}Z', GREEN) +
            P(f'M{x} {y-26} C{x+24} {y-42} {x+20} {y-66} {x+4} {y-62} C{x+2} {y-48} {x+2} {y-36} {x} {y-26}Z', GREEN) +
            P(f'M{x-14} {y-26} L{x+14} {y-26} L{x+10} {y} L{x-10} {y}Z', ORA))
def clock(x, y, r, h, m):
    a_m = math.radians(m * 6 - 90); a_h = math.radians((h % 12 + m / 60) * 30 - 90)
    ticks = ''.join(L(x + (r - 5) * math.cos(math.radians(i * 30)), y + (r - 5) * math.sin(math.radians(i * 30)),
                      x + (r - 1) * math.cos(math.radians(i * 30)), y + (r - 1) * math.sin(math.radians(i * 30)), 2) for i in range(12))
    return (C(x, y, r, WHITE) + ticks + L(x, y, x + r * .5 * math.cos(a_h), y + r * .5 * math.sin(a_h), 4) +
            L(x, y, x + r * .8 * math.cos(a_m), y + r * .8 * math.sin(a_m), 3) + C(x, y, 2.5, K, 1))
def car(x, y, f):  # y = bas des roues
    return (P(f'M{x} {y-14} L{x} {y-28} L{x+12} {y-28} L{x+20} {y-42} L{x+50} {y-42} L{x+60} {y-28} L{x+72} {y-28} L{x+72} {y-14}Z', f) +
            R(x + 24, y - 38, 12, 9, '#BFE3F5', 1, 2) + R(x + 40, y - 38, 13, 9, '#BFE3F5', 1, 2) + C(x + 16, y - 10, 9, '#333') + C(x + 56, y - 10, 9, '#333'))
def fish(x, y, f, flip=False):
    s = -1 if flip else 1
    return (E(x, y, 20, 12, f) + P(f'M{x-18*s} {y} L{x-32*s} {y-10} L{x-32*s} {y+10}Z', f) + C(x + 10 * s, y - 3, 2.5, K, 1))
def balloon(x, y, f):
    return E(x, y, 18, 23, f) + P(f'M{x} {y+23} C{x-8} {y+45} {x+8} {y+60} {x} {y+85}', 'none', 2)
def cloud(x, y):
    return P(f'M{x} {y} C{x-4} {y-16} {x+16} {y-22} {x+24} {y-12} C{x+30} {y-26} {x+56} {y-22} {x+56} {y-6} C{x+70} {y-6} {x+70} {y+12} {x+56} {y+12} L{x+4} {y+12} C{x-12} {y+12} {x-12} {y} {x} {y}Z', WHITE)

scenes = []

# 1. Le bureau : 3 plantes (2 sur l'étagère, 1 au sol)
b = [R(0, 200, W, 40, '#C9A27E', 0, 0), L(30, 92, 210, 92, 6), plant(70, 90), plant(160, 90), clock(290, 60, 26, 10, 10),
     R(20, 166, 230, 12, '#8B5E3C'), R(30, 178, 10, 34, '#8B5E3C'), R(230, 178, 10, 34, '#8B5E3C'),
     P('M70 166 L80 128 L150 128 L140 166Z', '#9AA4AE'), R(60, 162, 100, 6, '#6B7480', 2, 2),
     R(190, 140, 24, 26, RED, 3), P('M214 146 C226 146 226 160 214 160', 'none', 3), plant(310, 222)]
scenes.append(dict(bg='#F3EBDD', b=b,
    fr=['Combien de plantes y avait-il ?', '3', '2', '4', '5', 'Deux sur l’étagère, une au sol. Celle du sol, tout le monde l’oublie.'],
    en=['How many plants were there?', '3', '2', '4', '5', 'Two on the shelf, one on the floor. Everyone forgets the floor one.']))

# 2. Le ciel : ballons bleu, jaune, rouge, vert (pas de violet)
b = [C(320, 40, 24, YEL), cloud(40, 50), cloud(190, 36)] + [balloon(x, 120, f) for x, f in ((70, BLUE), (130, YEL), (190, RED), (250, GREEN))] + [R(0, 216, W, 24, GREEN, 0, 0)]
scenes.append(dict(bg='#CFE8FF', b=b,
    fr=['Quelle couleur de ballon n’y était PAS ?', 'Violet', 'Bleu', 'Jaune', 'Vert', 'Bleu, jaune, rouge et vert. Pas l’ombre d’un violet.'],
    en=['Which balloon colour was NOT there?', 'Purple', 'Blue', 'Yellow', 'Green', 'Blue, yellow, red and green. Not a hint of purple.']))

# 3. Le parking : 2 voitures rouges sur 6
cols = [RED, BLUE, WHITE, RED, YEL, '#444']
b = [R(0, 150, W, 90, '#9A9A9A', 0, 0)] + [L(20 + i * 70, 196, 60 + i * 70, 196, 4, WHITE) for i in range(5)]
b += [car(14 + (i % 3) * 116, 140 + (i // 3) * 92, cols[i]) for i in range(6)]
scenes.append(dict(bg='#DCE6EA', b=b,
    fr=['Combien de voitures rouges ?', '2', '1', '3', '0', 'Deux rouges sur six voitures. La blanche et la noire servaient de leurres.'],
    en=['How many red cars?', '2', '1', '3', '0', 'Two red cars out of six. The white and black ones were decoys.']))

# 4. L'aquarium : 7 poissons
fishes = [(60, 60, ORA, 0), (150, 48, ORA, 1), (250, 70, YEL, 0), (90, 130, ORA, 1), (200, 120, PURP, 0), (300, 150, ORA, 1), (140, 190, ORA, 0)]
b = [P('M30 240 C20 200 50 190 34 150 C24 120 46 110 40 90', 'none', 6), P('M330 240 C340 210 314 196 326 170', 'none', 6)]
b += [fish(x, y, f, fl) for x, y, f, fl in fishes] + [C(x, y, r, 'none', 2) for x, y, r in ((276, 40, 5), (284, 24, 4), (110, 100, 4))]
scenes.append(dict(bg='#BDE7F0', b=b,
    fr=['Combien de poissons ?', '7', '5', '6', '8', 'Sept poissons : cinq orange, un jaune et un violet.'],
    en=['How many fish?', '7', '5', '6', '8', 'Seven fish: five orange, one yellow and one purple.']))

# 5. L'horloge : 3 h 45
b = [R(40, 40, 120, 150, WHITE, 6), R(40, 40, 120, 34, RED, 6), clock(255, 115, 70, 3, 45)]
b += [R(56 + (i % 4) * 25, 86 + (i // 4) * 24, 16, 16, '#EEE', 2, 2) for i in range(16)]
scenes.append(dict(bg='#FBE9D7', b=b,
    fr=['Quelle heure indiquait l’horloge ?', '3 h 45', '9 h 15', '4 h 45', '3 h 15', 'La grande aiguille sur le 9, la petite presque sur le 4 : 3 h 45.'],
    en=['What time did the clock show?', '3:45', '9:15', '4:45', '3:15', 'Minute hand on the 9, hour hand almost on the 4: 3:45.']))

# 6. La maison : 6 fenêtres
b = [R(0, 205, W, 35, GREEN, 0, 0), R(90, 100, 180, 110, '#F2D5A0'), P('M80 104 L180 40 L280 104Z', RED), R(220, 50, 20, 34, '#9A6B4F')]
WIN = [(108, 116), (162, 116), (216, 116), (108, 160), (216, 160)]  # 3 en haut, 2 en bas, la porte au milieu
b += [R(x, y, 28, 26, '#BFE3F5', 2) for x, y in WIN]
b += [R(164, 166, 32, 44, '#8B5E3C', 2), R(300, 150, 14, 58, '#8B5E3C'), C(307, 132, 30, GREEN)]
scenes.append(dict(bg='#DFF0FF', b=b,
    fr=['Combien de fenêtres avait la maison ?', str(len(WIN)), '4', '6', '7', 'Trois en haut, deux en bas. La porte ne compte pas.'],
    en=['How many windows did the house have?', str(len(WIN)), '4', '6', '7', 'Three upstairs, two downstairs. The door doesn’t count.']))

# 7. La corbeille : 4 citrons, 3 oranges, 2 pommes
b = [P('M60 150 L300 150 L270 214 L90 214Z', '#C68B59')]
fr_ = [(100, 128, 'L'), (140, 120, 'O'), (180, 126, 'L'), (220, 118, 'P'), (258, 128, 'O'), (120, 96, 'L'), (165, 92, 'O'), (210, 90, 'L'), (244, 100, 'P')]
for x, y, k in fr_:
    if k == 'L': b.append(E(x, y, 20, 14, YEL))
    elif k == 'O': b.append(C(x, y, 18, ORA))
    else: b += [C(x, y, 17, RED), P(f'M{x} {y-17} L{x+3} {y-26}', 'none', 3), E(x + 9, y - 24, 6, 3, GREEN, 2, -20)]
assert [k for *_, k in fr_].count('L') == 4 and [k for *_, k in fr_].count('O') == 3 and [k for *_, k in fr_].count('P') == 2
scenes.append(dict(bg='#FFF4D6', b=b,
    fr=['Quel fruit était le plus nombreux ?', 'Les citrons', 'Les oranges', 'Les pommes', 'Les kiwis', 'Quatre citrons, trois oranges, deux pommes. Et zéro kiwi.'],
    en=['Which fruit was there the most of?', 'Lemons', 'Oranges', 'Apples', 'Kiwis', 'Four lemons, three oranges, two apples. And zero kiwis.']))

# 8. La nuit : 5 étoiles
b = [P('M300 30 C270 40 262 84 290 104 C250 104 236 60 256 38 C266 28 286 26 300 30Z', YEL)]
b += [star(x, y, r) for x, y, r in ((50, 50, 12), (130, 30, 9), (190, 80, 13), (90, 120, 10), (230, 150, 9))]
b += [R(0, 190, W, 50, '#0F1730', 0, 0), R(30, 150, 50, 50, '#26304F', 0, 2), R(250, 130, 70, 70, '#26304F', 0, 2), R(262, 146, 12, 12, YEL, 0, 2), R(290, 170, 12, 12, YEL, 0, 2)]
scenes.append(dict(bg='#1E2A4A', b=b,
    fr=['Combien d’étoiles brillaient dans le ciel ?', '5', '4', '6', '7', 'Cinq étoiles. Les fenêtres allumées ne comptent pas.'],
    en=['How many stars were shining in the sky?', '5', '4', '6', '7', 'Five stars. The lit windows don’t count.']))

# 9. Les formes : un triangle au centre
def shape(kind, x, y, f):
    if kind == 'c': return C(x, y, 22, f)
    if kind == 's': return R(x - 21, y - 21, 42, 42, f)
    if kind == 't': return P(f'M{x} {y-24} L{x+25} {y+20} L{x-25} {y+20}Z', f)
    return star(x, y, 26, f)
grid = [('c', BLUE), ('s', RED), ('c', YEL), ('s', GREEN), ('t', PURP), ('s', BLUE), ('c', RED), ('a', YEL), ('c', GREEN)]
b = [shape(k, 120 + (i % 3) * 60, 60 + (i // 3) * 60, f) for i, (k, f) in enumerate(grid)]
assert grid[4][0] == 't' and [k for k, _ in grid].count('t') == 1
scenes.append(dict(bg='#FFFFFF', b=b,
    fr=['Quelle forme était au centre ?', 'Un triangle', 'Un cercle', 'Un carré', 'Une étoile', 'Un triangle violet, le seul de la grille.'],
    en=['Which shape was in the middle?', 'A triangle', 'A circle', 'A square', 'A star', 'A purple triangle, the only one in the grid.']))

# 10. Le salon : le chat est sur le canapé
b = [R(0, 200, W, 40, '#C9A27E', 0, 0), R(250, 30, 80, 70, '#BFE3F5'), L(290, 30, 290, 100), L(250, 65, 330, 65),
     R(20, 120, 150, 60, BLUE, 10), R(10, 110, 26, 80, BLUE, 8), R(154, 110, 26, 80, BLUE, 8), R(36, 150, 118, 30, '#5B86E8', 6),
     E(95, 138, 26, 14, ORA), C(118, 128, 12, ORA), P('M110 120 L112 108 L118 118', ORA, 2.5), P('M120 118 L126 108 L128 120', ORA, 2.5),
     P('M70 140 C56 136 54 124 62 120', 'none', 3),
     R(220, 150, 110, 10, '#8B5E3C'), R(230, 160, 8, 44, '#8B5E3C'), R(312, 160, 8, 44, '#8B5E3C'), P('M240 214 L300 214 L294 236 L246 236Z', '#D9B27C')]
scenes.append(dict(bg='#F6EEE3', b=b,
    fr=['Où était le chat ?', 'Sur le canapé', 'Sous la table', 'Devant la fenêtre', 'Dans le carton', 'Roulé en boule sur le canapé. Évidemment.'],
    en=['Where was the cat?', 'On the sofa', 'Under the table', 'By the window', 'In the box', 'Curled up on the sofa. Obviously.']))

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    rows = []
    for i, s in enumerate(scenes, 1):
        name = f'{i:02d}.svg'
        open(os.path.join(OUT, name), 'w', encoding='utf-8').write(svg(s['bg'], s['b']))
        rows.append({'img': 'img/' + name, 'fr': s['fr'], 'en': s['en'], 'src': 'Illustration SquadEasy'})
    json.dump(rows, open(os.path.join(ICI, 'coup_d_oeil_demo.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(len(rows), 'illustrations dans', os.path.relpath(OUT))
