// Motor de la tanda «estilo Ricks Clips» (episodios 14-15, ESTILO_RICKCLIPS.md): fondo 3D detallado con luz cálida,
// renderizado UNA vez por vista y guardado (cada fotograma solo lo recorta con un empuje lento de cámara), y
// Paco y Ramón planos en 2D encima. Subtítulos de 1-2 palabras, cortes cada 1-2 s, marca arriba a la izquierda y
// tarjeta final con precio, enlace y aviso de afiliado. No lo usan los episodios 1-13.
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { dibuja2d } from './personaje2d.js';
import { marca } from './marca.js';

export { THREE };
export const W = 1080, H = 1920;
const ESC = 1.3; // el fondo se renderiza más grande para poder recortar planos cortos sin que se vea borroso
const RW = Math.round(W * ESC), RH = Math.round(H * ESC);
export const datos = await (await fetch('timeline.json')).json();
export const L = Object.fromEntries(datos.lineas.map((l) => [l.id, l]));

export const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
export const ease = (v) => { v = clamp(v); return v * v * (3 - 2 * v); };
export const salta = (v) => { v = clamp(v); const c = 1.9; return v <= 0 ? 0 : 1 + (c + 1) * (v - 1) ** 3 + c * (v - 1) ** 2; };
export const mix = (a, b, k) => a + (b - a) * k;
const limpia = (w) => w.toLowerCase().replace(/[¿?¡!.,:;…]/g, '');
export const palabra = (id, trozo, n = 0) => {
  const c = L[id].palabras.filter((p) => limpia(p.w) === trozo);
  return (c[n] || c[0] || L[id].palabras[0]).t;
};

// ---------------------------------------------------------------- 3D (solo para los fondos)
const gl = document.createElement('canvas');
const render = new THREE.WebGLRenderer({ canvas: gl, antialias: true, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
render.setPixelRatio(1);
render.setSize(RW, RH, false);
render.shadowMap.enabled = true;
render.shadowMap.type = THREE.PCFSoftShadowMap;
render.toneMapping = THREE.NeutralToneMapping;
export const escena = new THREE.Scene();
const pm = new THREE.PMREMGenerator(render);
escena.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture;
escena.environmentIntensity = 0.6;
export const camara = new THREE.PerspectiveCamera(50, W / H, 0.1, 400);
const compo = new EffectComposer(render, new THREE.WebGLRenderTarget(RW, RH, { type: THREE.HalfFloatType, samples: 4 }));
compo.addPass(new RenderPass(escena, camara));
compo.addPass(new UnrealBloomPass(new THREE.Vector2(RW / 2, RH / 2), 0.4, 0.45, 1.05));
compo.addPass(new OutputPass());

const cieloU = { arriba: { value: new THREE.Color(0x6f9fe0) }, abajo: { value: new THREE.Color(0xffd9b0) } };
export const cielo = new THREE.Mesh(new THREE.SphereGeometry(300, 32, 16), new THREE.ShaderMaterial({
  side: THREE.BackSide, depthWrite: false, uniforms: cieloU,
  vertexShader: 'varying vec3 p; void main(){p=position; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader: 'uniform vec3 arriba; uniform vec3 abajo; varying vec3 p; void main(){float h=clamp(normalize(p).y*2.4,0.,1.); gl_FragColor=vec4(mix(abajo,arriba,pow(h,.75)),1.);\n#include <colorspace_fragment>\n}',
}));
escena.add(cielo);
export const hemi = new THREE.HemisphereLight(0xffe9d2, 0x4a4d5e, 1.15);
export const sol = new THREE.DirectionalLight(0xffd6a8, 2.6);
sol.castShadow = true;
sol.shadow.mapSize.set(2048, 2048);
Object.assign(sol.shadow.camera, { left: -18, right: 18, top: 18, bottom: -18, near: 1, far: 90 });
sol.shadow.bias = -0.0004;
sol.shadow.normalBias = 0.035;
export const relleno = new THREE.PointLight(0xffc890, 0, 16, 1.2);
escena.add(hemi, sol, sol.target, relleno);

/** Luz de la vista: cielo [arriba, abajo], sol {pos, mira, color, fuerza}, hemi, exposición y relleno cálido. */
export function luz({ cieloAr = 0x6f9fe0, cieloAb = 0xffd9b0, solPos = [-10, 9, 14], mira = [0, 0, 0], solColor = 0xffd6a8, solF = 2.6, hemiF = 1.15, expo = 1.05, rell = null } = {}) {
  cieloU.arriba.value.setHex(cieloAr);
  cieloU.abajo.value.setHex(cieloAb);
  sol.position.set(...solPos);
  sol.target.position.set(...mira);
  sol.color.setHex(solColor);
  sol.intensity = solF;
  hemi.intensity = hemiF;
  render.toneMappingExposure = expo;
  if (rell) { relleno.position.set(...rell.pos); relleno.intensity = rell.f; relleno.color.setHex(rell.color || 0xffc890); } else relleno.intensity = 0;
}
export function mira(pos, objetivo, fov = 50) {
  camara.position.set(...pos);
  camara.fov = fov;
  camara.lookAt(...objetivo);
  camara.updateProjectionMatrix();
  camara.updateMatrixWorld();
}

// vistas: nombre -> función que deja la escena (visibilidad, coches, cámara, luz) lista para esa foto
const vistas = {}, cache = {}, camaras = {};
export const vista = (nombre, monta) => { vistas[nombre] = monta; };
function foto(nombre) {
  if (!cache[nombre]) {
    vistas[nombre]();
    compo.render();
    const c = document.createElement('canvas');
    c.width = RW; c.height = RH;
    c.getContext('2d').drawImage(gl, 0, 0);
    cache[nombre] = c;
    camaras[nombre] = camara.clone();
  }
  return cache[nombre];
}

// ---------------------------------------------------------------- 2D
export const salida = document.getElementById('salida');
export const cx = salida.getContext('2d');

/**
 * Pinta el fondo guardado. z: zoom sobre el encuadre completo (1 = la foto entera); (x, y) 0..1: centro del recorte;
 * pan [dx, dy] en fracción del ancho que se recorre durante el plano (k 0..1). Ligero desenfoque de profundidad.
 */
function recorte({ z = 1, x = 0.5, y = 0.5, pan = [0, 0] }, k) {
  const sw = RW / z, sh = RH / z;
  const cxr = clamp((x + pan[0] * ease(k)) * RW, sw / 2, RW - sw / 2);
  const cyr = clamp((y + pan[1] * ease(k)) * RH, sh / 2, RH - sh / 2);
  return { sx: cxr - sw / 2, sy: cyr - sh / 2, sw, sh };
}
export function fondo(nombre, k = 0, o = {}) {
  const img = foto(nombre);
  const { sx, sy, sw, sh } = recorte(o, k);
  cx.save();
  cx.filter = `blur(${o.desenfoque ?? 1.4}px) saturate(1.1)`;
  cx.drawImage(img, sx, sy, sw, sh, -10, -10, W + 20, H + 20);
  cx.restore();
}
/** Dónde cae en pantalla el punto 3D p ([x,y,z]) de la vista «nombre» con el mismo recorte que fondo(). */
export function donde(nombre, p, o = {}, k = 0) {
  foto(nombre);
  const v = new THREE.Vector3(...p).project(camaras[nombre]);
  const { sx, sy, sw, sh } = recorte(o, k);
  const px = (v.x + 1) / 2 * RW, py = (1 - v.y) / 2 * RH;
  return [(px - sx) * (W + 20) / sw - 10, (py - sy) * (H + 20) / sh - 10];
}
export function tinte(color, a) { if (a > 0) { cx.save(); cx.globalAlpha = a; cx.fillStyle = color; cx.fillRect(-80, -80, W + 160, H + 160); cx.restore(); } }

function habla(quien, t) {
  const p = datos.lineas.filter((l) => l.voz === quien).flatMap((l) => l.palabras).find((x) => t >= x.t && t <= x.t + x.d);
  return p ? 0.35 + 0.65 * Math.abs(Math.sin((t - p.t) * 19)) : 0;
}
// Paco de la serie desde el ep10: camiseta ROJA con el símbolo de Tesla en NEGRO
const ROPA = { paco: { cuerpo: '#d3222c', sombra: '#a3141c', logoColor: '#0d0d10' } };
// muñeco: pies en (x, y), s píxeles por unidad (mide ~3 unidades). bote: saltito suave en unidades.
export function pj(quien, t, x, y, s, o = {}) {
  const h = habla(quien, t);
  const bote = (o.bote ?? 0.04) * Math.abs(Math.sin(t * 4.2 + (quien === 'ramon' ? 1 : 0)));
  dibuja2d(cx, quien, { x, y: y - ((o.salto || 0) + (h ? bote : 0)) * s, s, t, habla: h, estira: 1 + h * 0.03, ropa: ROPA[quien], ...o });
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
  cx.lineWidth = tam * 0.26;
  cx.strokeStyle = '#08080c';
  cx.strokeText(txt, 0, 0, ancho);
  cx.fillStyle = color;
  cx.fillText(txt, 0, 0, ancho);
  cx.restore();
}
// cartel de atrezo (rótulo con fondo, legible): aparece con rebote desde «desde»
export function cartel(t, desde, txt, x, y, tam = 64, fondoColor = '#fff7d6', color = '#14141a', giro = 0) {
  const e = salta((t - desde) / 0.3);
  if (e <= 0) return;
  cx.save();
  cx.translate(x, y);
  cx.rotate(giro);
  cx.scale(e, e);
  cx.font = `900 ${tam}px ${FUENTE}`;
  const w = cx.measureText(txt).width + tam * 0.9, h = tam * 1.5;
  cx.fillStyle = fondoColor;
  cx.strokeStyle = '#0b0b10';
  cx.lineWidth = 10;
  cx.beginPath(); cx.roundRect(-w / 2, -h / 2, w, h, tam * 0.3); cx.fill(); cx.stroke();
  cx.fillStyle = color;
  cx.textAlign = 'center';
  cx.textBaseline = 'middle';
  cx.fillText(txt, 0, 4);
  cx.restore();
}
export function rayas(t, x, y, fuerza = 1) {
  cx.save();
  cx.translate(x, y);
  cx.fillStyle = `rgba(255,255,255,${0.65 * fuerza})`;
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
export function foco(x, y, r) {
  cx.save();
  cx.beginPath(); cx.arc(x, y, r, 0, Math.PI * 2);
  const g = cx.createRadialGradient(x, y, r * 0.2, x, y, r);
  g.addColorStop(0, '#ffffff'); g.addColorStop(1, '#ffe2b8');
  cx.fillStyle = g; cx.fill();
  cx.lineWidth = 16; cx.strokeStyle = '#08080c'; cx.stroke();
  cx.restore();
}
// nube de mal olor (verde) o de vapor: (x, y) centro, r radio
export function nube(t, x, y, r, color = 'rgba(132,170,60,.78)', lineas = true) {
  cx.save();
  cx.fillStyle = color;
  cx.strokeStyle = 'rgba(40,60,20,.9)';
  cx.lineWidth = 7;
  cx.beginPath();
  for (let i = 0; i < 7; i++) {
    const a = (i / 7) * Math.PI * 2 + t * 0.4;
    const rr = r * (0.5 + 0.12 * Math.sin(t * 2.3 + i * 1.7));
    cx.moveTo(x + Math.cos(a) * r * 0.55 + rr, y + Math.sin(a) * r * 0.4);
    cx.arc(x + Math.cos(a) * r * 0.55, y + Math.sin(a) * r * 0.4, rr, 0, Math.PI * 2);
  }
  cx.fill();
  if (lineas) for (let i = -1; i <= 1; i++) {
    const bx = x + i * r * 0.45;
    cx.beginPath();
    for (let j = 0; j <= 12; j++) {
      const yy = y - r * 0.9 - j * r * 0.06 - ((t * 60) % 30);
      const xx = bx + Math.sin(j * 0.9 + t * 5 + i) * r * 0.08;
      j ? cx.lineTo(xx, yy) : cx.moveTo(xx, yy);
    }
    cx.stroke();
  }
  cx.restore();
}
// gotas que salen disparadas desde (x, y) en abanico hacia «ang» (radianes), color barro
export function salpica(t, x, y, ang, fuerza = 1, color = '#6b4423', n = 26, semilla = 1) {
  cx.save();
  cx.fillStyle = color;
  cx.strokeStyle = '#0b0b10';
  cx.lineWidth = 4;
  for (let i = 0; i < n; i++) {
    const f = ((t * 1.6 + i * 0.137 * semilla) % 1);
    const a = ang + (Math.sin(i * 7.3 * semilla) * 0.5);
    const d = f * 520 * fuerza;
    const r = (10 + (i % 5) * 5) * (1 - f * 0.5);
    const px = x + Math.cos(a) * d, py = y + Math.sin(a) * d + f * f * 260;
    cx.beginPath(); cx.ellipse(px, py, r * 1.3, r, a, 0, Math.PI * 2); cx.fill(); cx.stroke();
  }
  cx.restore();
}

// ---------------------------------------------------------------- subtítulos de 1-2 palabras
const trozos = [];
for (const l of datos.lineas) {
  let g = [];
  l.palabras.forEach((p, i) => {
    g.push(p);
    const sig = l.palabras[i + 1];
    const largo = g.map((x) => x.w).join(' ').length;
    if (!sig || /[.,:;?!…]$/.test(p.w) || g.length === 2 || largo + sig.w.length + 1 > 13 || p.w.length > 7) {
      trozos.push({ t: g[0].t, fin: l.t1 + 0.12, voz: l.voz, txt: g.map((x) => x.w).join(' ').replace(/(?<![.])[.,:;]$/, '').toUpperCase() });
      g = [];
    }
  });
}
trozos.forEach((c, i) => { if (trozos[i + 1]) c.fin = Math.min(c.fin, trozos[i + 1].t); });
export const SUB_Y = 1440;
function subtitulo(t) {
  const c = trozos.find((x) => t >= x.t - 0.03 && t < x.fin);
  if (c) texto(c.txt, W / 2, SUB_Y, 112, '#fff', 0.8 + 0.2 * salta((t - c.t + 0.03) / 0.12), 980);
}

// ---------------------------------------------------------------- tarjeta final
function tarjeta(t, f) {
  const s = (d) => salta((t - datos.final - d) / 0.32);
  cx.fillStyle = `rgba(16,10,6,${0.86 * clamp((t - datos.final) / 0.4)})`;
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
 * planos: [[idDeLinea | segundos, (t, k, u) => void]] (la cámara empuja lento dentro de cada plano y da un
 * pequeño golpe de zoom en cada corte). golpes: [[segundo, px]] sacuden la imagen.
 * ficha: { nombre:[..], precio, fecha, modelos:[..], dibujo() } para la tarjeta final.
 */
export function arranca({ planos, golpes = [], ficha }) {
  const lista = planos.map(([a, fn]) => ({ a: typeof a === 'string' ? Math.max(0, L[a].t0 - 0.08) : a, fn })).sort((x, y) => x.a - y.a);
  window.PLANOS = lista.map((p) => p.a);
  window.DURACION = datos.dur;
  window.FPS = datos.fps;
  window.fotograma = (n) => {
    const t = n / datos.fps;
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
    const z = 1.0 + 0.06 * k + (i > 0 ? 0.05 * (1 - ease(u / 0.2)) : 0);
    cx.translate(W / 2 + dx, H / 2 + dy); cx.scale(z, z); cx.translate(-W / 2, -H / 2);
    p.fn(t, k, u);
    cx.restore();
    if (t >= datos.final) tarjeta(t, ficha); else subtitulo(t);
    marca(cx, FUENTE);
  };
  window.foto = (n, calidad = 0.93) => {
    window.fotograma(n);
    return salida.toDataURL('image/jpeg', calidad).slice(23);
  };
  window.LISTO = true;
}
