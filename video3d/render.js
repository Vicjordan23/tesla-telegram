// Uso: node render.js <carpeta_build> [--fotos 0.5,3,9] [--salida video.mp4]
// Sirve la escena en local, la dibuja fotograma a fotograma en Chrome y la une con ffmpeg.
const http = require('http');
const fs = require('fs');
const path = require('path');
const { spawn, execFileSync } = require('child_process');

const build = path.resolve(process.argv[2]);
const arg = (n) => { const i = process.argv.indexOf(n); return i > 0 ? process.argv[i + 1] : null; };
// en las tandas 2D cada episodio es una subcarpeta y las librerías están en la carpeta de arriba
const MODULOS = [build, path.dirname(build)].map((c) => path.join(c, 'node_modules')).find((c) => fs.existsSync(c));
const puppeteer = require(path.join(MODULOS, 'puppeteer-core'));
const CHROME = [process.env.CHROME_PATH,
  'C:/Program Files/Google/Chrome/Application/chrome.exe',
  'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe',
  path.join(process.env.LOCALAPPDATA || '', 'Google/Chrome/Application/chrome.exe'),
].find((c) => c && fs.existsSync(c));

// ffmpeg viene con imageio-ffmpeg; según el PC, Python se llama `python` o `py`.
function rutaFfmpeg() {
  for (const py of ['python', 'py']) {
    try {
      return execFileSync(py, ['-c', 'import imageio_ffmpeg as f;print(f.get_ffmpeg_exe())'], { stdio: ['ignore', 'pipe', 'ignore'] }).toString().trim();
    } catch (e) { /* probar el siguiente */ }
  }
  throw new Error('No encuentro Python con imageio-ffmpeg: ejecutar py preparar.py');
}

const HTML = `<!doctype html><meta charset="utf-8"><link rel="icon" href="data:,">
<script type="importmap">{"imports":{"three":"/three/build/three.module.js","three/addons/":"/three/examples/jsm/"}}</script>
<canvas id="salida" width="1080" height="1920" style="width:360px"></canvas><script type="module" src="/${path.basename(arg('--escena') || 'escena.js')}"></script>`;

const servidor = http.createServer((req, res) => {
  const url = decodeURIComponent(req.url.split('?')[0]);
  if (url === '/') { res.writeHead(200, { 'content-type': 'text/html' }); return res.end(HTML); }
  let f;
  if (url.startsWith('/three/')) f = path.join(MODULOS, url);
  else if (url === '/timeline.json') f = path.join(build, 'web', 'timeline.json');
  else if (url.startsWith('/fondos/')) f = path.join(build, 'fondos', path.basename(url));
  else f = path.join(__dirname, path.basename(url));
  fs.readFile(f, (e, d) => {
    if (e) { res.writeHead(404); return res.end(); }
    const tipo = { '.json': 'application/json', '.svg': 'image/svg+xml', '.jpg': 'image/jpeg' }[path.extname(f)] || 'text/javascript';
    res.writeHead(200, { 'content-type': tipo });
    res.end(d);
  });
});

(async () => {
  await new Promise((r) => servidor.listen(0, '127.0.0.1', r));
  const nav = await puppeteer.launch({
    executablePath: CHROME, headless: true, protocolTimeout: 600000,
    args: ['--ignore-gpu-blocklist', '--enable-gpu', '--use-angle=d3d11', '--hide-scrollbars', '--mute-audio'],
  });
  const pag = await nav.newPage();
  pag.on('console', (m) => { if (m.type() !== 'debug') console.log('[web]', m.text().slice(0, 300)); });
  pag.on('pageerror', (e) => console.log('[error]', e.message));
  await pag.goto(`http://127.0.0.1:${servidor.address().port}/`);
  await pag.waitForFunction('window.LISTO === true', { timeout: 60000 });
  const info = await pag.evaluate(() => {
    const g = document.createElement('canvas').getContext('webgl2');
    const d = g.getExtension('WEBGL_debug_renderer_info');
    return { gpu: g.getParameter(d.UNMASKED_RENDERER_WEBGL), dur: window.DURACION, fps: window.FPS, planos: window.PLANOS };
  });
  console.log('GPU:', info.gpu, '| duración', info.dur, '| planos', info.planos.length);

  const fotos = arg('--fotos');
  if (fotos) {
    const dir = path.join(build, 'fotos');
    fs.mkdirSync(dir, { recursive: true });
    const tiempos = fotos === 'planos'
      ? info.planos.map((a, i) => a + ((info.planos[i + 1] || info.dur) - a) * Number(arg('--en') || 0.65))
      : fotos.split(',').map(Number);
    let n = 0;
    for (const t of tiempos) {
      const b = await pag.evaluate((f) => window.foto(f, 0.85), Math.round(t * info.fps));
      fs.writeFileSync(path.join(dir, `f${String(n++).padStart(3, '0')}.jpg`), Buffer.from(b, 'base64'));
    }
    console.log('fotos:', n, tiempos.map((x) => x.toFixed(2)).join(' '));
  } else {
    const ff = rutaFfmpeg();
    const salida = path.resolve(arg('--salida') || path.join(build, 'video.mp4'));
    const p = spawn(ff, ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', String(info.fps), '-i', '-',
      '-i', path.join(build, 'audio.wav'), '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p',
      '-c:a', 'aac', '-b:a', '192k', '-ar', '44100', '-ac', '2', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11',
      '-shortest', '-movflags', '+faststart', salida], { stdio: ['pipe', 'inherit', 'inherit'] });
    const total = Math.round(info.dur * info.fps);
    const ini = Date.now();
    for (let i = 0; i < total; i++) {
      const b = await pag.evaluate((f) => window.foto(f), i);
      if (!p.stdin.write(Buffer.from(b, 'base64'))) await new Promise((r) => p.stdin.once('drain', r));
      if (i % 150 === 0) console.log(`${i}/${total} · ${((Date.now() - ini) / 1000).toFixed(0)} s`);
    }
    p.stdin.end();
    await new Promise((r, x) => p.on('close', (c) => (c ? x(new Error('ffmpeg ' + c)) : r())));
    console.log('listo:', salida, ((Date.now() - ini) / 1000).toFixed(0), 's');
  }
  await nav.close();
  servidor.close();
})().catch((e) => { console.error(e); process.exit(1); });
