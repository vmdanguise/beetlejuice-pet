"""Genera el bundle codex-pet de Orca + previews.

Uso:  python gen/build.py
Salida:
  beetlejuice.codex-pet/pet.json + spritesheet.png   (lo que se importa en Orca)
  preview/gags.png + preview/gags.json               (para preview.html, aleatorio real)
  preview/idle.gif                                   (vistazo rapido)
"""
import json
import os
import random
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(__file__))
from pixel import W, H  # noqa: E402
import gags as G  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUNDLE = os.path.join(ROOT, 'beetlejuice.codex-pet')
PREVIEW = os.path.join(ROOT, 'preview')
MAX_COLS = 256  # 256 * 64 = 16384 px de ancho (limite seguro de textura)

print('Renderizando gags...')
CACHE = {name: fn() for name, fn in G.GAGS.items()}
for k, v in CACHE.items():
    print(f'  {k:16s} {len(v):3d} frames  {sum(ms for _, ms in v) / 1000:5.1f}s')


def typing(rng, lo=6, hi=14):
    n = rng.randint(lo, hi)
    return G.type_(n, rng.choice((110, 130, 150)), t0=rng.randint(0, 50))


def playlist(pool, seed, budget=MAX_COLS, lead=8, typing_range=(6, 14)):
    """Loop largo: tipeo de duracion aleatoria + gags en orden aleatorio sin
    repetir seguidos. Como el formato reproduce cada fila en loop, la
    'aleatoriedad' se hornea en una secuencia larga distinta por estado."""
    rng = random.Random(seed)
    seq = G.type_(lead, 130)
    last = None
    bag = []
    while True:
        if not bag:
            bag = pool[:]
            rng.shuffle(bag)
            if bag[0] == last and len(bag) > 1:
                bag.append(bag.pop(0))
        name = bag.pop(0)
        chunk = typing(rng, *typing_range) + CACHE[name]
        if len(seq) + len(chunk) > budget:
            break
        seq += chunk
        last = name
    return seq


STATES = {
    # estado de Orca -> secuencia
    'idle': lambda: playlist(['enojarse', 'besos', 'patear', 'fantasma', 'humo', 'agua',
                              'tropezar', 'pantallazo_azul', 'gusano'], seed=7),
    'running': lambda: playlist(['enojarse', 'humo', 'pantallazo_azul', 'patear', 'gusano'],
                                seed=11, typing_range=(8, 16)),
    'waiting': lambda: playlist(['besos', 'fantasma', 'agua', 'tropezar'], seed=23),
    'review': lambda: G.type_(4, 130) + CACHE['besos'] + G.type_(4, 130) + CACHE['tropezar'],
    'failed': lambda: CACHE['pantallazo_azul'] + CACHE['enojarse'] + CACHE['patear'],
    'waving': lambda: CACHE['besos'],
    'jumping': G.stretch_hover,
    'running-right': lambda: G.drag(1),
    'running-left': lambda: G.drag(-1),
}


def build_bundle():
    rows = {name: fn() for name, fn in STATES.items()}
    cols = max(len(r) for r in rows.values())
    assert cols <= MAX_COLS, cols
    sheet = Image.new('RGBA', (cols * W, len(rows) * H), (0, 0, 0, 0))
    animations = {}
    for r, (name, frames) in enumerate(rows.items()):
        for c, (im, _) in enumerate(frames):
            sheet.alpha_composite(im, (c * W, r * H))
        animations[name] = {
            'row': r,
            'frames': len(frames),
            'frameDurationsMs': [int(ms) for _, ms in frames],
        }
        print(f'  fila {r} {name:14s} {len(frames):3d} frames  loop {sum(ms for _, ms in frames) / 1000:6.1f}s')
    os.makedirs(BUNDLE, exist_ok=True)
    sheet.save(os.path.join(BUNDLE, 'spritesheet.png'), optimize=True)
    manifest = {
        'id': 'beetlejuice-compu',
        'displayName': 'Bitelchus',
        'description': 'Fantasma bio-exorcista pixel art que pelea con su compu: tipea, se enoja, '
                       'tira besos, patea la CPU, se vuelve fantasma, larga humo, le llueve encima, '
                       'se resbala con una banana, pantallazo azul y gusano de arena.',
        'spritesheetPath': 'spritesheet.png',
        'frame': {'width': W, 'height': H},
        'fps': 8,
        'defaultAnimation': 'idle',
        'animations': animations,
    }
    # El importador de Orca (Windows) abre un selector de CARPETA y busca <carpeta>/pet.json
    # (no lee zips): hay que elegir la carpeta beetlejuice.codex-pet/.
    with open(os.path.join(BUNDLE, 'pet.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    size = os.path.getsize(os.path.join(BUNDLE, 'spritesheet.png'))
    print(f'Bundle: {BUNDLE}  sheet {sheet.width}x{sheet.height} ({size / 1024:.0f} KB)')
    return rows


def build_preview(rows):
    os.makedirs(PREVIEW, exist_ok=True)
    names = ['tipear'] + [n for n in CACHE if n != 'tipear']
    cols = max(len(CACHE[n]) for n in names)
    sheet = Image.new('RGBA', (cols * W, len(names) * H), (0, 0, 0, 0))
    meta = {'frame': W, 'gags': {}}
    for r, n in enumerate(names):
        for c, (im, _) in enumerate(CACHE[n]):
            sheet.alpha_composite(im, (c * W, r * H))
        meta['gags'][n] = {'row': r, 'durations': [int(ms) for _, ms in CACHE[n]]}
    sheet.save(os.path.join(PREVIEW, 'gags.png'), optimize=True)
    # gags.js: metadata + png embebido, para que preview.html funcione con doble clic (file://)
    import base64
    with open(os.path.join(PREVIEW, 'gags.png'), 'rb') as f:
        b64 = base64.b64encode(f.read()).decode()
    with open(os.path.join(PREVIEW, 'gags.js'), 'w', encoding='utf-8') as f:
        f.write('window.GAGS_META = ' + json.dumps(meta) + ';\n')
        f.write("window.GAGS_PNG = 'data:image/png;base64," + b64 + "';\n")
    # gif del idle (escalado x4, fondo oscuro tipo Orca)
    frames, durs = [], []
    for im, ms in rows['idle']:
        bg = Image.new('RGBA', (W, H), (30, 30, 36, 255))
        bg.alpha_composite(im)
        frames.append(bg.convert('RGB').resize((W * 4, H * 4), Image.NEAREST))
        durs.append(ms)
    frames[0].save(os.path.join(PREVIEW, 'idle.gif'), save_all=True, append_images=frames[1:],
                   duration=durs, loop=0)
    # hoja de contacto: primer frame "clave" de cada gag
    keys = []
    for n in names:
        fr = CACHE[n]
        keys.append(fr[len(fr) // 2][0])
    cs = Image.new('RGBA', (len(keys) * W, H), (30, 30, 36, 255))
    for i, k in enumerate(keys):
        cs.alpha_composite(k, (i * W, 0))
    cs.resize((cs.width * 3, cs.height * 3), Image.NEAREST).save(os.path.join(PREVIEW, 'contact.png'))
    print(f'Preview: {PREVIEW}')


def build_webp(scale=4, budget=900, seed=2026):
    """WebP animado, mismo formato que las mascotas que trae Orca (claude-*.webp,
    gremlin-*.webp, opencode-*.webp en resources/app.asar.unpacked/out/renderer/assets):
    un solo archivo animado, sin JSON. Se carga con 'Upload your own...'.
    Loop largo (~2.5 min) con gags en orden aleatorio para que no se note la repeticion."""
    seq = playlist(list(CACHE.keys() - {'tipear'}), seed=seed, budget=budget)
    frames = [im.resize((W * scale, H * scale), Image.NEAREST) for im, _ in seq]
    durs = [int(ms) for _, ms in seq]
    out = os.path.join(ROOT, 'bitelchus.webp')
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=durs, loop=0,
                   lossless=True, method=4, background=(0, 0, 0, 0))
    gif = os.path.join(ROOT, 'bitelchus.gif')
    gframes = []
    for f in frames:
        g = f.copy()
        a = g.getchannel('A').point(lambda v: 255 if v >= 128 else 0)
        g = g.convert('RGB').quantize(255, method=Image.Quantize.MEDIANCUT)
        g.paste(255, mask=Image.eval(a, lambda v: 255 - v))
        gframes.append(g)
    gframes[0].save(gif, save_all=True, append_images=gframes[1:], duration=durs, loop=0,
                    transparency=255, disposal=2, optimize=False)
    print(f'WebP: {out}  {len(frames)} frames  {sum(durs) / 1000:.0f}s  '
          f'{os.path.getsize(out) / 1024:.0f} KB | GIF {os.path.getsize(gif) / 1024:.0f} KB')


if __name__ == '__main__':
    build_preview(build_bundle())
    build_webp()
