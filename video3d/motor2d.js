// Motor común de los episodios 2D sobre fondo 3D. Cada epN.js define sus planos y llama a arranca().
import * as THREE from 'three';
import { dibuja2d } from './personaje2d.js';
import { marca } from './marca.js';
import * as D from './decorado.js';
import { carretera } from './decorado2.js';
import { nevada } from './decorado4.js';

export const W = 1080, H = 1920;
export const datos = await (await fetch('timeline.json')).json();
export const L = Object.fromEntries(datos.lineas.map((l) => [l.id, l]));

const gl = document.createElement('canvas');
const render = new THREE.WebGLRenderer({ canvas: gl, antialias: true, preserveDrawingBuffer: true });
render.setPixelRatio(1);
render.setSize(W, H, false);
render.shadowMap.enabled = true;
render.shadowMap.type = THREE.PCFShadowMap;
const escena = new THREE.Scene();
escena.background = new THREE.Color(0x8fd0ff);
const camara = new THREE.PerspectiveCamera(48, W / H, 0.1, 300);
const hemi = new THREE.HemisphereLight(0xe4f2ff, 0x5b6b4a, 1.35);
const sol = new THREE.DirectionalLight(0xfff0d8, 1.7);
sol.castShadow = true;
sol.shadow.mapSize.set(2048, 2048);
Object.assign(sol.shadow.camera, { left: -16, right: 16, top: 16, bottom: -16, far: 80 });
sol.shadow.bias = -0.0006;
sol.shadow.normalBias = 0.03;
sol.position.set(6, 12, 8);
escena.add(hemi, sol);

const fabricas = {
  calle() {
    const c = D.calle();
    const rojo = D.coche(0xd6303f), azul = D.coche(0x2f62c9);
    rojo.g.position.set(-2.4, 0, -3.2); rojo.g.rotation.y = 0.55;
    azul.g.position.set(4.6, 0, -4.4); azul.g.rotation.y = -0.5;
    const g = new THREE.Group();
    g.add(c.g, rojo.g, azul.g);
    return { g, pon: (t) => { c.nubes.position.x = t * 0.25; } };
  },
  carretera() { const c = carretera(); c.desvio.visible = false; return { g: c.g, pon: (t) => c.mueve(t * 9) }; },
  nieve() { const n = nevada(); return { g: n, pon: (t) => n.pon(t) }; },
};
const creados = {};

export const salida = document.getElementById('salida');
export const cx = salida.getContext('2d');

export const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
export const ease = (v) => { v = clamp(v); return v * v * (3 - 2 * v); };
export const salta = (v) => { v = clamp(v); const c = 1.9; return v <= 0 ? 0 : 1 + (c + 1) * (v - 1) ** 3 + c * (v - 1) ** 2; };
export const mix = (a, b, k) => a + (b - a) * k;
const limpia = (w) => w.toLowerCase().replace(/[¿?¡!.,:;…]/g, '');
export const palabra = (id, trozo) => (L[id].palabras.find((p) => limpia(p.w) === trozo) || L[id].palabras[0]).t;

// Pinta el decorado 3D de fondo, desenfocado. noche 0..1 lo oscurece.
export function fondo(nombre, t, k = 0, noche = 0) {
  if (!creados[nombre]) { creados[nombre] = fabricas[nombre](); escena.add(creados[nombre].g); }
  for (const [n, o] of Object.entries(creados)) o.g.visible = n === nombre;
  creados[nombre].pon(t);
  const oscuro = nombre === 'nieve';
  escena.background.setHex(oscuro ? 0x1a2750 : 0x8fd0ff);
  hemi.intensity = oscuro ? 1.25 : 1.35;
  sol.intensity = oscuro ? 1.1 : 1.7;
  camara.position.set(mix(0.8, 0.2, ease(k)), mix(3.0, 2.85, ease(k)), mix(9.4, 8.4, ease(k)));
  camara.lookAt(0, 2.0, 0);
  camara.updateProjectionMatrix();
  render.render(escena, camara);
  cx.save();
  cx.filter = 'blur(3.5px) saturate(1.08)';
  cx.drawImage(gl, -8, -8, W + 16, H + 16);
  cx.restore();
  if (noche > 0) { cx.fillStyle = `rgba(8,14,48,${noche})`; cx.fillRect(-60, -60, W + 120, H + 120); }
}

function habla(quien, t) {
  const p = datos.lineas.filter((l) => l.voz === quien).flatMap((l) => l.palabras).find((x) => t >= x.t && t <= x.t + x.d);
  return p ? 0.35 + 0.65 * Math.abs(Math.sin((t - p.t) * 19)) : 0;
}
// Muñeco en pantalla: pies en (x,y), s píxeles por unidad. salto en unidades.
export function pj(quien, t, x, y, s, o = {}) {
  const h = habla(quien, t);
  dibuja2d(cx, quien, { x, y: y - (o.salto || 0) * s, s, t, habla: h, estira: 1 + h * 0.025, ...o });
}

export const FUENTE = '"Arial Black", "Segoe UI Black", Arial';
export function texto(txt, x, y, tam, color = '#fff', escala = 1, ancho = 960) {
  if (escala <= 0) return;
  cx.save();
  cx.translate(x, y);
  cx.scale(escala, escala);
  cx.font = `900 ${tam}px ${FUENTE}`;
  cx.textAlign = 'center';
  cx.textBaseline = 'middle';
  cx.lineJoin = 'round';
  cx.lineWidth = tam * 0.24;
  cx.strokeStyle = '#08080c';
  cx.strokeText(txt, 0, 0, ancho);
  cx.fillStyle = color;
  cx.fillText(txt, 0, 0, ancho);
  cx.restore();
}
export const rotulo = (t, desde, txt, y, tam, color) => { if (t > desde) texto(txt, W / 2, y, tam, color, salta((t - desde) / 0.3), 920); };

export function rayas(t, x, y, fuerza = 1) {
  cx.save();
  cx.translate(x, y);
  cx.fillStyle = `rgba(255,255,255,${0.7 * fuerza})`;
  for (let i = 0; i < 38; i++) {
    const a = (i / 38) * Math.PI * 2 + Math.sin(i * 12.9) * 0.07;
    const r = 640 + ((i * 137 + Math.floor(t * 12) * 53) % 260);
    cx.beginPath();
    cx.moveTo(Math.cos(a) * r, Math.sin(a) * r);
    cx.lineTo(Math.cos(a - 0.022) * 1900, Math.sin(a - 0.022) * 1900);
    cx.lineTo(Math.cos(a + 0.022) * 1900, Math.sin(a + 0.022) * 1900);
    cx.fill();
  }
  cx.restore();
}
// panel redondo claro para enseñar el producto de cerca
export function foco(x, y, r) {
  cx.save();
  cx.beginPath(); cx.arc(x, y, r, 0, Math.PI * 2);
  const g = cx.createRadialGradient(x, y, r * 0.2, x, y, r);
  g.addColorStop(0, '#ffffff'); g.addColorStop(1, '#bfe6ff');
  cx.fillStyle = g; cx.fill();
  cx.lineWidth = 16; cx.strokeStyle = '#08080c'; cx.stroke();
  cx.restore();
}

const trozos = [];
for (const l of datos.lineas) {
  let g = [];
  l.palabras.forEach((p, i) => {
    g.push(p);
    const sig = l.palabras[i + 1];
    const largo = g.map((x) => x.w).join(' ').length;
    if (!sig || /[.,:;?!…]$/.test(p.w) || g.length === 3 || largo + sig.w.length + 1 > 16) {
      trozos.push({ t: g[0].t, fin: l.t1 + 0.12, voz: l.voz, txt: g.map((x) => x.w).join(' ').replace(/(?<![.])[.,:;]$/, '') });
      g = [];
    }
  });
}
trozos.forEach((c, i) => { if (trozos[i + 1]) c.fin = Math.min(c.fin, trozos[i + 1].t); });
const COLOR = { narra: '#fff', paco: '#8ff5e8', ramon: '#ffc08a' };
function subtitulo(t) {
  const c = trozos.find((x) => t >= x.t - 0.03 && t < x.fin);
  if (c) texto(c.txt, W / 2, 1500, 90, COLOR[c.voz], 0.82 + 0.18 * salta((t - c.t + 0.03) / 0.14), 930);
}

// Tarjeta final: producto, precio, modelos, enlace y aviso de afiliado.
function tarjeta(t, f) {
  const s = (d) => salta((t - datos.final - d) / 0.32);
  cx.fillStyle = `rgba(5,8,22,${0.86 * clamp((t - datos.final) / 0.4)})`;
  cx.fillRect(0, 262, W, H - 262);
  f.nombre.forEach((n, i) => texto(n, W / 2, 330 + i * 78, 62, '#ffe14d', s(i * 0.05)));
  const e = s(0.1);
  if (e > 0) { cx.save(); cx.translate(W / 2, 680); cx.scale(e, e); cx.translate(-W / 2, -680); foco(W / 2, 680, 225); f.dibujo(); cx.restore(); }
  texto(f.precio, W / 2, 1000, 150, '#7dff9b', s(0.18) * (1 + 0.025 * Math.sin((t - datos.final) * 6)));
  texto('en Amazon · precio del ' + f.fecha, W / 2, 1105, 44, '#cfe0ff', s(0.22));
  f.modelos.forEach((m, i) => texto(m, W / 2, 1190 + i * 58, 42, '#fff', s(0.26)));
  texto('Enlace en la descripción', W / 2, 1345, 54, '#9ff3ff', s(0.32));
  texto('chollesla.es', W / 2, 1450, 108, '#ff5a5f', s(0.38) * (1 + 0.03 * Math.sin((t - datos.final) * 5)));
  texto('En calidad de Afiliado de Amazon, obtengo ingresos', W / 2, 1565, 30, '#e3e8f5', 1);
  texto('por las compras adscritas que cumplen los requisitos.', W / 2, 1608, 30, '#e3e8f5', 1);
}

/**
 * planos: [[idDeLinea | segundos, (t, k, u) => void]]. golpes: [[segundo, fuerza en px]] sacude la imagen.
 * ficha: { nombre:[..], precio, fecha, modelos:[..], dibujo() }
 */
export function arranca({ planos, golpes = [], ficha }) {
  const lista = planos.map(([a, fn]) => ({ a: typeof a === 'string' ? Math.max(0, L[a].t0 - 0.1) : a, fn })).sort((x, y) => x.a - y.a);
  window.PLANOS = lista.map((p) => p.a);
  window.DURACION = datos.dur;
  window.FPS = datos.fps;
  window.fotograma = (n) => {
    const t = n / datos.fps;
    const enTarjeta = t >= datos.final;
    let i = lista.length - 1;
    while (i > 0 && Math.min(t, datos.final - 0.01) < lista[i].a) i--;
    const p = lista[i], fin = lista[i + 1] ? lista[i + 1].a : datos.final;
    const k = clamp((t - p.a) / (fin - p.a)), u = t - p.a;
    cx.save();
    let dx = 0, dy = 0;
    for (const [cuando, fuerza] of golpes) {
      const d = t - cuando;
      if (d > 0 && d < 0.4) { dx += Math.sin(t * 97) * fuerza * (1 - d / 0.4); dy += Math.cos(t * 83) * fuerza * (1 - d / 0.4); }
    }
    const z = 1.03 + 0.03 * k + (i > 0 ? 0.07 * (1 - ease(u / 0.22)) : 0);
    cx.translate(W / 2 + dx, H / 2 + dy); cx.scale(z, z); cx.translate(-W / 2, -H / 2);
    p.fn(t, k, u);
    cx.restore();
    if (enTarjeta) tarjeta(t, ficha); else subtitulo(t);
    marca(cx, FUENTE);
  };
  window.foto = (n, calidad = 0.93) => {
    window.fotograma(n);
    return salida.toDataURL('image/jpeg', calidad).slice(23);
  };
  window.LISTO = true;
}
