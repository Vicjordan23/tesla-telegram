"""Monta un reel tipo anuncio con Nilo: la historia de Muse, el salto dentro de la web de verdad y el final con web y Telegram.

Uso: anuncio.py <reel.json> <historia.mp4> <nilo-en-verde.mp4 | -> <salida.mp4>
El json es el de `ejemplos/datos-reel.json` del buzón, con «corte» (segundo en que entran en la pantalla). Las frases van con los segundos de la historia; aquí se mueven solas las de después del corte.
"""
import json, math, os, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from montar import A, H, BLANCO, MARCAS, NEGRO, capa, capas, escrito, pastilla, segundos

FPS, AQUI = 30, os.path.dirname(os.path.abspath(__file__))
FONDO = {'chollesla': ((226, 28, 44), (255, 120, 60)), 'recetas': ((255, 128, 0), (255, 196, 40)), 'voltio': ((20, 110, 255), (0, 214, 170)), 'chollobrico': ((255, 140, 0), (255, 214, 0))}


def rebote(t):
    return 0 if t <= 0 else 1 if t >= 1 else 1 + 2.2 * (t - 1) ** 3 + 1.2 * (t - 1) ** 2


def rayos(web):
    """Fondo de rayos de colores, más grande que el cuadro para poder girarlo."""
    n = 2300
    y, x = np.mgrid[0:n, 0:n].astype('float32') - n / 2
    ang, r = np.arctan2(y, x), np.hypot(x, y) / (n / 2)
    a, b = (np.array(c, 'float32') for c in FONDO[web])
    m = np.clip((np.sin(ang * 14 + r * 2.2) * 9 + .5), 0, 1)[..., None]
    luz = np.clip(1.35 - r * .5, .9, 1.3)[..., None]
    return Image.fromarray(np.clip((a * m + b * (1 - m)) * luz, 0, 255).astype('uint8'))


def pantalla(png):
    """La captura dentro de un marco de móvil, con margen para la sombra."""
    w, h, m = 820, 1180, 26
    cap = Image.open(png).convert('RGB')
    cap = cap.resize((w, round(cap.height * w / cap.width)), Image.LANCZOS)
    mascara = Image.new('L', (w, h), 0)
    ImageDraw.Draw(mascara).rounded_rectangle((0, 0, w - 1, h - 1), 54, fill=255)

    def dibuja(baja):
        im = Image.new('RGBA', (w + 2 * m, h + 2 * m), (0, 0, 0, 0))
        ImageDraw.Draw(im).rounded_rectangle((0, 0, w + 2 * m - 1, h + 2 * m - 1), 76, fill=NEGRO)
        dentro = Image.new('RGB', (w, h), 'white')
        dentro.paste(cap, (0, -round(baja * max(0, min(cap.height - h, 1900)))))
        im.paste(dentro, (m, m), mascara)
        return im
    return dibuja


def nilo(clip, tmp):
    """Fotogramas de Nilo sin el verde, recortados y a la misma escala."""
    os.makedirs(f'{tmp}/n')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', clip, '-vf', f'fps={FPS},scale=1080:-2', f'{tmp}/n/%04d.png'], check=True)
    fotos = []
    for f in sorted(os.listdir(f'{tmp}/n')):
        x = np.asarray(Image.open(f'{tmp}/n/{f}').convert('RGB')).astype('float32')
        otro = np.maximum(x[..., 0], x[..., 2])
        exceso = x[..., 1] - otro
        alfa = np.clip(1 - (exceso - 25) / 70, 0, 1)
        x[..., 1] = np.minimum(x[..., 1], otro + 12)
        fotos.append(np.dstack([x, alfa * 255]).astype('uint8'))
    ys, xs = np.where(np.max([f[..., 3] for f in fotos[::6]], axis=0) > 128)
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    e = min(780 / (y1 - y0), 900 / (x1 - x0))
    r = []
    for f in fotos:
        im = Image.fromarray(f[y0:y1, x0:x1], 'RGBA')
        im.putalpha(im.getchannel('A').filter(ImageFilter.MinFilter(3)))
        r.append(im.resize((round(im.width * e), round(im.height * e)), Image.LANCZOS))
    return r


def dentro(web, clip, tmp, salida):
    """Los segundos dentro de la web: rayos, la web que baja, el canal de Telegram y Nilo delante."""
    canal = MARCAS[web][1].lstrip('@')
    subprocess.run(['node', f'{AQUI}/captura.js', f'https://{MARCAS[web][0]}/', canal, tmp], check=True, timeout=170)
    dur = 6.0 if clip == '-' else min(segundos(clip), 8.5)
    fondo = rayos(web)
    vistas = [pantalla(f'{tmp}/web.png'), pantalla(f'{tmp}/tg.png')]
    fotos = [] if clip == '-' else nilo(clip, tmp)
    cambio = dur * .6
    r = np.random.default_rng(7)
    confeti = [(r.uniform(0, A), r.uniform(-H, H), r.uniform(500, 1000), r.uniform(0, 6.3), r.uniform(12, 26), [(255, 255, 255), (255, 60, 120), (60, 200, 255), (255, 230, 60), (90, 230, 120)][i % 5]) for i in range(70)]
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{A}x{H}', '-r', str(FPS), '-i', '-', *(['-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo'] if clip == '-' else ['-i', clip]),
                          '-map', '0:v', '-map', '1:a', '-af', 'apad', '-t', f'{dur}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-ar', '48000', '-ac', '2', '-b:a', '256k', salida], stdin=subprocess.PIPE)
    for i in range(round(dur * FPS)):
        t = i / FPS
        g = fondo.rotate(t * 28, Image.BILINEAR)
        x0, y0 = (g.width - A) // 2, (g.height - H) // 2
        im = g.crop((x0, y0, x0 + A, y0 + H)).convert('RGBA')
        for v, ini, fin in ((vistas[0], 0, cambio), (vistas[1], cambio, dur)):
            if not ini <= t < fin + .25:
                continue
            k, sale = rebote((t - ini) / .45), max(0, (t - fin) / .25) if fin < dur else 0
            foto = v(min(1, max(0, (t - ini - .5) / max(.1, fin - ini - .7))) ** .9)
            e = max(.05, .25 + .75 * k) if ini == 0 else 1
            foto = foto.rotate(2.2 * math.sin(t * 2.6) + (0 if ini == 0 else 9 * (1 - k)) - 14 * sale, Image.BICUBIC, expand=True)
            if e != 1:
                foto = foto.resize((max(2, round(foto.width * e)), max(2, round(foto.height * e))))
            dx = (0 if ini == 0 else 1100 * (1 - k)) - 1300 * sale
            im.paste(foto, (round(A / 2 - foto.width / 2 + dx), round(970 - foto.height / 2 + 10 * math.sin(t * 4))), foto)
        d = ImageDraw.Draw(im)
        for x, y, v, a, l, c in confeti:
            yy, q = (y + v * t) % (H + 80) - 40, a + t * 5
            d.polygon([(x + l * math.cos(q + k) * (1 if k % 3 else .5), yy + l * math.sin(q + k)) for k in (0, 1.57, 3.14, 4.71)], fill=c)
        if fotos:
            n = fotos[min(i, len(fotos) - 1)]
            im.paste(n, (round(A / 2 - n.width / 2), round(H - 90 - n.height + 500 * (1 - rebote(t / .4)))), n)
        if t < .2 or t > dur - .12:  # fogonazo al entrar y al salir
            im = Image.blend(im, Image.new('RGBA', im.size, 'white'), (1 - t / .2) if t < .2 else .8 * (t - dur + .12) / .12)
        p.stdin.write(im.convert('RGB').tobytes())
    p.stdin.close()
    assert p.wait() == 0
    return dur


def main(datos, historia, clip, salida):
    d = json.load(open(datos, encoding='utf-8'))
    total, corte = segundos(historia), float(d['corte'])
    assert 4 < corte < total - 3, 'el corte no cuadra con la historia'
    with tempfile.TemporaryDirectory() as tmp:
        ins = dentro(d['web'], clip, tmp, f'{tmp}/dentro.mp4')
        fin = total + ins
        d['frases'] = [{**f, 'desde': f['desde'] + ins, 'hasta': f['hasta'] + ins} if f['desde'] >= corte - .1 else {**f, 'hasta': min(f['hasta'], corte - .25)} for f in d['frases']]
        for f in d['frases']:  # que no pisen la web en grande del final
            if f['hasta'] > fin - 2.8:
                f['y'] = 1330
        rotulos = capas(d, fin, fin)[:-1]  # sin el cierre de los reels antiguos
        web, tg, color, sirve = MARCAS[d['web']]
        im, x = capa()  # los últimos segundos, web y Telegram en grande
        azul = (41, 169, 235, 255)
        if d['web'] == 'chollesla':  # 30/12/2026: su canal es lo que más vende, así que cierra el canal
            escrito(x, 'Rebajas del día y PDF gratis', 1500, 50, BLANCO); pastilla(x, 't.me/chollesla', 1610, 92, azul, BLANCO); pastilla(x, web, 1740, 50, (*color, 255))
        else:
            escrito(x, ' '.join(sirve), 1500, 50, BLANCO); pastilla(x, web, 1610, 92, (*color, 255)); pastilla(x, 'Telegram: ' + tg, 1740, 50, azul, BLANCO)
        rotulos.append((im, fin - 2.6, fin + 1))
        norma = f'scale={A}:{H}:force_original_aspect_ratio=increase,crop={A}:{H},fps={FPS},setsar=1,format=yuv420p'
        voz = 'aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000'
        entradas = ['-i', historia, '-i', f'{tmp}/dentro.mp4']
        filtro = [f'[0:v]{norma},split[h1][h2]', f'[0:a]{voz},apad,atrim=0:{total},asplit[s1][s2]', f'[1:v]{norma}[v2]', f'[1:a]{voz if clip != "-" else "anull"}[a2]',
                  f'[h1]trim=0:{corte},setpts=PTS-STARTPTS[v1]', f'[h2]trim={corte},setpts=PTS-STARTPTS[v3]',
                  f'[s1]atrim=0:{corte},afade=t=out:st={corte - .12}:d=0.12[a1]', f'[s2]atrim={corte},asetpts=PTS-STARTPTS,afade=t=in:d=0.08[a3]',
                  '[v1][a1][v2][a2][v3][a3]concat=n=3:v=1:a=1[v][a]']
        previa = 'v'
        for i, (im, a, b) in enumerate(rotulos):
            f = f'{tmp}/r{i}.png'; im.save(f); entradas += ['-i', f]
            filtro.append(f"[{previa}][{2 + i}:v]overlay=enable='gte(t,{a:.2f})*lt(t,{b:.2f})'[c{i}]"); previa = f'c{i}'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', *entradas, '-filter_complex', ';'.join(filtro), '-map', f'[{previa}]', '-map', '[a]', '-t', f'{fin:.2f}',
                        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-maxrate', '8M', '-bufsize', '16M', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-g', '60',
                        '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', salida], check=True)


if __name__ == '__main__':
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    main(*sys.argv[1:])
