"""Cada gag devuelve una lista de (frame RGBA 64x64, duracion_ms)."""
from PIL import Image
from pixel import new
from character import render, ghostify
import scene as S


def compose(mode='code', t=0, char=None, cdx=0, cdy=0, cx=0, cy=0, tilt=False,
            cracked=False, before=(), after=(), ghost=None, chair_on=True, kb=True,
            rot=None, hdx=None, hdy=None):
    im = S.base_scene(mode, t, cdx, cdy, tilt, cracked, chair_on, kb)
    for fx in before:
        fx(im)
    if char is not None:
        char = dict(char)
        if hdx is not None:
            char['hdx'] = hdx
        if hdy is not None:
            char['hdy'] = hdy
        layer = render(**char)
        if rot is not None:
            ang, center = rot
            layer = layer.rotate(ang, resample=Image.NEAREST, center=center)
        if ghost is not None:
            layer = ghostify(layer, ghost)
        im.alpha_composite(layer, (cx, cy)) if cx >= 0 and cy >= 0 else _paste_neg(im, layer, cx, cy)
    for fx in after:
        fx(im)
    return im


def _paste_neg(im, layer, cx, cy):
    big = new()
    big.alpha_composite(layer.crop((max(0, -cx), max(0, -cy), 64, 64)), (max(0, cx), max(0, cy)))
    im.alpha_composite(big)


SIT = dict(legs='sit')


def type_(n=8, ms=130, mode='code', t0=0, eyes='open', mouth='grin'):
    out = []
    for i in range(n):
        arms = 'type0' if i % 2 == 0 else 'type1'
        e = eyes if i % 7 != 6 else 'closed'  # parpadeo
        out.append((compose(mode, t0 + i, dict(eyes=e, mouth=mouth, arms=arms, **SIT), hdy=0), ms))
    return out




def hold(frames, ms):
    """Repite el ultimo frame con otra duracion (pausas dramaticas)."""
    return [(frames[-1][0], ms)]


def angry():
    out = []
    out += type_(4, 120)
    out.append((compose('error', 0, dict(eyes='shock', mouth='O', arms='type0', **SIT)), 600))
    for i in range(8):
        arms = 'fist' if i % 2 == 0 else 'fist2'
        out.append((compose('error', i, dict(eyes='angry', mouth='yell' if i % 2 else 'grit', arms=arms,
                                             red=i >= 2, hdx=(i % 2) * 1, **SIT),
                            cdx=(i % 2), after=[lambda im, i=i: S.symbols(im, 28, 2, i),
                                                lambda im, i=i: S.ear_smoke(im, i) if i >= 4 else None]),
                    150))
    out.append((compose('error', 0, dict(eyes='angry', mouth='grit', arms='type0', red=True, **SIT),
                        after=[lambda im: S.vein(im, 25, 6)]), 700))
    out.append((compose('code', 0, dict(eyes='half', mouth='frown', arms='type0', **SIT)), 500))
    return out


def kiss():
    out = []
    out.append((compose('code', 0, dict(eyes='half', mouth='grin', arms='type0', **SIT)), 400))
    for i in range(3):
        out.append((compose('heart', 0, dict(eyes='closed', mouth='kiss', arms='kiss', **SIT)), 320))
        for k in range(4):
            out.append((compose('heart', k, dict(eyes='half', mouth='kiss' if k < 1 else 'grin', arms='blow', **SIT),
                                after=[lambda im, k=k, i=i: S.hearts(im, k + 1 + i, (31, 22))]), 130))
    out.append((compose('heart', 0, dict(eyes='closed', mouth='grin', arms='type0', **SIT)), 600))
    return out


def kick():
    out = []
    out.append((compose('error', 0, dict(eyes='angry', mouth='grit', arms='type0', red=True, **SIT)), 400))
    out.append((compose('error', 1, dict(eyes='angry', mouth='grit', arms='hips', legs='stand'), cy=-2,
                        chair_on=True), 350))
    out.append((compose('error', 2, dict(eyes='angry', mouth='yell', arms='flail', legs='kickprep'), cy=-2), 260))
    out.append((compose('glitch', 3, dict(eyes='angry', mouth='yell', arms='flail2', legs='kick'), cy=-2,
                        cdx=3, cdy=-3, after=[lambda im: S.pow_burst(im, 36, 36)]), 140))
    out.append((compose('glitch', 4, dict(eyes='angry', mouth='grin', arms='flail2', legs='kick'), cy=-2,
                        cdx=-2, cdy=-1, after=[lambda im: S.pow_burst(im, 37, 35)]), 140))
    for i in range(4):
        out.append((compose('glitch' if i < 2 else 'off', 5 + i, dict(eyes='open', mouth='grin', arms='hips',
                                                                      legs='stand'), cy=-2,
                            cdx=(1 if i % 2 else -1) if i < 2 else 0, tilt=i >= 2, cracked=True,
                            after=[lambda im, i=i: S.smoke_column(im, 52, 14, i, 3, dark=True)]), 160))
    out.append((compose('off', 9, dict(eyes='half', mouth='grin', arms='hips', legs='stand'), cy=-2, tilt=True,
                        cracked=True, after=[lambda im: S.smoke_column(im, 52, 14, 9, 3, dark=True)]), 900))
    out.append((compose('off', 0, dict(eyes='shock', mouth='O', arms='down', **SIT), tilt=True, cracked=True), 500))
    out.append((compose('code', 0, dict(eyes='half', mouth='flat', arms='type0', **SIT)), 400))
    return out


def ghost():
    out = []
    base = dict(eyes='open', mouth='grin', arms='type0', **SIT)
    out.append((compose('code', 0, dict(base, eyes='closed')), 400))
    for a in (220, 170, 120):
        out.append((compose('code', 0, base, ghost=a), 160))
    for i in range(10):
        bob = [0, -1, -2, -3, -2, -1][i % 6]
        arms = 'flail' if i % 2 == 0 else 'flail2'
        out.append((compose('code', i, dict(eyes='open' if i % 4 else 'closed', mouth='yell' if i in (4, 5) else 'grin',
                                            arms=arms, legs='tail'), cy=-6 + bob, ghost=110,
                            after=[lambda im, i=i: S.text(im, 36, 4, 'BOO', 'wht') if i in (4, 5) else None]), 170))
    for a in (120, 170, 220):
        out.append((compose('code', 0, base, ghost=a), 160))
    out.append((compose('code', 0, base), 400))
    return out


def smoke():
    out = []
    out += type_(4, 110)
    for i in range(10):
        out.append((compose('glitch' if i % 3 == 0 else 'code', i,
                            dict(eyes='shock' if i < 5 else 'half', mouth='O' if i < 5 else 'frown',
                                 arms='type0' if i < 3 else 'shield', **SIT),
                            after=[lambda im, i=i: S.smoke_column(im, 50, 13, i, 3 + i // 3, spread=2),
                                   lambda im, i=i: S.smoke_column(im, 57, 14, i + 4, 2 + i // 4, dark=True)]), 150))
    # tos: humo tambien de la cabeza
    for i in range(4):
        out.append((compose('off', i, dict(eyes='x', mouth='O', arms='down', **SIT), hdx=-(i % 2),
                            after=[lambda im, i=i: S.ear_smoke(im, i + 2),
                                   lambda im, i=i: S.smoke_column(im, 52, 13, i + 10, 3, dark=True)]), 170))
    out.append((compose('code', 0, dict(eyes='half', mouth='flat', arms='type0', **SIT)), 500))
    return out


def water():
    out = []
    out.append((compose('code', 0, dict(eyes='open', mouth='grin', arms='type0', **SIT),
                        after=[lambda im: S.rain_cloud(im, 0, dx=-4)]), 400))
    out.append((compose('code', 0, dict(eyes='shock', mouth='O', arms='type0', **SIT),
                        after=[lambda im: S.rain_cloud(im, 0)]), 400))
    for i in range(12):
        wet = i >= 3
        out.append((compose('rain' if i > 6 else 'code', i,
                            dict(eyes='half' if wet else 'shock', mouth='frown', arms='down', hair='wet' if wet else 'normal', **SIT),
                            before=[lambda im, i=i: S.puddle(im, i // 3)],
                            after=[lambda im, i=i: S.rain_cloud(im, i),
                                   lambda im, i=i: S.raindrops(im, i),
                                   lambda im, i=i: S.splash(im, 18, 7, i)]), 130))
    out.append((compose('rain', 0, dict(eyes='half', mouth='frown', arms='down', hair='wet', **SIT),
                        before=[lambda im: S.puddle(im, 4)],
                        after=[lambda im: S.drip(im, 9, 30), lambda im: S.drip(im, 27, 34)]), 900))
    out.append((compose('code', 0, dict(eyes='half', mouth='flat', arms='type0', hair='wet', **SIT),
                        before=[lambda im: S.puddle(im, 4)], after=[lambda im: S.drip(im, 26, 38)]), 700))
    return out


def trip():
    out = []
    banana = lambda im: S.banana(im, 26, 59)  # noqa: E731
    st = dict(eyes='open', mouth='grin', arms='hips', legs='stand')
    out.append((compose('code', 0, dict(st, arms='down'), cy=-2, before=[banana]), 350))
    for i, x in enumerate((0, 2, 4, 6)):
        out.append((compose('code', i, dict(st, arms='down', legs='walk0' if i % 2 == 0 else 'walk1'),
                            cx=x, cy=-2, before=[banana]), 150))
    out.append((compose('code', 0, dict(st, eyes='shock', mouth='O', arms='flail', legs='walk1'),
                        cx=7, cy=-3, rot=(-15, (18, 56))), 140))
    out.append((compose('code', 0, dict(st, eyes='shock', mouth='yell', arms='flail2', legs='walk0'),
                        cx=4, cy=-4, rot=(-45, (18, 56)),
                        after=[lambda im: S.banana(im, 40, 54)]), 140))
    lie = dict(eyes='x', mouth='O', arms='flail', legs='stand')
    for i in range(8):
        out.append((compose('code', i, lie, cx=-10, cy=-8, rot=(-90, (18, 56)),
                            after=[lambda im, i=i: S.stars_ring(im, 50, 49, i, 3, 7),
                                   lambda im: S.banana(im, 44, 58)]), 140))
    out.append((compose('code', 0, dict(st, eyes='half', mouth='frown', arms='down', legs='walk1'),
                        cx=2, cy=-2, rot=(-40, (18, 56)), after=[lambda im: S.banana(im, 44, 58)]), 300))
    out.append((compose('code', 0, dict(st, eyes='half', mouth='frown', arms='hips'), cx=2, cy=-2,
                        after=[lambda im: S.banana(im, 44, 58)]), 400))
    out.append((compose('code', 0, dict(eyes='half', mouth='flat', arms='type0', legs='sit')), 400))
    return out


def bsod():
    out = []
    out += type_(4, 110)
    out.append((compose('bsod', 0, dict(eyes='shock', mouth='O', arms='type0', **SIT)), 700))
    for i in range(8):
        out.append((compose('bsod', i, dict(eyes='angry', mouth='grit', arms='drum0' if i % 2 else 'drum1',
                                            red=i > 3, **SIT), hdy=(i % 2), cdy=-(i % 2)), 90))
    out.append((compose('bsod', 0, dict(eyes='x', mouth='frown', arms='down', **SIT)), 900))
    out.append((compose('code', 0, dict(eyes='half', mouth='flat', arms='type0', **SIT)), 400))
    return out


def worm():
    out = []
    out += type_(2, 130)
    for i, h in enumerate((2, 6, 11, 16, 20, 22, 22, 22, 22, 18, 12, 6, 1)):
        scared = 2 <= i <= 10
        out.append((compose('worm', i, dict(eyes='shock' if scared else 'open', mouth='yell' if scared else 'grin',
                                            arms='shield' if scared else 'type0', hair='zap' if 4 <= i <= 8 else 'normal',
                                            **SIT), hdx=-1 if scared else 0,
                            before=[lambda im, h=h, i=i: S.worm(im, h, i)]), 140 if h < 22 else 220))
    out.append((compose('code', 0, dict(eyes='half', mouth='grin', arms='type0', **SIT)), 500))
    return out


def stretch_hover():
    """Hover del mouse: lo asustas y se hace fantasma un toque."""
    out = []
    for i in range(6):
        out.append((compose('code', i, dict(eyes='open', mouth='grin' if i % 3 else 'yell',
                                            arms='flail' if i % 2 else 'flail2', legs='tail'),
                            cy=-5 + [0, -1, -2, -1, 0, 1][i], ghost=120), 150))
    return out


def drag(direction=1):
    """Arrastrado: fantasma pataleando."""
    out = []
    for i in range(6):
        im = compose('code', i, dict(eyes='shock', mouth='yell', arms='flail' if i % 2 else 'flail2',
                                     legs='walk0' if i % 2 else 'walk1'), cy=-4, chair_on=True)
        if direction < 0:
            im = im.transpose(Image.FLIP_LEFT_RIGHT)
        out.append((im, 120))
    return out


GAGS = {
    'tipear': lambda: type_(8, 130),
    'enojarse': angry,
    'besos': kiss,
    'patear': kick,
    'fantasma': ghost,
    'humo': smoke,
    'agua': water,
    'tropezar': trip,
    'pantallazo_azul': bsod,
    'gusano': worm,
}
