"""Rótulos, filtro de cámara y montaje. Uso: montar.py <reel> <fotogramas> <audio.wav> <salida.mp4> [f1,f2 para fotos sueltas]"""
import time, sys, os, json, math, subprocess, importlib, re, numpy as np
from functools import lru_cache
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
from rotulos import REELS
REEL, FR, AUD, SAL = sys.argv[1:5]; C = REELS[REEL]; FPS, A, H = 30, 1080, 1920
DUR = float(re.search(r'^DUR = ([\d.]+)', open(f'{AQUI}/{REEL}.py').read(), re.M)[1]); NF = round(DUR * FPS)
MV = os.environ.get('MONTSERRAT', AQUI + '/../motor/fuentes/Montserrat-VF.ttf'); MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
COL = dict(rojo=(255, 45, 60), verde=(70, 255, 130), blanco=(255, 255, 255)); AMA = (255, 214, 40)


@lru_cache(None)
def fu(t, peso=900): f = ImageFont.truetype(MV, t); f.set_variation_by_axes([peso]); return f
@lru_cache(None)
def mo(t): return ImageFont.truetype(MONO, t)


@lru_cache(None)
def capas():
    """viñeta y grano, que no cambian"""
    y, x = np.mgrid[-1:1:480j, -1:1:270j]; v = 1 - .40 * np.clip(x * x * .45 + y * y * .55 - .15, 0, 1) ** 1.3
    vin = Image.fromarray((255 * v).astype(np.uint8)).resize((A, H), Image.BICUBIC).convert('RGB')
    gr = [Image.fromarray(np.clip(128 + 4.5 * np.random.default_rng(i).normal(size=(H // 2, A // 2)), 0, 255).astype(np.uint8)).resize((A, H), Image.NEAREST).convert('RGB') for i in range(6)]
    return vin, gr


def sua(t, a, b): k = min(1, max(0, (t - a) / (b - a))); return k * k * (3 - 2 * k)
def pop(t, a, d=.16): k = (t - a) / d; return 0 if k <= 0 else 1 if k >= 1 else 1 + .35 * math.sin(k * math.pi) * (1 - k) - (1 - k) ** 3


def caja(j, k):
    if k == 'trio':
        q = [j[n] for n in ('melchor', 'gaspar', 'baltasar') if n in j]
        b = [min(x[0] for x in q), min(x[1] for x in q), max(x[2] for x in q), max(x[3] for x in q)] if q else None
    elif k[0] == 'c' and k[1:] in j and k not in j: # solo la cabeza
        b = j[k[1:]]; w = b[2] - b[0]; cx = (b[0] + b[2]) / 2; b = [cx - .27 * w, b[1], cx + .27 * w, b[1] + .60 * w * A / H]
    else: b = j.get(k)
    if not b: return None
    x0, y0, x1, y1 = b[0] * A, b[1] * H, b[2] * A, b[3] * H
    if x1 < 60 or x0 > A - 60 or y1 < 380 or y0 > H - 60: return None
    return max(30, x0 - 8), max(390, y0 - 8), min(A - 30, x1 + 8), min(H - 40, y1 + 8)


def marco(d, b, col, et):
    x0, y0, x1, y1 = b; L = min(80, (x1 - x0) * .28, (y1 - y0) * .28)
    for x, y, sx, sy in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)): d.line([(x + sx * L, y), (x, y), (x, y + sy * L)], fill=(*col, 255), width=6, joint='curve')
    f = mo(36); w = d.textlength(et, font=f) + 30; ex = min(max(x0 - 3, 30), A - w - 30); ey = max(y0 - 58, 324)
    d.rounded_rectangle((ex, ey, ex + w, ey + 52), 8, fill=(*col, 255)); d.text((ex + 15, ey + 26), et, font=f, fill=(255, 255, 255, 255) if col == COL['rojo'] else (10, 10, 12, 255), anchor='lm')


def avion(d, x, y, r):
    """icono de mensaje: círculo azul con un avión de papel"""
    d.ellipse((x - r, y - r, x + r, y + r), fill=(41, 169, 235, 255)); p = lambda a, b: (x + a * r, y + b * r)
    d.polygon([p(-.62, -.02), p(.58, -.50), p(.36, .56), p(.02, .30), p(-.16, .48), p(-.18, .14)], fill=(255, 255, 255, 255)); d.line([p(-.16, .16), p(.38, -.30)], fill=(41, 169, 235, 255), width=max(2, r // 12))


def pildora(d, y, k=1.):
    """la web, bien grande"""
    ti = 92
    while d.textlength(C['web'], font=fu(ti)) > 900: ti -= 2
    f = fu(max(8, int(ti * k))); w = d.textlength(C['web'], font=f); q = 62 * k; d.rounded_rectangle((A / 2 - w / 2 - 38 * k, y - q, A / 2 + w / 2 + 38 * k, y + q), 34 * k, fill=(*C['color'], 255), outline=(12, 12, 16, 255), width=6); d.text((A / 2, y), C['web'], font=f, fill=(14, 14, 18, 255), anchor='mm')


def cuadro(f):
    t = f / FPS; vin, gr = capas(); j = json.load(open(f'{FR}/{f:04d}.json')); im = Image.open(f'{FR}/{f:04d}.jpg').convert('RGB').resize((A, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2.2, 60, 2))
    r, g, b = im.split(); im = Image.merge('RGB', (ImageChops.offset(r, 1, 0), g, b)); im = ImageChops.add(ImageChops.multiply(im, vin), gr[f % 6], 1, -128)
    if 'luz' in C: im = im.point([round(255 * (i / 255) ** C['luz']) for i in range(256)] * 3) # aclara las escenas oscuras
    for c in C['cortes']:
        if 0 <= t - c < .08: # fallo breve de señal en cada corte
            rn = np.random.default_rng(f); a = np.asarray(im).copy()
            for _ in range(8): y = int(rn.integers(0, H - 90)); h = int(rn.integers(12, 90)); a[y:y + h] = np.roll(a[y:y + h], int(rn.integers(-80, 80)), 1)
            im = Image.fromarray(a)
    o = Image.new('RGBA', (A, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o); BL = (255, 255, 255, 255)
    d.rounded_rectangle((36, 196, A - 36, 306), 22, fill=(8, 10, 14, 170))
    if int(t * 2) % 2 == 0: d.ellipse((62, 216, 92, 246), fill=(*COL['rojo'], 255))
    d.text((108, 231), C['cam'], font=fu(36, 800), fill=BL, anchor='lm'); d.text((62, 277), C['web'], font=fu(32, 800), fill=(*C['color'], 255), anchor='lm')
    d.text((A - 62, 231), (time.strftime('%H:%M:%S', time.gmtime(C['reloj'] + t)) if 'reloj' in C else f"{C['hora']}:{10 + int(t):02d}"), font=mo(36), fill=BL, anchor='rm'); d.text((A - 62, 277), next((x for a_, x in reversed(C.get('fechas', ())) if t >= a_), C.get('fecha', '06/01/2027')), font=mo(26), fill=(215, 220, 230, 255), anchor='rm')
    for a_, b_, k, co, et in C['marcas']:
        if a_ <= t < b_ and (t > a_ + .3 or int(t * 15) % 2 == 0): q = caja(j, k); q and marco(d, q, COL[co], et)
    for a_, b_, p in C.get('bateria', ()):
        if a_ <= t < b_ and (int(t * 3) % 3 or t > a_ + 1.2): # batería del camello
            x, y = 390, 1375; co = COL['rojo']; d.rounded_rectangle((x - 22, y - 22, x + 330, y + 122), 26, fill=(8, 10, 14, 215)); d.rounded_rectangle((x, y, x + 150, y + 100), 16, outline=BL, width=7); d.rounded_rectangle((x + 153, y + 30, x + 166, y + 70), 5, fill=BL); d.rounded_rectangle((x + 14, y + 14, x + 26, y + 86), 6, fill=(*co, 255)); d.text((x + 186, y + 50), f'{p} %', font=fu(66), fill=(*co, 255), anchor='lm')
    if t < C['hasta']:
        y = C.get('yg', 400)
        for i, tx in enumerate(C['gancho']):
            ti = 88
            while d.textlength(tx, font=fu(ti)) > 900: ti -= 2
            f_ = fu(ti); w = d.textlength(tx, font=f_); d.rounded_rectangle((A / 2 - w / 2 - 26, y - ti * .66, A / 2 + w / 2 + 26, y + ti * .66), 16, fill=(10, 10, 14, 235)); d.text((A / 2, y), tx, font=f_, fill=(*(AMA if i else COL['blanco']), 255), anchor='mm'); y += ti * 1.42
    if C.get('cartel') and C['cartel'][0] <= t < C['cartel'][1]:
        d.rectangle((0, 0, A, H), fill=(6, 10, 24, int(150 * (1 - sua(t, C['cartel'][1] - .3, C['cartel'][1])))))
        for i, tx in enumerate(C['cartel'][2:]): d.text((A / 2, 640 + i * 130), tx, font=fu(116), fill=(*(AMA if i else COL['blanco']), 255), anchor='mm', stroke_width=12, stroke_fill=(0, 0, 0, 255))
    fin = t >= C['final']; act = [x for x in C['subs'] if x[0] <= t < x[1]]
    if act:
        a0, _, tx, *alto = act[-1]; k = pop(t, a0)
        if tx == '@': pildora(d, 1325, max(.2, k))
        else:
            f_ = fu(int(86 * max(.3, k))); lin = []
            for p in tx.split():
                if lin and d.textlength(lin[-1] + ' ' + p, font=f_) < 840: lin[-1] += ' ' + p
                else: lin.append(p)
            y = (alto[0] if alto else 1130 if fin else 1385) - (len(lin) - 1) * 50
            for l in lin: d.text((A / 2, y), l, font=f_, fill=(*AMA, 255), anchor='mm', stroke_width=11, stroke_fill=(0, 0, 0, 255)); y += 100
    if fin:
        fc = fu(int(66 * min(1, 980 / max(d.textlength(l, font=fu(66)) for l in C['cta']))))
        for i, l in enumerate(C['cta']): d.text((A / 2, C.get('yc', 402) + i * 80), l, font=fc, fill=BL if i == 0 else (*AMA, 255), anchor='mm', stroke_width=9, stroke_fill=(0, 0, 0, 255))
        k = pop(t, C['final']); y = C.get('y', 1290); pildora(d, y, max(.2, k)); f_ = fu(46, 800); w = d.textlength(C['tg'], font=f_) + 92; x = A / 2 - w / 2; y += 130
        d.rounded_rectangle((x - 24, y - 46, x + w + 28, y + 46), 46, fill=(255, 255, 255, 245)); avion(d, x + 26, y, 34); d.text((x + 82, y), C['tg'], font=f_, fill=(20, 24, 32, 255), anchor='lm')
    im.paste(o, (0, 0), o); return im.tobytes()


if __name__ == '__main__':
    if len(sys.argv) > 5:
        for f in map(int, sys.argv[5].split(',')): Image.frombytes('RGB', (A, H), cuadro(f)).save(f'{SAL}_{f:04d}.jpg', quality=88)
        sys.exit()
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{A}x{H}', '-r', '30', '-i', '-', '-i', AUD, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-maxrate', '12M', '-bufsize', '20M', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-t', str(DUR), '-movflags', '+faststart', SAL], stdin=subprocess.PIPE)
    with ProcessPoolExecutor(4) as ex:
        for b in ex.map(cuadro, range(NF), chunksize=4): p.stdin.write(b)
    p.stdin.close(); sys.exit(p.wait())
