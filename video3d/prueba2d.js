// PRUEBA DE ESTILO: Paco y Ramón en 2D sobre fondo 3D (voces y música reutilizadas del episodio 5).
// Uso: node render.js <build> --escena prueba2d.js
import * as THREE from 'three';
import { dibuja2d } from './personaje2d.js';
import { marca } from './marca.js';
import * as D from './decorado.js';

const W = 1080, H = 1920, FIN = 12.1;
const datos = await (await fetch('timeline.json')).json();
const L = Object.fromEntries(datos.lineas.map((l) => [l.id, l]));
const FPS = datos.fps;

const gl = document.createElement('canvas');
const render = new THREE.WebGLRenderer({ canvas: gl, antialias: true, preserveDrawingBuffer: true });
render.setPixelRatio(1);
render.setSize(W, H, false);
render.shadowMap.enabled = true;
render.shadowMap.type = THREE.PCFShadowMap;

const escena = new THREE.Scene();
escena.background = new THREE.Color(0x8fd0ff);
const camara = new THREE.PerspectiveCamera(50, W / H, 0.1, 300);
const hemi = new THREE.HemisphereLight(0xe4f2ff, 0x5b6b4a, 1.35);
const sol = new THREE.DirectionalLight(0xfff0d8, 1.7);
sol.castShadow = true;
sol.shadow.mapSize.set(2048, 2048);
Object.assign(sol.shadow.camera, { left: -16, right: 16, top: 16, bottom: -16, far: 80 });
sol.shadow.bias = -0.0006;
sol.shadow.normalBias = 0.03;
sol.position.set(6, 12, 8);
escena.add(hemi, sol);

const calle = D.calle();
const rojo = D.coche(0xd6303f);
const azul = D.coche(0x2f62c9);
rojo.g.position.set(-2.4, 0, -3.2);
rojo.g.rotation.y = 0.55;
azul.g.position.set(4.6, 0, -4.4);
azul.g.rotation.y = -0.5;
escena.add(calle.g, rojo.g, azul.g);

const salida = document.getElementById('salida');
const cx = salida.getContext('2d');

const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const ease = (v) => { v = clamp(v); return v * v * (3 - 2 * v); };
const salta = (v) => { v = clamp(v); const c = 1.9; return v <= 0 ? 0 : 1 + (c + 1) * (v - 1) ** 3 + c * (v - 1) ** 2; };
const mix = (a, b, k) => a + (b - a) * k;
const v3 = (a, b, k) => [mix(a[0], b[0], k), mix(a[1], b[1], k), mix(a[2], b[2], k)];
const limpia = (w) => w.toLowerCase().replace(/[¿?¡!.,:;…]/g, '');
const palabra = (id, trozo) => (L[id].palabras.find((p) => limpia(p.w) === trozo) || L[id].palabras[0]).t;

function habla(quien, t) {
  const p = datos.lineas.filter((l) => l.voz === quien).flatMap((l) => l.palabras).find((x) => t >= x.t && t <= x.t + x.d);
  return p ? 0.35 + 0.65 * Math.abs(Math.sin((t - p.t) * 19)) : 0;
}

function cam(k, de, a, mira, fov = 50, fovA = fov) {
  const e = ease(k);
  camara.position.set(...v3(de, a, e));
  camara.fov = mix(fov, fovA, e);
  camara.lookAt(...mira);
}

// Coloca un muñeco 2D con los pies en un punto del suelo 3D: la escala sale de la perspectiva de la cámara.
const pr = new THREE.Vector3();
function enPantalla(x, y, z) {
  pr.set(x, y, z).project(camara);
  return [(pr.x * 0.5 + 0.5) * W, (-pr.y * 0.5 + 0.5) * H];
}
function actor(quien, t, [x, z], o = {}) {
  const pies = enPantalla(x, 0, z);
  const bote = o.salto || 0; // altura de salto en unidades
  const arriba = enPantalla(x, 1, z);
  const s = Math.hypot(arriba[0] - pies[0], arriba[1] - pies[1]);
  const h = habla(quien, t);
  dibuja2d(cx, quien, { x: pies[0], y: pies[1] - bote * s, s, t, habla: h, estira: 1 + h * 0.025, ...o });
}

const FUENTE = '"Arial Black", "Segoe UI Black", Arial';
function texto(txt, x, y, tam, color = '#fff', escala = 1, ancho = 960) {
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
const rotulo = (t, desde, txt, y, tam, color) => { if (t > desde) texto(txt, W / 2, y, tam, color, salta((t - desde) / 0.3)); };

// rayas de cómic alrededor de la cara en los momentos de susto
function rayas(t, x, y, fuerza = 1) {
  cx.save();
  cx.translate(x, y);
  cx.fillStyle = `rgba(255,255,255,${0.75 * fuerza})`;
  for (let i = 0; i < 38; i++) {
    const a = (i / 38) * Math.PI * 2 + Math.sin(i * 12.9) * 0.07;
    const r = 640 + ((i * 137 + Math.floor(t * 12) * 53) % 260);
    cx.beginPath();
    cx.moveTo(Math.cos(a) * r, Math.sin(a) * r);
    cx.lineTo(Math.cos(a - 0.022) * 1700, Math.sin(a - 0.022) * 1700);
    cx.lineTo(Math.cos(a + 0.022) * 1700, Math.sin(a + 0.022) * 1700);
    cx.fill();
  }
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
  if (c) texto(c.txt, W / 2, 1490, 90, COLOR[c.voz], 0.82 + 0.18 * salta((t - c.t + 0.03) / 0.14), 930);
}

const PLANOS = [];
const plano = (a, fn) => PLANOS.push({ a, fn });
let delante = () => {};

// 1 · primer plano: Ramón en pánico
plano(0, (t, k) => {
  cam(k, [0.3, 2.9, 7.0], [0.1, 2.8, 6.1], [0, 2.55, 0], 46, 43);
  delante = () => {
    rayas(t, W / 2, 1000, 0.8);
    const m = Math.sin(t * 17);
    actor('ramon', t, [Math.sin(t * 31) * 0.025, 0.4], { cara: 'panico', salto: Math.abs(Math.sin(t * 8.5)) * 0.16, ladea: Math.sin(t * 8.5) * 0.07, izq: [-1.0, -1.05 + 0.18 * m, 'abierta'], der: [1.0, -1.05 - 0.18 * m, 'abierta'] });
    rotulo(t, 0.05, '⚠️ TU TESLA SIN BATERÍA', 390, 80, '#ff5252');
    rotulo(t, palabra('gancho', 'contigo') - 0.05, 'Y TÚ DENTRO', 510, 100, '#fff');
  };
});
// 2 · plano general con los dos
plano(palabra('gancho', 'sabes') - 0.12, (t, k) => {
  cam(k, [-0.9, 3.0, 10.2], [-0.2, 2.8, 9.2], [0, 1.7, 0], 48, 46);
  delante = () => {
    actor('ramon', t, [-1.15, 0.2], { cara: 'sorpresa', mira: 0.7, izq: [-0.85, -1.2, 'abierta'], der: [0.9, -0.3, 'abierta'] });
    const entra = salta(k * 2.2);
    actor('paco', t, [mix(3.4, 1.15, entra), 0.6], { cara: 'duda', salto: Math.abs(Math.sin(Math.min(1, k * 2.2) * Math.PI * 2)) * 0.25, mira: -0.7, der: [0.8, -1.0, 'indice'] });
    rotulo(t, palabra('gancho', 'sabes') - 0.05, '¿SABES SALIR?', 440, 118, '#ffe14d');
  };
});
// 3 · Ramón, enfadado, a lo bestia
plano(L.boton.t0 - 0.1, (t, k) => {
  const romper = palabra('boton', 'romper') - 0.05;
  cam(k, [1.4, 2.8, 7.4], [0.6, 2.6, 6.5], [0, 2.35, 0], 46, 43);
  delante = () => {
    const golpe = t > romper ? Math.sin((t - romper) * 15) : 0;
    if (t > romper) rayas(t, W / 2, 1050, 0.55);
    actor('ramon', t, [0, 0.3], t > romper
      ? { cara: 'enfado', ladea: -0.12 + 0.1 * golpe, izq: [-0.95, -0.2, 'puno'], der: [1.0 - 0.2 * golpe, -1.55 + 0.4 * golpe, 'puno'] }
      : { cara: 'enfado', mira: -0.4, izq: [-0.8, 0.1, 'puno'], der: [0.95, -0.55 + 0.07 * Math.sin(t * 14), 'indice'] });
    rotulo(t, romper, '💥 A LO BRUTO', 420, 100, '#ff5252');
  };
});
// 4 · Paco, tranquilo, tiene el truco
plano(L.palanca.t0 - 0.1, (t, k) => {
  const pal = palabra('palanca', 'palanca') - 0.1;
  cam(k, [-1.2, 2.8, 7.2], [-0.5, 2.7, 6.5], [0, 2.35, 0], 46, 44);
  delante = () => {
    actor('paco', t, [-0.15, 0.3], { cara: t > pal ? 'chulo' : 'feliz', mira: 0.2, der: [0.95, -1.15 + 0.06 * Math.sin(t * 6), 'indice'], izq: [-0.75, -0.2, 'abierta'] });
    rotulo(t, L.palanca.t0, '✋ QUIETO', 400, 104, '#8ff5e8');
    rotulo(t, pal, 'HAY UNA PALANCA', 525, 90, '#ffe14d');
  };
});
// 5 · los dos
plano(palabra('palanca', 'tira') - 0.1, (t, k) => {
  const tira = ease((t - palabra('palanca', 'tira')) / 0.6);
  cam(k, [0.7, 2.9, 10.0], [0.0, 2.6, 8.6], [0, 1.65, 0], 48, 45);
  delante = () => {
    actor('ramon', t, [-1.2, 0.1], { cara: tira > 0.7 ? 'sorpresa' : 'duda', mira: 0.8, der: [0.8, -1.0, 'puno'] });
    actor('paco', t, [0.9, 0.7], { cara: 'chulo', mira: -0.6, der: [0.9, mix(-0.35, -1.5, tira), 'puno'], ladea: 0.05 });
    rotulo(t, palabra('palanca', 'tira'), 'TIRA HACIA ARRIBA ↑', 430, 76, '#ffe14d');
  };
});

PLANOS.sort((a, b) => a.a - b.a);
window.PLANOS = PLANOS.map((p) => p.a);
window.DURACION = FIN;
window.FPS = FPS;

window.fotograma = (n) => {
  const t = n / FPS;
  let i = PLANOS.length - 1;
  while (i > 0 && t < PLANOS[i].a) i--;
  const p = PLANOS[i], fin = PLANOS[i + 1] ? PLANOS[i + 1].a : FIN;
  const k = clamp((t - p.a) / (fin - p.a));
  p.fn(t, k);
  if (i > 0) camara.fov *= 1 + 0.09 * (1 - ease((t - p.a) / 0.22)); // golpe de zoom en cada corte
  camara.updateProjectionMatrix();
  camara.updateMatrixWorld();
  calle.nubes.position.x = t * 0.25;
  render.render(escena, camara);
  cx.save();
  cx.filter = 'blur(3.5px) saturate(1.08)'; // fondo algo desenfocado para que el dibujo 2D salte
  cx.drawImage(gl, -8, -8, W + 16, H + 16);
  cx.restore();
  delante();
  subtitulo(t);
  marca(cx, FUENTE);
};
window.foto = (n, calidad = 0.93) => {
  window.fotograma(n);
  return salida.toDataURL('image/jpeg', calidad).slice(23);
};
window.LISTO = true;
