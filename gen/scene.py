"""Escenario (silla, escritorio, compu CRT) y efectos (humo, agua, corazones...)."""
import math
from PIL import Image
from pixel import new, px, rect, orect, line, disc, bitmap, text, outline, C
from pixel import HEART, HEART_S, STAR, STAR_S, VEIN, POW, BANANA


def chair(im):
    rect(im, 4, 27, 8, 50, 'ol')
    rect(im, 5, 28, 7, 49, 'chair')
    px(im, 6, 29, 'chair2')
    rect(im, 8, 46, 30, 50, 'ol')
    rect(im, 9, 47, 29, 49, 'chair')
    rect(im, 9, 49, 29, 49, 'chair2')
    rect(im, 17, 51, 20, 55, 'ol')
    rect(im, 11, 56, 27, 58, 'ol')
    rect(im, 12, 57, 26, 57, 'gry')
    for x in (12, 26):
        rect(im, x - 1, 59, x + 1, 61, 'ol')


def desk(im):
    rect(im, 30, 40, 63, 44, 'ol')
    rect(im, 31, 41, 63, 42, 'wood')
    rect(im, 31, 43, 63, 43, 'wood2')
    rect(im, 33, 45, 36, 61, 'ol')
    rect(im, 34, 45, 35, 61, 'wood2')
    rect(im, 59, 45, 62, 61, 'ol')
    rect(im, 60, 45, 61, 61, 'wood2')


def keyboard(im, dy=0):
    rect(im, 28, 37 + dy, 41, 39 + dy, 'ol')
    rect(im, 29, 38 + dy, 40, 38 + dy, 'key')
    for x in range(29, 41, 2):
        px(im, x, 38 + dy, 'key2')


def screen_content(im, x0, y0, x1, y1, mode, t):
    w, h = x1 - x0 + 1, y1 - y0 + 1
    if mode == 'code':
        rect(im, x0, y0, x1, y1, 'scr')
        for i in range(h // 2):
            seed = (i + t) * 7919
            indent = (seed >> 3) % 4
            ln = 3 + (seed >> 5) % (w - 5)
            c = 'code' if (i + t) % 3 else 'code2'
            line(im, [(x0 + 1 + indent, y0 + 1 + i * 2), (min(x1 - 1, x0 + 1 + indent + ln), y0 + 1 + i * 2)], c)
        if t % 2 == 0:
            rect(im, x0 + 2, y1 - 1, x0 + 3, y1 - 1, 'code')
    elif mode == 'error':
        rect(im, x0, y0, x1, y1, 'scr')
        rect(im, x0 + 1, y0 + 2, x1 - 1, y1 - 1, 'red' if t % 2 == 0 else 'org')
        rect(im, x0 + 1, y0 + 2, x1 - 1, y0 + 3, 'ol')
        text(im, x0 + w // 2 - 1, y0 + 5, '!', 'wht')
        text(im, x0 + 2, y0 + 5, 'X' if False else '', 'wht')
    elif mode == 'bsod':
        rect(im, x0, y0, x1, y1, 'bsod')
        text(im, x0 + 2, y0 + 2, ':(', 'wht')
        for i in range(3):
            line(im, [(x0 + 2, y0 + 9 + i * 2), (x1 - 2 - (i * 3) % 5, y0 + 9 + i * 2)], 'wht')
    elif mode == 'off':
        rect(im, x0, y0, x1, y1, 'ol')
        px(im, x0 + w // 2, y0 + h // 2, 'gry')
    elif mode == 'glitch':
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                v = ((x * 31 + y * 17 + t * 13) * 2654435761) >> 7
                px(im, x, y, ['red', 'green', 'bsod', 'wht', 'ol', 'yel'][v % 6])
    elif mode == 'heart':
        rect(im, x0, y0, x1, y1, 'scr')
        bitmap(im, x0 + w // 2 - 2, y0 + h // 2 - 2, HEART, {'X': 'heart'})
    elif mode == 'worm':
        rect(im, x0, y0, x1, y1, (226, 170, 90, 255))
        rect(im, x0, y1 - 3, x1, y1, (190, 130, 60, 255))
    elif mode == 'rain':
        rect(im, x0, y0, x1, y1, 'scr')
        for i in range(6):
            x = x0 + 1 + (i * 5 + t) % (w - 2)
            y = y0 + (i * 7 + t * 3) % h
            px(im, x, y, 'water2')


def computer(im, mode='code', t=0, dx=0, dy=0, tilt=False, cracked=False):
    """CRT beige. dx/dy: sacudon. tilt: queda torcida despues de la patada."""
    layer = new()
    x0, y0 = 40, 16
    orect(layer, x0, y0, x0 + 22, y0 + 20, 'beige')
    rect(layer, x0 + 1, y0 + 19, x0 + 21, y0 + 19, 'beige2')
    rect(layer, x0 + 2, y0 + 2, x0 + 20, y0 + 16, 'ol')
    screen_content(layer, x0 + 3, y0 + 3, x0 + 19, y0 + 15, mode, t)
    px(layer, x0 + 19, y0 + 18, 'green' if mode != 'off' else 'red')
    rect(layer, x0 + 7, y0 + 21, x0 + 15, y0 + 23, 'ol')
    rect(layer, x0 + 8, y0 + 21, x0 + 14, y0 + 22, 'beige2')
    if cracked:
        line(layer, [(x0 + 5, y0 + 4), (x0 + 9, y0 + 9), (x0 + 7, y0 + 12), (x0 + 12, y0 + 15)], 'wht')
        line(layer, [(x0 + 9, y0 + 9), (x0 + 14, y0 + 7)], 'wht')
    if tilt:
        layer = layer.rotate(-6, resample=Image.NEAREST, center=(x0 + 11, y0 + 23))
    im.alpha_composite(layer, (dx, dy))


def base_scene(mode='code', t=0, cdx=0, cdy=0, tilt=False, cracked=False, chair_on=True, kb=True):
    im = new()
    if chair_on:
        chair(im)
    desk(im)
    computer(im, mode, t, cdx, cdy, tilt, cracked)
    if kb:
        keyboard(im)
    return im


# ---------- efectos ----------

def puff(im, x, y, r, dark=False):
    disc(im, x, y, r + 1, 'ol')
    disc(im, x, y, r, 'smoke2' if dark else 'smoke')
    if r >= 2:
        px(im, x - 1, y - 1, 'wht')


def smoke_column(im, x, y, t, n=4, dark=False, spread=1):
    for i in range(n):
        k = (t + i * 3)
        yy = y - (k % 12) * 2
        xx = x + int(math.sin(k * 0.9) * spread * 2)
        r = 1 + (k % 12) // 4
        if yy > -3:
            puff(im, xx, yy, r, dark and i % 2 == 0)


def ear_smoke(im, t, dx=0, dy=0):
    for side, x in ((-1, 9 + dx), (1, 27 + dx)):
        for i in range(2):
            k = (t + i * 2) % 6
            puff(im, x + side * k, 18 + dy - k * 2, 1 + k // 3)


def rain_cloud(im, t, x=17, y=2, dx=0):
    for cx, cy, r in ((x - 6, y + 3, 3), (x, y + 1, 4), (x + 6, y + 3, 3), (x + 2, y + 4, 3)):
        disc(im, cx + dx, cy, r + 1, 'ol')
    for cx, cy, r in ((x - 6, y + 3, 3), (x, y + 1, 4), (x + 6, y + 3, 3), (x + 2, y + 4, 3)):
        disc(im, cx + dx, cy, r, 'cloud')
    disc(im, x - 1 + dx, y, 2, 'cloud2')


def raindrops(im, t, x0=8, x1=28, y0=9, y1=44):
    for i in range(9):
        x = x0 + (i * 7 + t * 3) % (x1 - x0)
        y = y0 + (i * 11 + t * 5) % (y1 - y0)
        px(im, x, y, 'water')
        px(im, x, y + 1, 'water2')


def splash(im, x, y, t):
    for k, (dx, dy) in enumerate(((-3, -1), (3, -1), (-5, 0), (5, 0))):
        px(im, x + dx * (1 + t % 2), y + dy - t % 2, 'water2')


def puddle(im, size):
    if size <= 0:
        return
    rect(im, 14 - size, 62, 26 + size, 63, 'water')
    rect(im, 16 - size // 2, 62, 20, 62, 'water2')


def drip(im, x, y):
    px(im, x, y, 'water')
    px(im, x, y + 1, 'water2')


def hearts(im, t, origin=(30, 22)):
    ox, oy = origin
    for i in range(3):
        k = t - i * 2
        if k < 0:
            continue
        x = ox + k * 3 + (i * 3)
        y = oy - k * 2 - i * 3 + int(math.sin(k + i) * 2)
        if -5 < y < 64 and x < 64:
            big = (k + i) % 3 != 0
            bmp = HEART if big else HEART_S
            bitmap(im, x - 1, y - 1, [r.replace('.', '.') for r in bmp], {'X': 'ol'})
            bitmap(im, x, y, bmp, {'X': 'heart'})
            px(im, x + 1, y + 1, 'heart2')


def stars_ring(im, cx, cy, t, n=3, r=7):
    for i in range(n):
        a = t * 0.9 + i * 2 * math.pi / n
        x = cx + int(math.cos(a) * r)
        y = cy + int(math.sin(a) * r * 0.45)
        bitmap(im, x - 1, y - 1, STAR_S, {'Y': 'yel'})


def pow_burst(im, x, y):
    bitmap(im, x, y, POW, {'Y': 'yel', 'O': 'org', 'R': 'red'})


def vein(im, x, y):
    bitmap(im, x, y, VEIN, {'R': 'red'})


def symbols(im, x, y, t):
    """Puteadas en globito: #@$%!"""
    s = '#@$%!?'
    rect(im, x - 1, y - 1, x + 17, y + 5, 'ol')
    rect(im, x, y, x + 16, y + 4, 'wht')
    line(im, [(x + 2, y + 5), (x, y + 8)], 'ol')
    text(im, x + 1, y, s[t % 6] + s[(t + 2) % 6] + s[(t + 4) % 6] + s[(t + 1) % 6], 'red')


def banana(im, x, y):
    bitmap(im, x, y, BANANA, {'Y': 'yel'})
    px(im, x + 5, y, 'ol')


def worm(im, h, t, x=46, base=44):
    """Gusano de arena a rayas que asoma detras del escritorio."""
    if h <= 0:
        return
    layer = new()
    for i in range(h):
        y = base - i
        wob = int(math.sin((i + t) * 0.5) * 2)
        c = (226, 170, 90, 255) if (i // 3) % 2 == 0 else (120, 70, 30, 255)
        rect(layer, x - 5 + wob, y, x + 5 + wob, y, c)
    top = base - h
    wob = int(math.sin((h + t) * 0.5) * 2)
    rect(layer, x - 6 + wob, top - 4, x + 6 + wob, top, (226, 170, 90, 255))
    if h > 6:
        rect(layer, x - 4 + wob, top - 3, x + 4 + wob, top + 2, 'mouth')
        for k in range(-4, 5, 2):
            px(layer, x + k + wob, top - 3, 'wht')
            px(layer, x + k + wob, top + 2, 'wht')
        px(layer, x - 6 + wob, top - 6, 'yel'); px(layer, x + 6 + wob, top - 6, 'yel')
    im.alpha_composite(outline(layer))
