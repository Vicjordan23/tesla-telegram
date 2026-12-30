"""Añade un reel de Muse ya montado a reels/cola.json de su web.

Uso: cola.py <reel.json> <video.mp4> <carpeta de los repositorios> <hora HH:MM>
Si la entrada ya existe, cambia el vídeo y los textos (sirve para mejorarlo antes de su hora).
"""
import json, os, shutil, sys, urllib.parse

IA = 'Animación 3D y voces creadas con IA.'
WEBS = {  # repositorio, web, Telegram, botón, para qué sirve, etiqueta
    'chollesla': ('tesla-telegram', 'chollesla.es', 'chollesla', '🌐 Ver Chollesla', 'Accesorios para tu Tesla, con el precio del día:', '#Tesla'),
    'recetas': ('recetas-telegram', 'recetasdeairfryer.com', 'recetasdeairfryer_es', '🌐 Ver recetas', 'Recetas con tiempo y temperatura:', '#airfryer'),
    'voltio': ('chollovoltio', 'chollovoltio.es', 'CholloVoltio', '🌐 Ver Voltio', 'Cargadores y accesorios para tu eléctrico:', '#cocheelectrico'),
    'chollobrico': ('chollobrico', 'chollobrico.es', 'chollobrico_es', '🌐 Ver Chollobrico', 'Herramientas rebajadas y averías explicadas:', '#bricolaje'),
}
RAZON = {'chollesla': 'Las rebajas del día y un PDF gratis, en Telegram:'}  # 30/12/2026: por qué entrar en el canal


def entrada(d, hora):
    repo, web, tg, boton, sirve, etiqueta = WEBS[d['web']]
    ident = f"video-muse-{d['web']}-{d['fecha']}"
    url = lambda s: f"{d['pagina'].split('?')[0]}?utm_source={s}&utm_medium=reel&utm_campaign={ident}"
    texto = '\n\n'.join(d['redes'])
    pie = f"{d['cierre']}.\n\n{IA}\n{' '.join(dict.fromkeys([*d['etiquetas'], etiqueta, '#humor']))}"
    canal = f"{RAZON[d['web']]} t.me/{tg}" if d['web'] in RAZON else f'Telegram: @{tg}'
    corto = f"{texto}\n\n🌐 {sirve} {web} (enlace en la bio)\n📢 {canal}\n\n{pie}"
    mandar = 'https://t.me/share/url?url=' + urllib.parse.quote(f'https://t.me/{tg}', safe='') + '&text=' + urllib.parse.quote(d['redes'][0])
    return repo, {
        'id': ident, 'desde': f"{d['fecha']} {hora}",
        'video': f'https://raw.githubusercontent.com/Vicjordan23/{repo}/main/reels/{ident}.mp4',
        'facebook': f"{texto}\n\n🌐 {sirve} {url('facebook')}\n📢 {RAZON.get(d['web'], 'Telegram:')} https://t.me/{tg}\n\n{pie}",
        'instagram': corto, 'tiktok': corto,
        'telegram': {'texto': f"{texto}\n\n{d['cierre']}.\n\n{IA}", 'botones': [['📲 Mandárselo a alguien', mandar], [boton, url('telegram')]]},
    }


def main(datos, video, base, hora):
    repo, e = entrada(json.load(open(datos, encoding='utf-8')), hora)
    assert os.path.getsize(video) < 49e6, 'el vídeo pasa de 49 MB'
    shutil.copyfile(video, f"{base}/{repo}/reels/{e['id']}.mp4")
    f = f'{base}/{repo}/reels/cola.json'
    cola = [x for x in json.load(open(f, encoding='utf-8')) if x['id'] != e['id']]
    open(f, 'w', encoding='utf-8').write(json.dumps(cola + [e], ensure_ascii=False, indent=2) + '\n')
    print(repo, e['id'], e['desde'])


if __name__ == '__main__':
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    main(*sys.argv[1:])
