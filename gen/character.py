"""Personaje original estilo 'fantasma bio-exorcista': pelo verde, cara palida
con ojeras, traje a rayas. Se dibuja en una capa de 60x60 por pose."""
from pixel import new, px, rect, line, disc, bitmap, outline, C

HAIR = [
    ".....G......G....G....",
    ".G...GG....GG...GG..G.",
    ".GG..GLG..GLG..GLG.GG.",
    "..GG.GLGG.GLGG.GLGGG..",
    "..GGGGLGGGGLGGGGLGGG..",
    ".GGLGGGGLGGGGLGGGGLGG.",
    "GGLGGGLGGGGLGGGLGGGGGG",
    "GGGGLGGGGLGGGGGLGGGDGG",
    ".GDGGGGDGGGGDGGGGDGGG.",
    "GGDGGDGGGDGGDGGGDGGDGG",
    ".GDD.GD.GD..DG.DG.DDG.",
    "GGD..D...D....D.D..DGG",
    ".GD................DG.",
    "GGD................DGG",
    ".GD................GG.",
    "GG..................GG",
    ".G..................G.",
]
HAIR_WET = [
    ".....GGGGGGGGGGGG.....",
    "...GGGGGGGGGGGGGGGG...",
    "..GGDGGGDGGGGDGGGDGG..",
    ".GGDGGDGGGDGGDGGGDGGG.",
    ".GD.GD.GD..DG.DG.DDGG.",
    ".GD..D..D...D..D..DG..",
    ".GD...............DG..",
    ".GD...............DG..",
    ".GD...............DG..",
    ".G.................G..",
    ".G.................G..",
    ".D.................D..",
]
HAIR_MAP = {'G': 'hair', 'L': 'hair3', 'D': 'hair2'}


def stripes(im, x0, y0, x1, y1, phase=0):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            px(im, x, y, 'wht' if ((x + phase) // 2) % 2 == 0 else 'blk')


def sleeve(im, pts, hand=True, fist=False):
    line(im, pts, 'blk', 3)
    line(im, pts, 'wht', 1)
    if hand:
        hx, hy = pts[-1]
        disc(im, hx, hy, 2 if fist else 1, 'skin')
        px(im, hx, hy, 'skin2' if fist else 'skin')


ARMS = {
    # (brazo de atras, brazo de adelante) como polilineas desde el hombro
    'type0': ([(13, 32), (24, 37), (29, 38)], [(23, 31), (29, 36), (34, 37)]),
    'type1': ([(13, 32), (24, 36), (30, 37)], [(23, 31), (29, 37), (33, 38)]),
    'fist':  ([(13, 32), (24, 37), (29, 38)], [(23, 31), (28, 27), (28, 21)]),
    'fist2': ([(13, 32), (24, 37), (29, 38)], [(23, 31), (29, 26), (30, 20)]),
    'kiss':  ([(13, 32), (12, 38), (13, 43)], [(23, 31), (28, 30), (26, 25)]),
    'blow':  ([(13, 32), (12, 38), (13, 43)], [(23, 31), (30, 28), (37, 25)]),
    'flail': ([(13, 31), (9, 24), (7, 18)], [(23, 31), (28, 24), (31, 18)]),
    'flail2': ([(13, 31), (8, 25), (5, 21)], [(23, 31), (29, 25), (33, 21)]),
    'down':  ([(13, 32), (11, 38), (11, 43)], [(23, 31), (25, 37), (25, 42)]),
    'shield': ([(13, 31), (9, 22), (14, 11)], [(23, 31), (28, 22), (23, 11)]),
    'fwd':   ([(13, 32), (24, 33), (33, 33)], [(23, 31), (30, 32), (37, 31)]),
    'drum0': ([(13, 32), (24, 37), (29, 38)], [(23, 31), (29, 37), (36, 38)]),
    'drum1': ([(13, 32), (24, 37), (29, 38)], [(23, 31), (29, 36), (36, 36)]),
    'hips':  ([(13, 32), (9, 37), (13, 41)], [(23, 31), (27, 37), (23, 41)]),
}


def legs(im, mode):
    if mode == 'sit':
        stripes(im, 14, 42, 30, 46)
        stripes(im, 27, 46, 31, 56)
        rect(im, 27, 57, 34, 59, 'blk')
        rect(im, 31, 57, 33, 57, 'gry')
    elif mode == 'stand':
        stripes(im, 13, 45, 17, 53)
        stripes(im, 19, 45, 23, 53)
        rect(im, 12, 54, 18, 56, 'blk')
        rect(im, 19, 54, 25, 56, 'blk')
    elif mode == 'kickprep':
        stripes(im, 13, 45, 17, 53)
        rect(im, 12, 54, 18, 56, 'blk')
        stripes(im, 18, 41, 26, 45)
        stripes(im, 22, 45, 26, 51)
        rect(im, 22, 51, 28, 53, 'blk')
    elif mode == 'kick':
        stripes(im, 13, 45, 17, 53)
        rect(im, 12, 54, 18, 56, 'blk')
        stripes(im, 18, 43, 36, 47)
        rect(im, 37, 41, 40, 48, 'blk')
        rect(im, 38, 42, 38, 47, 'gry')
    elif mode in ('walk0', 'walk1'):
        a, b = ((10, 24), (16, 20)) if mode == 'walk0' else ((14, 20), (12, 22))
        line(im, [(15, 45), (a[0] + 2, 54)], 'blk', 5)
        line(im, [(15, 45), (a[0] + 2, 54)], 'wht', 1)
        line(im, [(20, 45), (a[1], 54)], 'blk', 5)
        line(im, [(20, 45), (a[1], 54)], 'wht', 1)
        rect(im, a[0], 54, a[0] + 5, 56, 'blk')
        rect(im, a[1] - 1, 54, a[1] + 4, 56, 'blk')
    elif mode == 'tail':  # fantasma: cola espectral
        for i, y in enumerate(range(45, 57)):
            w = max(1, 6 - i // 2)
            cx = 18 + (i // 3) * (-1 if i % 2 else 1)
            stripes(im, cx - w, y, cx + w, y)


def head(im, eyes, mouth, red, dx, dy, hair):
    sk, sk2 = ('rskin', 'rskin2') if red else ('skin', 'skin2')
    o = lambda x, y: (x + dx, y + dy)
    # cuello y cabeza
    rect(im, *o(16, 27), *o(19, 29), sk2)
    rect(im, *o(11, 14), *o(26, 27), sk)
    rect(im, *o(12, 13), *o(25, 28), sk)
    rect(im, *o(25, 15), *o(25, 27), sk2)
    rect(im, *o(13, 28), *o(24, 28), sk2)
    rect(im, *o(10, 19), *o(10, 22), sk2)
    # ojeras + ojos
    rect(im, *o(13, 17), *o(17, 21), 'bag')
    rect(im, *o(19, 17), *o(23, 21), 'bag')
    if eyes in ('open', 'angry', 'half'):
        y0 = 19 if eyes == 'half' else 18
        rect(im, *o(14, y0), *o(16, 19), 'eye')
        rect(im, *o(20, y0), *o(22, 19), 'eye')
        rect(im, *o(16, y0), *o(16, 19), 'pupil')
        rect(im, *o(22, y0), *o(22, 19), 'pupil')
        if eyes == 'half':
            line(im, [o(14, 18), o(16, 18)], 'ol')
            line(im, [o(20, 18), o(22, 18)], 'ol')
    elif eyes == 'shock':
        rect(im, *o(13, 17), *o(17, 20), 'eye')
        rect(im, *o(19, 17), *o(23, 20), 'eye')
        px(im, *o(15, 18), 'pupil')
        px(im, *o(21, 18), 'pupil')
    elif eyes == 'closed':
        for x0 in (14, 20):
            px(im, *o(x0, 19), 'ol'); px(im, *o(x0 + 1, 18), 'ol'); px(im, *o(x0 + 2, 19), 'ol')
    elif eyes == 'x':
        for x0 in (14, 20):
            for k in range(3):
                px(im, *o(x0 + k, 17 + k), 'ol'); px(im, *o(x0 + 2 - k, 17 + k), 'ol')
    # cejas
    if eyes == 'angry':
        line(im, [o(13, 14), o(17, 17)], 'ol')
        line(im, [o(19, 17), o(23, 14)], 'ol')
        bitmap(im, 24 + dx, 10 + dy, ["R.R", ".R.", "R.R"], {'R': 'red'})
    elif eyes == 'shock':
        line(im, [o(13, 15), o(17, 15)], 'ol')
        line(im, [o(19, 15), o(23, 15)], 'ol')
    else:
        line(im, [o(13, 16), o(17, 16)], 'ol')
        line(im, [o(19, 16), o(23, 16)], 'ol')
    # nariz
    rect(im, *o(18, 20), *o(19, 22), sk2)
    px(im, *o(19, 22), 'ol')
    # boca
    if mouth == 'grin':
        rect(im, *o(15, 24), *o(22, 25), 'teeth')
        line(im, [o(15, 26), o(22, 26)], 'ol')
        px(im, *o(17, 25), 'ol'); px(im, *o(20, 24), 'ol')
        px(im, *o(14, 23), 'ol'); px(im, *o(23, 23), 'ol')
    elif mouth == 'grit':
        rect(im, *o(14, 23), *o(23, 26), 'ol')
        rect(im, *o(15, 24), *o(22, 25), 'teeth')
        line(im, [o(15, 24), o(22, 25)], 'ol')
        for x in (17, 19, 21):
            px(im, *o(x, 24), 'ol'); px(im, *o(x, 25), 'ol')
    elif mouth == 'yell':
        rect(im, *o(15, 23), *o(22, 27), 'ol')
        rect(im, *o(16, 24), *o(21, 26), 'mouth')
        rect(im, *o(16, 24), *o(21, 24), 'teeth')
    elif mouth == 'kiss':
        rect(im, *o(23, 23), *o(26, 26), 'lips')
        px(im, *o(25, 24), 'mouth'); px(im, *o(25, 25), 'mouth')
        px(im, *o(27, 24), 'lips'); px(im, *o(27, 25), 'lips')
    elif mouth == 'O':
        rect(im, *o(17, 23), *o(20, 26), 'ol')
        rect(im, *o(18, 24), *o(19, 25), 'mouth')
    elif mouth == 'frown':
        line(im, [o(15, 25), o(21, 25)], 'ol')
        px(im, *o(14, 26), 'ol'); px(im, *o(22, 26), 'ol')
    else:  # flat
        line(im, [o(15, 25), o(21, 25)], 'ol')
    # pelo
    if hair == 'wet':
        bitmap(im, 7 + dx, 9 + dy, HAIR_WET, {'G': 'hair2', 'D': 'hair2'})
        bitmap(im, 7 + dx, 9 + dy, [r.replace('D', '.') for r in HAIR_WET[:3]], {'G': 'hair'})
    else:
        if hair == 'zap':
            for (x0, x1) in ((9, 5), (13, 11), (18, 18), (23, 26), (27, 31)):
                line(im, [(x0 + dx, 8 + dy), (x1 + dx, 0 + dy)], 'hair3', 2)
        bitmap(im, 7 + dx, 3 + dy, HAIR, HAIR_MAP)


def body(im, arms_mode, legs_mode):
    back, front = ARMS[arms_mode]
    sleeve(im, back)
    legs(im, legs_mode)
    stripes(im, 12, 29, 23, 44)
    rect(im, 11, 30, 24, 31, 'blk')
    stripes(im, 11, 31, 24, 31)
    for i, y in enumerate(range(29, 37)):
        k = i // 2
        rect(im, 14 + k, y, 21 - k, y, 'wht')
    rect(im, 17, 29, 18, 34, 'blk')
    px(im, 17, 29, 'mouth'); px(im, 18, 29, 'mouth')
    fist = arms_mode.startswith('fist')
    sleeve(im, front, fist=fist)


def render(eyes='open', mouth='grin', arms='type0', legs='sit', hair='normal',
           red=False, hdx=0, hdy=0):
    im = new()
    body(im, arms, legs)
    head(im, eyes, mouth, red, hdx, hdy, hair)
    # el brazo de adelante pasa por delante de la cara en ciertas poses
    if arms in ('kiss', 'shield'):
        sleeve(im, ARMS[arms][1])
    return outline(im)


def ghostify(layer, alpha=150):
    """Version fantasma: palida, celeste y semitransparente."""
    out = layer.copy()
    p = out.load()
    for y in range(out.height):
        for x in range(out.width):
            r, g, b, a = p[x, y]
            if a == 0:
                continue
            lum = (r * 3 + g * 4 + b) // 8
            if lum < 50:
                p[x, y] = (70, 120, 150, min(a, alpha + 40))
            else:
                v = 150 + lum * 105 // 255
                p[x, y] = (v - 30, v, min(255, v + 20), alpha)
    return out
