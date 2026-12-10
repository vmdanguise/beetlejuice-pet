"""Primitivas pixel art: paleta, helpers de dibujo y bitmaps chicos."""
from PIL import Image, ImageDraw

W = H = 64  # tamano de frame (Orca lo escala con image-rendering: pixelated)

C = {
    'ol': (24, 20, 28, 255),
    'skin': (214, 224, 198, 255), 'skin2': (176, 190, 162, 255),
    'rskin': (238, 150, 128, 255), 'rskin2': (204, 110, 96, 255),
    'bag': (128, 88, 140, 255),
    'eye': (244, 244, 232, 255), 'pupil': (20, 20, 24, 255),
    'hair': (118, 172, 58, 255), 'hair2': (72, 112, 38, 255), 'hair3': (176, 214, 96, 255),
    'teeth': (226, 206, 120, 255), 'mouth': (90, 30, 44, 255), 'lips': (210, 40, 80, 255),
    'wht': (236, 236, 232, 255), 'blk': (32, 30, 36, 255), 'gry': (120, 120, 128, 255),
    'wood': (146, 94, 52, 255), 'wood2': (104, 64, 34, 255),
    'beige': (206, 196, 164, 255), 'beige2': (156, 146, 118, 255),
    'scr': (16, 36, 28, 255), 'code': (90, 226, 130, 255), 'code2': (50, 150, 90, 255),
    'bsod': (30, 84, 204, 255), 'red': (220, 40, 40, 255),
    'smoke': (160, 160, 166, 255), 'smoke2': (112, 112, 120, 255),
    'water': (84, 156, 232, 255), 'water2': (172, 216, 250, 255),
    'cloud': (104, 110, 128, 255), 'cloud2': (150, 156, 172, 255),
    'heart': (236, 64, 96, 255), 'heart2': (255, 160, 180, 255),
    'yel': (250, 214, 60, 255), 'org': (240, 130, 40, 255),
    'chair': (110, 70, 134, 255), 'chair2': (70, 42, 88, 255),
    'key': (176, 176, 182, 255), 'key2': (110, 110, 118, 255),
    'green': (60, 200, 90, 255),
}


def col(c):
    return C[c] if isinstance(c, str) else c


def new():
    return Image.new('RGBA', (W, H), (0, 0, 0, 0))


def px(im, x, y, c):
    x, y = int(x), int(y)
    if 0 <= x < im.width and 0 <= y < im.height:
        im.putpixel((x, y), col(c))


def rect(im, x0, y0, x1, y1, c):
    """Rectangulo relleno, coordenadas inclusivas."""
    for y in range(int(min(y0, y1)), int(max(y0, y1)) + 1):
        for x in range(int(min(x0, x1)), int(max(x0, x1)) + 1):
            px(im, x, y, c)


def orect(im, x0, y0, x1, y1, fill, ol='ol'):
    rect(im, x0, y0, x1, y1, ol)
    if x1 - x0 >= 2 and y1 - y0 >= 2:
        rect(im, x0 + 1, y0 + 1, x1 - 1, y1 - 1, fill)


def line(im, pts, c, w=1):
    ImageDraw.Draw(im).line([(int(x), int(y)) for x, y in pts], fill=col(c), width=w)


def disc(im, cx, cy, r, c):
    if r <= 0:
        px(im, cx, cy, c)
        return
    ImageDraw.Draw(im).ellipse([cx - r, cy - r, cx + r, cy + r], fill=col(c))


def bitmap(im, x, y, rows, cmap):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in cmap:
                px(im, x + i, y + j, cmap[ch])


def outline(layer, c='ol'):
    """Agrega contorno de 1px alrededor de todo lo opaco de la capa."""
    src = layer.copy()
    a = src.load()
    out = layer.load()
    w, h = src.size
    oc = col(c)
    for y in range(h):
        for x in range(w):
            if a[x, y][3] != 0:
                continue
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < w and 0 <= ny < h and a[nx, ny][3] != 0:
                    out[x, y] = oc
                    break
    return layer


HEART = [".X.X.", "XXXXX", "XXXXX", ".XXX.", "..X.."]
HEART_S = ["X.X", "XXX", ".X."]
STAR = ["..Y..", ".YYY.", "YYYYY", ".YYY.", "..Y.."]
STAR_S = [".Y.", "YYY", ".Y."]
VEIN = [".R.R.", "RR.RR", ".....", "RR.RR", ".R.R."]
POW = [
    "....Y....",
    ".Y..Y..Y.",
    "..YOOOY..",
    ".YOOROOY.",
    "YYORRROYY",
    ".YOOROOY.",
    "..YOOOY..",
    ".Y..Y..Y.",
    "....Y....",
]
BANANA = [".....Y", "Y...YY", "YYYYY.", ".YYY.."]
GLYPH = {
    '#': ["X.X", "XXX", "X.X", "XXX", "X.X"],
    '@': ["XXX", "X.X", "XXX", "X..", "XXX"],
    '!': [".X.", ".X.", ".X.", "...", ".X."],
    '$': [".XX", "XX.", ".X.", ".XX", "XX."],
    '?': ["XX.", "..X", ".X.", "...", ".X."],
    '%': ["X.X", "..X", ".X.", "X..", "X.X"],
    ':': [".", "X", ".", "X", "."],
    '(': [".X", "X.", "X.", "X.", ".X"],
    'B': ["XX.", "X.X", "XX.", "X.X", "XX."],
    'O': ["XXX", "X.X", "X.X", "X.X", "XXX"],
}


def text(im, x, y, s, c):
    for ch in s:
        g = GLYPH.get(ch)
        if g:
            bitmap(im, x, y, g, {'X': c})
            x += len(g[0]) + 1
        else:
            x += 2
