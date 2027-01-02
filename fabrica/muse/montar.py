"""Pone nuestra marca a un reel de Muse: gancho, subtítulos, web, Telegram y cierre. No redibuja nada.

Uso: montar.py <reel.json> <historia.mp4> <cierre.mp4 | -> <salida.mp4>
El json es el de `ejemplos/datos-reel.json` del buzón, más «gancho_y» si el gancho taparía la cara (440 arriba, 1110 en el pecho). Con «-» en vez de cierre, alarga el último plano («final», 4,5 s si no se dice). «crf» y «maximo» cambian el peso del vídeo.
"""
import json, os, subprocess, sys, tempfile
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont

A, H, BLANCO, NEGRO, AMARILLO = 1080, 1920, (255, 255, 255, 255), (14, 14, 18, 255), (255, 214, 40, 255)
LETRA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../motor/fuentes/Montserrat-VF.ttf')
MARCAS = {  # web, Telegram, color, para qué sirve (dos líneas)
    'chollesla': ('chollesla.es', '@chollesla', (255, 90, 90), ('Accesorios para tu Tesla', 'con el precio del día')),
    'recetas': ('recetasdeairfryer.com', '@recetasdeairfryer_es', (255, 170, 40), ('Recetas para tu freidora de aire', 'con tiempo y temperatura')),
    'voltio': ('chollovoltio.es', '@CholloVoltio', (70, 235, 130), ('Cargadores y accesorios', 'para tu coche eléctrico')),
    'chollobrico': ('chollobrico.es', '@chollobrico_es', (255, 190, 30), ('Herramientas rebajadas', 'y averías explicadas')),
}


@lru_cache(None)
def fuente(t, peso=900):
    f = ImageFont.truetype(LETRA, t)
    f.set_variation_by_axes([peso])
    return f


def cabe(d, texto, t, ancho=940):
    while d.textlength(texto, font=fuente(t)) > ancho:
        t -= 2
    return fuente(t)


def capa():
    im = Image.new('RGBA', (A, H), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)


def pastilla(d, texto, y, t, color, tinta=NEGRO, alto=.72, hueco=36):
    f = cabe(d, texto, t)
    w, h = d.textlength(texto, font=f) / 2 + hueco, f.size * alto
    d.rounded_rectangle((A / 2 - w, y - h, A / 2 + w, y + h), h * .55, fill=color, outline=NEGRO, width=5)
    d.text((A / 2, y), texto, font=f, fill=tinta, anchor='mm')


def escrito(d, texto, y, t, color):
    d.text((A / 2, y), texto, font=cabe(d, texto, t), fill=color, anchor='mm', stroke_width=9, stroke_fill=NEGRO)


def lineas(d, texto, t=80, ancho=860):
    r = []
    for p in texto.split():
        if r and d.textlength(f'{r[-1]} {p}', font=fuente(t)) < ancho:
            r[-1] += ' ' + p
        else:
            r.append(p)
    return r


def capas(d, dur, fin):
    """[(imagen, desde, hasta)]"""
    web, tg, color, sirve = MARCAS[d['web']]
    r = []
    im, x = capa()  # vic, 28/12: la web y el Telegram se ven todo el rato
    pastilla(x, web, 236, 58, (*color, 255), hueco=28)
    pastilla(x, 'Telegram: ' + tg, 322, 38, (41, 169, 235, 255), BLANCO, hueco=24)
    r.append((im, 0, dur))
    im, x = capa()
    for i, l in enumerate(d['gancho']):
        pastilla(x, l, d.get('gancho_y', 440) + i * 118, 76, (10, 10, 14, 235), AMARILLO if i else BLANCO)
    r.append((im, 0, min([3, *(f['desde'] for f in d['frases'] if f['desde'] > 1)])))  # el gancho se quita al llegar la primera frase
    for f in d['frases']:
        im, x = capa(); ls = lineas(x, f['texto'])
        for i, l in enumerate(ls):
            escrito(x, l, f.get('y', 1420) + (i - (len(ls) - 1) / 2) * 96, 80, (110, 240, 235, 255) if str(f.get('quien', '')).lower() == 'nilo' else AMARILLO)
        r.append((im, f['desde'], min(f['hasta'] + .25, dur)))
    for t in d.get('rotulos', []):  # datos en pantalla (grados, medidas): {texto, y, t, desde, hasta}
        im, x = capa(); pastilla(x, t['texto'], t.get('y', 560), t.get('t', 90), (10, 10, 14, 235), BLANCO)
        r.append((im, t['desde'], min(t['hasta'], fin)))
    im, x = capa()
    escrito(x, sirve[0], 1130, 62, BLANCO); escrito(x, sirve[1], 1206, 62, BLANCO)
    pastilla(x, web, 1340, 96, (*color, 255))
    pastilla(x, 'Telegram: ' + tg, 1480, 50, (41, 169, 235, 255), BLANCO)
    r.append((im, dur, fin))
    return r


def segundos(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))


def main(datos, historia, cierre, salida):
    d = json.load(open(datos, encoding='utf-8'))
    dur = segundos(historia)
    extra = d.get('final', 4.5) if cierre == '-' else segundos(cierre)
    norma = f'scale={A}:{H}:force_original_aspect_ratio=increase,crop={A}:{H},fps=30,setsar=1,format=yuv420p'
    voz = 'aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000'
    with tempfile.TemporaryDirectory() as tmp:
        entradas, filtro = ['-i', historia], []
        if cierre == '-':
            filtro += [f'[0:v]{norma},tpad=stop_mode=clone:stop_duration={extra}[v]', f'[0:a]{voz},apad=pad_dur={extra}[a]']
        else:
            entradas += ['-i', cierre]
            filtro += [f'[{i}:v]{norma}[v{i}];[{i}:a]{voz}[a{i}]' for i in (0, 1)] + ['[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]']
        n0 = len(entradas) // 2
        previa = 'v'
        for i, (im, a, b) in enumerate(capas(d, dur, dur + extra)):
            f = f'{tmp}/{i}.png'; im.save(f); entradas += ['-i', f]
            filtro.append(f"[{previa}][{n0 + i}:v]overlay=enable='gte(t,{a:.2f})*lt(t,{b:.2f})'[c{i}]"); previa = f'c{i}'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', *entradas, '-filter_complex', ';'.join(filtro), '-map', f'[{previa}]', '-map', '[a]', '-t', f'{dur + extra:.2f}',
                        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', str(d.get('crf', 19)), '-maxrate', d.get('maximo', '8M'), '-bufsize', '16M', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-g', '60',
                        '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', salida], check=True)


if __name__ == '__main__':
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    main(*sys.argv[1:])
