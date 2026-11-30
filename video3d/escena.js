// Montaje: planos, cámara, luces, acción y rótulos. window.fotograma(n) es determinista.
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { Muneco, toon } from './personaje.js';
import { marca } from './marca.js';
import * as D from './decorado.js';
import * as G from './decorado3.js';

const W = 1080, H = 1920;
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
const camara = new THREE.PerspectiveCamera(50, W / H, 0.1, 300);
const destino = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, samples: 4 });
const compo = new EffectComposer(render, destino);
compo.addPass(new RenderPass(escena, camara));
const brillo = new UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), 0.5, 0.45, 1.05);
compo.addPass(brillo);
compo.addPass(new OutputPass());

const salida = document.getElementById('salida');
const cx = salida.getContext('2d');

// ---------- cielo ----------
const cieloU = { arriba: { value: new THREE.Color() }, abajo: { value: new THREE.Color() } };
const cielo = new THREE.Mesh(new THREE.SphereGeometry(150, 32, 16), new THREE.ShaderMaterial({
  side: THREE.BackSide, depthWrite: false, uniforms: cieloU,
  vertexShader: 'varying vec3 p; void main(){p=position; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader: 'uniform vec3 arriba; uniform vec3 abajo; varying vec3 p; void main(){float h=clamp(normalize(p).y*2.6,0.,1.); gl_FragColor=vec4(mix(abajo,arriba,pow(h,.7)),1.);\n#include <colorspace_fragment>\n}',
}));
escena.add(cielo);
const estrellas = (() => {
  const v = [];
  for (let i = 0; i < 900; i++) {
    const a = D.azar() * Math.PI * 2, h = 0.04 + D.azar() * 0.9, r = 140;
    v.push(Math.cos(a) * r * Math.sqrt(1 - h * h), r * h, Math.sin(a) * r * Math.sqrt(1 - h * h));
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3));
  return new THREE.Points(g, new THREE.PointsMaterial({ color: 0xffffff, size: 2.4, sizeAttenuation: false, transparent: true }));
})();
const luna = new THREE.Mesh(new THREE.SphereGeometry(3.2, 32, 20), new THREE.MeshBasicMaterial({ color: new THREE.Color(1.5, 1.55, 1.7) }));
escena.add(estrellas, luna);

// ---------- luces (siempre las mismas; cada plano las recoloca) ----------
const hemi = new THREE.HemisphereLight(0xffffff, 0x556644, 1);
const sol = new THREE.DirectionalLight(0xffffff, 2);
sol.castShadow = true;
sol.shadow.mapSize.set(2048, 2048);
Object.assign(sol.shadow.camera, { left: -14, right: 14, top: 14, bottom: -14, far: 80 });
sol.shadow.bias = -0.0006;
sol.shadow.normalBias = 0.03;
escena.add(hemi, sol, sol.target);
const foco = (tam) => {
  const s = new THREE.SpotLight(0xffffff, 0, 0, 0.7, 0.35, 0);
  s.castShadow = true;
  s.shadow.mapSize.set(tam, tam);
  s.shadow.bias = -0.0008;
  s.shadow.normalBias = 0.02;
  s.shadow.camera.near = 0.1;
  escena.add(s, s.target);
  return s;
};
const focoR = foco(1024);
const anillo = Array.from({ length: 8 }, () => foco(512));
const relleno = new THREE.PointLight(0xffffff, 0, 9, 1);
escena.add(relleno);

// ---------- escenarios ----------
const jar = G.jardin();
const grill = G.barbacoa();
const nube = G.humo();
const mesa = G.mesaPostre();
const tenazas = G.pinzas(), pila = G.bateria(), tacho = G.cubo(), dossier = G.carpeta();
const cocheP = D.coche(0xd6303f);
const coche = cocheP;
cocheP.g.position.set(1.6, 0, -6.2);
cocheP.g.rotation.y = -0.55;
escena.add(jar, grill, nube, mesa, tenazas, pila, tacho, dossier, cocheP.g);
const paco = new Muneco({ cuerpo: 0x1fb6a6, gorro: 0xffc43d });
const ramon = new Muneco({ cuerpo: 0xf47b20, gorro: 0x33384a, bigote: true, ancho: 1.22 });
escena.add(paco.g, ramon.g);

function ver(...cosas) {
  for (const o of [jar, grill, mesa, cocheP.g]) o.visible = false;
  for (const o of cosas) o.visible = true;
}

// ---------- utilidades ----------
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const ease = (v) => { v = clamp(v); return v * v * (3 - 2 * v); };
const salta = (v) => { v = clamp(v); const c = 1.9; return 1 + (c + 1) * (v - 1) ** 3 + c * (v - 1) ** 2; };
const mix = (a, b, k) => a + (b - a) * k;
const v3 = (a, b, k) => [mix(a[0], b[0], k), mix(a[1], b[1], k), mix(a[2], b[2], k)];
const palabra = (id, trozo) => (L[id].palabras.find((p) => p.w.toLowerCase().includes(trozo)) || L[id].palabras[0]).t;

function habla(quien, t) {
  const voz = quien === ramon ? 'ramon' : 'paco';
  const l = datos.lineas.find((x) => x.voz === voz && t >= x.t0 && t <= x.t1);
  return l ? 0.55 + 0.45 * Math.abs(Math.sin(t * 22)) : 0;
}
function pon(m, x, y, z, ry = 0) {
  m.g.visible = true;
  m.g.position.set(x, y, z);
  m.g.rotation.set(0, ry, 0);
  m.g.scale.setScalar(1);
}
function mano(m, i) {
  m.g.updateMatrixWorld(true);
  return m.brazos[i].mano.getWorldPosition(new THREE.Vector3()).toArray();
}
const suma = (a, b) => [a[0] + b[0], a[1] + b[1], a[2] + b[2]];
function mira(pos, hacia, fov = 50) {
  camara.position.set(...pos);
  camara.fov = fov;
  camara.lookAt(...hacia);
}
function cam(k, de, a, miraDe, miraA = miraDe, fov = 50, fovA = fov) {
  const e = ease(k);
  mira(v3(de, a, e), v3(miraDe, miraA, e), mix(fov, fovA, e));
}

// n: 0 = atardecer, 1 = noche
const C = (h) => new THREE.Color(h);
function ambiente(n) {
  cieloU.arriba.value.copy(C(0x2f7fe0)).lerp(C(0x050a22), n);
  cieloU.abajo.value.copy(C(0xffc58a)).lerp(C(0x23335e), n);
  hemi.color.copy(C(0xdcecff)).lerp(C(0x7c92d8), n);
  hemi.groundColor.copy(C(0x6b7a4a)).lerp(C(0x1d2430), n);
  hemi.intensity = mix(1.35, 0.7, n);
  sol.color.copy(C(0xffe0b0)).lerp(C(0x9db4ff), n);
  sol.intensity = mix(2.1, 0.55, n);
  sol.position.set(mix(7, -6, n), mix(11, 12, n), 9);
  sol.target.position.set(0, 0, 0);
  estrellas.material.opacity = ease(n * 1.4 - 0.4);
  luna.position.set(-26, mix(8, 40, ease(n)), -95);
  luna.visible = n > 0.55;
}

// ---------- rótulos 2D ----------
let extras = [];
const FUENTE = '"Arial Black", "Segoe UI Black", Arial';
function texto(txt, x, y, tam, color = '#fff', escala = 1, ancho = 940) {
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
function proyecta(p) {
  const v = new THREE.Vector3(...p).project(camara);
  return [(v.x * 0.5 + 0.5) * W, (-v.y * 0.5 + 0.5) * H];
}

const trozos = [];
for (const l of datos.lineas) {
  let g = [];
  l.palabras.forEach((p, i) => {
    g.push(p);
    const sig = l.palabras[i + 1];
    const largo = g.map((x) => x.w).join(' ').length;
    if (!sig || /[.,:;?!…]$/.test(p.w) || g.length === 3 || largo + sig.w.length + 1 > 16) {
      trozos.push({ t: g[0].t, fin: l.t1 + 0.12, txt: g.map((x) => x.w).join(' ').replace(/(?<![.])[.,:;]$/, '') });
      g = [];
    }
  });
}
trozos.forEach((c, i) => { if (trozos[i + 1]) c.fin = Math.min(c.fin, trozos[i + 1].t); });
function subtitulo(t) {
  const c = trozos.find((x) => t >= x.t - 0.03 && t < x.fin);
  if (c) texto(c.txt, W / 2, 1300, 94, '#fff', 0.82 + 0.18 * salta((t - c.t + 0.03) / 0.14), 930);
}

// ---------- planos ----------
const PLANOS = [];
const plano = (a, fn) => PLANOS.push({ a, fn });
const rotulo = (t, desde, txt, y, tam, color) => { if (t > desde) texto(txt, W / 2, y, tam, color, salta((t - desde) / 0.3)); };

function panel(x, y, w, h, color = 'rgba(8,12,30,.86)', r = 38) {
  cx.fillStyle = color;
  cx.beginPath();
  cx.roundRect(x, y, w, h, r);
  cx.fill();
}
// sello rojo «BULO» que cae de golpe
function sello(t, desde, x = W / 2, y = 560, tam = 1) {
  const d = t - desde;
  if (d < 0) return;
  const e = ease(d / 0.2);
  cx.save();
  cx.translate(x, y);
  cx.rotate(-0.2);
  cx.scale(tam * mix(2.6, 1, e), tam * mix(2.6, 1, e));
  cx.globalAlpha = clamp(d / 0.12);
  panel(-250, -110, 500, 220, 'rgba(255,245,240,.95)', 30);
  cx.strokeStyle = '#d4162a';
  cx.lineWidth = 18;
  cx.beginPath();
  cx.roundRect(-232, -92, 464, 184, 20);
  cx.stroke();
  cx.fillStyle = '#d4162a';
  cx.font = `900 150px ${FUENTE}`;
  cx.textAlign = 'center';
  cx.textBaseline = 'middle';
  cx.fillText('BULO', 0, 8, 420);
  cx.restore();
}
// globo de cómic con la cola hacia abajo
function globo(x, y, txt, s) {
  if (s <= 0) return;
  cx.save();
  cx.translate(x, y);
  cx.scale(s, s);
  cx.fillStyle = '#fff';
  cx.strokeStyle = '#08080c';
  cx.lineWidth = 10;
  cx.beginPath();
  cx.roundRect(-165, -72, 330, 144, 70);
  cx.stroke();
  cx.fill();
  cx.beginPath();
  cx.moveTo(-30, 66);
  cx.lineTo(0, 128);
  cx.lineTo(34, 66);
  cx.fill();
  cx.fillStyle = '#10121c';
  cx.font = `900 52px ${FUENTE}`;
  cx.textAlign = 'center';
  cx.textBaseline = 'middle';
  cx.fillText(txt, 0, 4, 290);
  cx.restore();
}
function llamita(x, y, s, color) {
  cx.save();
  cx.translate(x, y);
  cx.scale(s, s);
  cx.fillStyle = color;
  cx.beginPath();
  cx.moveTo(0, -70);
  cx.bezierCurveTo(20, -30, 52, -12, 46, 28);
  cx.bezierCurveTo(40, 66, -40, 66, -46, 28);
  cx.bezierCurveTo(-52, -4, -24, -14, -18, -36);
  cx.bezierCurveTo(-6, -22, 2, -40, 0, -70);
  cx.fill();
  cx.fillStyle = '#ffe14d';
  cx.beginPath();
  cx.ellipse(0, 28, 18, 26, 0, 0, Math.PI * 2);
  cx.fill();
  cx.restore();
}

// escena base: barbacoa en el jardín
function fiesta(n = 0.22, quemado = 0, llama = 0.22, t = 0, fum = 0.25) {
  ambiente(n);
  ver(jar, grill, coche.g);
  grill.pinta({ quemado, llama, t });
  nube.pon(0, 1.35, 0.55, fum, t);
  relleno.position.set(0, 1.7, 1.5);
  relleno.color.set(0xff9a48);
  relleno.intensity = 0.25 + llama * 0.8;
}
const RX = -1.15, PX = 1.35;
function cunado(t, extra = {}) {
  pon(ramon, extra.x ?? RX, 0, extra.z ?? -0.15, extra.ry ?? 0.22);
  ramon.pose(extra.pose ?? { izq: [-0.7, 1.25, 0.45], der: [0.5, 1.55, 0.7] });
  ramon.cara(extra.cara ?? 'chulo', habla(ramon, t));
}
function conPinzas(t, abre = 0) {
  const p = mano(ramon, 1);
  tenazas.visible = true;
  tenazas.position.set(p[0], p[1] + 0.05, p[2] + 0.05);
  tenazas.rotation.set(0.15, 0, -0.35 + abre);
}
function listo(t, extra = {}) {
  pon(paco, extra.x ?? PX, 0, extra.z ?? 0.15, extra.ry ?? -0.3);
  paco.pose(extra.pose ?? { izq: [-0.5, 1.15, 0.45], der: [0.55, 1.0, 0.1] });
  paco.cara(extra.cara ?? 'feliz', habla(paco, t));
}
// Paco con la carpeta delante del pecho
function conCarpeta(t, extra = {}, sube = 1) {
  const y = mix(0.7, extra.alto ?? 1.5, sube);
  listo(t, { ...extra, pose: { izq: [-0.45, y - 0.1, 0.55], der: [0.45, y - 0.1, 0.55], inclina: extra.inclina ?? 0 } });
  paco.g.updateMatrixWorld(true);
  const p = paco.g.localToWorld(new THREE.Vector3(0, y, 0.66));
  dossier.visible = true;
  dossier.position.copy(p);
  dossier.rotation.set(-0.08, paco.g.rotation.y, 0);
  dossier.scale.setScalar(extra.esc ?? 0.85);
}

// 1 · tres bulos antes de las chuletas
plano(0, (t, k) => {
  fiesta(0.15, 0.1, 0.3, t);
  const m = Math.sin(t * 12);
  cunado(t, { x: -0.25, ry: 0.05, pose: { izq: [-0.85, 1.9 + 0.2 * m, 0.4], der: [0.8, 1.9 - 0.2 * m, 0.5], inclina: -0.05 }, cara: 'risa' });
  conPinzas(t, 0.2 * m);
  cam(k, [0.5, 2.6, 6.4], [0.1, 2.5, 7.0], [-0.2, 2.35, 0], [-0.2, 2.4, 0], 50, 50);
  extras.push(() => {
    const ini = palabra('gancho', 'tres') - 0.1;
    globo(300, 480, '¡BATERÍA!', 1.45 * salta((t - ini) / 0.25));
    globo(785, 650, '¡FUEGO!', 1.45 * salta((t - ini - 0.28) / 0.25));
    globo(700, 350, '¡HUMO!', 1.45 * salta((t - ini - 0.56) / 0.25));
  });
});
plano(palabra('gancho', 'antes') - 0.1, (t, k) => {
  fiesta(0.15, 0.15, 0.35, t);
  cunado(t, { cara: 'risa' });
  conPinzas(t);
  listo(t, { cara: 'duda' });
  cam(k, [0.9, 2.9, 10.6], [0.2, 2.7, 9.4], [0, 1.8, -0.4], undefined, 50, 49);
  extras.push(() => rotulo(t, palabra('gancho', 'antes'), '3 BULOS 🔥', 420, 130, '#ffe14d'));
});
// 2 · Paco venía con datos
plano(L.datos.t0 - 0.1, (t, k) => {
  fiesta(0.2, 0.2, 0.2, t);
  const sube = salta((t - palabra('datos', 'venía') + 0.1) / 0.45);
  conCarpeta(t, { ry: -0.22, cara: 'chulo' }, sube);
  cam(k, [0.9, 2.3, 6.4], [1.05, 2.15, 5.3], [1.25, 1.9, 0.2], undefined, 46, 42);
  extras.push(() => rotulo(t, palabra('datos', 'datos') - 0.08, '📁 CON DATOS', 440, 104, '#7dff9b'));
});
// 3 · bulo 1: la batería a la basura
plano(L.bateria.t0 - 0.12, (t, k) => {
  fiesta(0.2, 0.25, 0.25, t);
  const tira = ease((t - palabra('bateria', 'basura') + 0.3) / 0.5);
  cunado(t, { x: -0.1, z: 0.9, ry: -0.15, pose: tira < 0.45
    ? { izq: [-0.62, 2.95, 0.35], der: [0.62, 2.95, 0.35], inclina: -0.08 }
    : { izq: [-1.05, 1.7, 0.45], der: [0.2, 1.8, 0.75], inclina: 0.1, ladea: 0.2 } });
  tacho.visible = true;
  tacho.position.set(-1.65, 0, 1.55);
  pila.visible = true;
  const a = [-0.15, 3.32, 1.25], b = [-1.65, 0.8, 1.55];
  pila.position.set(mix(a[0], b[0], tira), mix(a[1], b[1], tira) + Math.sin(Math.PI * tira) * 0.9, mix(a[2], b[2], tira));
  pila.rotation.set(0, -0.15, tira * 2.4);
  cam(k, [-0.2, 2.9, 9.6], [-0.6, 2.7, 8.6], [-0.65, 2.05, 0.9], undefined, 50, 49);
  extras.push(() => rotulo(t, L.bateria.t0, 'BULO Nº 1', 380, 100, '#ff5252'));
});
// 4a · sello y garantía
plano(L.garantia.t0 - 0.1, (t, k) => {
  fiesta(0.25, 0.3, 0.2, t);
  conCarpeta(t, { ry: -0.2, cara: 'chulo', alto: 1.35 });
  cam(k, [1.0, 2.9, 7.4], [1.15, 2.85, 6.6], [1.3, 2.75, 0.2], undefined, 50, 47);
  extras.push(() => {
    const g = palabra('garantia', 'ocho') - 0.1;
    sello(t, L.garantia.t0 - 0.05, W / 2, 430, 0.95);
    if (t > g) {
      const s = salta((t - g) / 0.3);
      texto('8 AÑOS', W / 2, 660, 170, '#7dff9b', s);
      texto('DE GARANTÍA', W / 2, 800, 84, '#fff', s);
    }
  });
});
// 4b · 85 % a 320.000 km
plano(palabra('garantia', 'y') - 0.1, (t, k) => {
  fiesta(0.3, 0.35, 0.2, t);
  conCarpeta(t, { ry: -0.2, cara: 'feliz', alto: 1.35 });
  cam(k, [1.5, 3.1, 8.4], [1.25, 3.0, 7.8], [1.3, 3.0, 0.2], undefined, 50, 49);
  extras.push(() => {
    const ini = palabra('garantia', 'gran') - 0.15;
    const km = palabra('garantia', 'trescientos') - 0.1;
    const pct = palabra('garantia', 'ochenta') - 0.35;
    const lleno = mix(1, 0.85, ease((t - pct) / 0.9));
    panel(70, 280, 940, 700);
    texto('MODEL 3 / Y DE GRAN AUTONOMÍA', W / 2, 345, 48, '#9ff3ff', salta((t - ini) / 0.3));
    if (t > km) texto('A LOS 320.000 km', W / 2, 440, 76, '#fff', salta((t - km) / 0.3));
    cx.strokeStyle = '#fff';
    cx.lineWidth = 14;
    cx.beginPath();
    cx.roundRect(190, 520, 660, 230, 34);
    cx.stroke();
    cx.fillStyle = '#fff';
    cx.fillRect(862, 590, 30, 90);
    cx.fillStyle = '#35c96a';
    cx.beginPath();
    cx.roundRect(210, 540, t > pct ? 620 * lleno : 1, 190, 20);
    cx.fill();
    texto(t > pct ? `${Math.round(lleno * 100)} %` : '¿? %', 520, 638, 140);
    texto('DE CAPACIDAD, DE MEDIA', W / 2, 820, 52, '#fff', 1);
    texto('Dato de Tesla (informe de impacto)', W / 2, 910, 36, '#cfd6e8', 1);
  });
});
// 5 · bulo 2: arden como cerillas
plano(L.arden.t0 - 0.12, (t, k) => {
  const f = salta((t - L.arden.t0 + 0.05) / 0.4);
  fiesta(0.45, 0.55, 0.3 + 1.15 * f, t, 0.5);
  cunado(t, { x: -1.35, z: 0.1, pose: { izq: [-1.0, 2.5, 0.3], der: [0.9, 2.6, 0.4], inclina: -0.2 }, cara: 'sorpresa' });
  listo(t, { x: 1.55, cara: 'sorpresa', pose: { izq: [-0.5, 1.7, 0.6], der: [0.6, 1.5, 0.3], inclina: -0.12 } });
  cam(k, [0.3, 2.7, 10.0], [-0.2, 2.6, 8.8], [-0.05, 2.0, 0.1], undefined, 50, 49);
  extras.push(() => rotulo(t, L.arden.t0, 'BULO Nº 2', 380, 100, '#ff5252'));
});
// 6 · una llama frente a ocho
plano(L.fuego.t0 - 0.1, (t, k) => {
  fiesta(0.45, 0.6, 0.2, t, 0.3);
  conCarpeta(t, { ry: -0.2, cara: 'chulo', alto: 1.35 });
  cam(k, [1.5, 3.1, 8.4], [1.25, 3.0, 7.8], [1.3, 3.0, 0.2], undefined, 50, 49);
  extras.push(() => {
    const ocho = palabra('fuego', 'ocho') - 0.2;
    panel(70, 280, 940, 700);
    texto('INCENDIOS POR KILÓMETRO', W / 2, 345, 56, '#9ff3ff', 1);
    texto('(Estados Unidos)', W / 2, 410, 40, '#cfd6e8', 1);
    texto('TESLA', 300, 500, 62, '#7dff9b', 1);
    llamita(300, 670, 1.15, '#ff7a1a');
    texto('MEDIA', 760, 500, 62, '#ff7b7b', 1);
    for (let i = 0; i < 8; i++) {
      const s = salta((t - ocho - i * 0.08) / 0.25);
      if (s > 0) llamita(625 + (i % 4) * 92, 620 + Math.floor(i / 4) * 140, 0.7 * s, '#ff5a1a');
    }
    texto('≈ 8 VECES MENOS', W / 2, 875, 72, '#ffe14d', salta((t - ocho) / 0.3));
    texto('Según Tesla, 2012-2024 (flota más nueva que la media)', W / 2, 940, 34, '#cfd6e8', 1);
    sello(t, L.fuego.t0, 830, 1080, 0.6);
  });
});
// 7 · último cartucho
plano(L.cartucho.t0 - 0.12, (t, k) => {
  fiesta(0.6, 0.6, 0.25, t, 0.2);
  cunado(t, { x: -1.15, z: 0.9, ry: 0.1, pose: { izq: [-0.6, 1.3, 0.55], der: [0.3, 1.6, 0.75], inclina: 0.08 }, cara: 'enfado' });
  conPinzas(t);
  cam(k, [-0.9, 2.1, 6.2], [-1.1, 2.3, 4.2], [-1.15, 2.1, 0.9], [-1.15, 2.2, 0.9], 46, 38);
  extras.push(() => rotulo(t, palabra('cartucho', 'último') - 0.08, 'ÚLTIMO CARTUCHO', 430, 88, '#ffe14d'));
});
// 8 · bulo 3: contaminan más
plano(L.humo.t0 - 0.1, (t, k) => {
  fiesta(0.45, 0.8, 0.35, t, 0.15);
  nube.pon(-1.5, 0.4, -0.7, 1, t, 1.5);
  cunado(t, { x: -0.5, z: 0.9, ry: -0.05, pose: { izq: [-1.15, 2.15, 0.35], der: [0.95, 2.35, 0.4], inclina: -0.06 }, cara: 'enfado' });
  cam(k, [0.2, 2.8, 9.8], [-0.2, 2.65, 8.8], [-0.5, 2.15, 0.5], undefined, 50, 49);
  extras.push(() => rotulo(t, L.humo.t0, 'BULO Nº 3', 380, 100, '#ff5252'));
});
// 9 · 73 % menos
plano(L.barras.t0 - 0.1, (t, k) => {
  fiesta(0.5, 0.85, 0.2, t, 0.2);
  conCarpeta(t, { ry: -0.2, cara: 'chulo', alto: 1.35 });
  cam(k, [1.5, 3.1, 8.4], [1.25, 3.0, 7.8], [1.3, 3.0, 0.2], undefined, 50, 49);
  extras.push(() => {
    const ini = palabra('barras', 'europa') - 0.2;
    const baja = ease((t - palabra('barras', 'setenta') + 0.3) / 0.9);
    panel(70, 280, 940, 700);
    texto('EMISIONES EN TODA SU VIDA', W / 2, 345, 56, '#9ff3ff', 1);
    texto('(Unión Europea · con la batería)', W / 2, 410, 40, '#cfd6e8', 1);
    const alto = 340, pie = 800;
    cx.fillStyle = '#8b8f9c';
    cx.fillRect(220, pie - alto * ease((t - ini) / 0.5), 230, alto * ease((t - ini) / 0.5));
    cx.fillStyle = '#35c96a';
    const h = alto * 0.27 * baja;
    cx.fillRect(630, pie - h, 230, h);
    texto('GASOLINA', 335, 845, 46, '#fff', 1);
    texto('ELÉCTRICO', 745, 845, 46, '#7dff9b', 1);
    if (baja > 0.97) texto(`−${Math.round(73 * baja)} %`, 745, pie - h - 80, 96, '#ffe14d', 1);
    texto('ICCT, julio de 2025 · media de coches eléctricos', W / 2, 930, 34, '#cfd6e8', 1);
    sello(t, L.barras.t0, 300, 1090, 0.6);
  });
});
// 10a · algo rarísimo
plano(L.callado.t0 - 0.12, (t, k) => {
  fiesta(0.6, 0.9, 0.4, t, 0.7);
  cunado(t, { cara: 'duda', pose: { izq: [-0.6, 1.0, 0.2], der: [0.55, 1.15, 0.5] } });
  conPinzas(t);
  listo(t, { cara: 'duda' });
  cam(k, [0.4, 2.8, 10.2], [0.0, 2.6, 9.0], [0, 1.8, 0], undefined, 50, 49);
});
// 10b · se queda callado
plano(palabra('callado', 'ramón') - 0.1, (t, k) => {
  fiesta(0.65, 1, 0.45, t, 0.85);
  cunado(t, { x: -1.15, z: 0.9, ry: 0.05, cara: 'duda', pose: { izq: [-0.6, 0.95, 0.15], der: [0.6, 0.95, 0.15] } });
  const parp = Math.sin(t * 5.1) > 0.93;
  if (parp) for (const o of ramon.ojos) o.pupila.scale.y = 0.1;
  cam(k, [-1.0, 2.35, 6.0], [-1.15, 2.3, 4.6], [-1.15, 2.1, 0.9], undefined, 44, 40);
  extras.push(() => {
    const s = palabra('callado', 'callado') - 0.1;
    for (let i = 0; i < 3; i++) { const e = salta((t - s - i * 0.22) / 0.25); if (e > 0) { cx.fillStyle = '#fff'; cx.strokeStyle = '#08080c'; cx.lineWidth = 12; cx.beginPath(); cx.arc(410 + i * 130, 400, 34 * e, 0, Math.PI * 2); cx.stroke(); cx.fill(); } }
    if (t > L.callado.t1) texto('cri… cri…', 800, 540, 66, '#c8ffb0', salta((t - L.callado.t1) / 0.3));
  });
});
// 11 · el truco: las dos líneas que se cruzan
plano(L.truco.t0 - 0.15, (t, k) => {
  fiesta(0.75, 1, 0.2, t, 0.3);
  cam(k, [0.6, 3.4, 11.5], [-0.4, 3.2, 10.6], [0, 2.2, -1], undefined, 50, 49);
  extras.push(() => {
    const fab = palabra('truco', 'fabricar') - 0.1;
    const con = palabra('truco', 'conduciendo') - 1.1;
    cx.fillStyle = 'rgba(5,8,22,.72)';
    cx.fillRect(0, 0, W, H);
    texto('EL TRUCO', W / 2, 330, 110, '#ffe14d', salta((t - L.truco.t0) / 0.3));
    panel(70, 430, 940, 720, 'rgba(18,26,56,.96)');
    const x0 = 160, y0 = 1010, an = 760;
    cx.strokeStyle = '#cfd6e8';
    cx.lineWidth = 6;
    cx.beginPath();
    cx.moveTo(x0, 500);
    cx.lineTo(x0, y0);
    cx.lineTo(x0 + an, y0);
    cx.stroke();
    texto('KILÓMETROS →', x0 + an - 160, y0 + 62, 38, '#cfd6e8', 1);
    texto('CO₂ ACUMULADO ↑', x0 + 190, 478, 36, '#cfd6e8', 1);
    const av = 0.04 + 0.1 * ease((t - fab) / 0.8) + 0.86 * ease((t - con + 0.5) / 1.5);
    const linea = (ini, fin, color) => {
      cx.strokeStyle = color;
      cx.lineWidth = 16;
      cx.lineCap = 'round';
      cx.beginPath();
      cx.moveTo(x0, y0 - ini);
      cx.lineTo(x0 + an * av, y0 - mix(ini, fin, av));
      cx.stroke();
    };
    linea(70, 470, '#a7abb8');
    linea(190, 290, '#3ddc76');
    texto('GASOLINA', 780, 510, 46, '#c4c8d4', ease((av - 0.7) / 0.2));
    texto('ELÉCTRICO', 780, 810, 46, '#7dff9b', ease((av - 0.7) / 0.2));
    if (t > fab) texto('▼ empieza más alto', 390, 690, 42, '#7dff9b', salta((t - fab) / 0.3));
    // cruce de las dos líneas: 70 + 400·v = 190 + 100·v  →  v = 0,4
    if (av > 0.4) {
      const px = x0 + an * 0.4, py = y0 - 230;
      cx.fillStyle = '#ffe14d';
      cx.beginPath();
      cx.arc(px, py, 22 + 6 * Math.sin(t * 9), 0, Math.PI * 2);
      cx.fill();
      texto('SE COMPENSA', px + 40, 590, 60, '#ffe14d', 1);
    }
    texto('Esquema ilustrativo', W / 2, 1115, 32, '#cfd6e8', 1);
  });
});
// 12a · Ramón paga las chuletas
function postre(t) {
  ambiente(0.7);
  ver(jar, mesa, coche.g);
  relleno.position.set(0, 2.9, 1.4);
  relleno.color.set(0xffb45e);
  relleno.intensity = 1.0 + 0.12 * Math.sin(t * 13);
  mesa.cuenta.visible = false;
}
plano(L.postre.t0 - 0.12, (t, k) => {
  postre(t);
  pon(ramon, -0.95, 0, -0.8, 0.35);
  pon(paco, 0.95, 0, -0.8, -0.35);
  ramon.pose({ izq: [-0.15, 1.75, 0.75], der: [0.5, 1.55, 0.75] });
  ramon.cara('triste');
  paco.pose({ der: [0.1, 1.45 + 0.35 * Math.abs(Math.sin(t * 6)), 0.65] });
  paco.cara('risa', 0.2);
  const p = mano(ramon, 1);
  mesa.cuenta.visible = true;
  mesa.cuenta.position.set(p[0] + 0.1, p[1] + 0.22, p[2] + 0.12);
  mesa.cuenta.rotation.set(-0.1, 0.12, -0.12);
  cam(k, [0.3, 3.1, 9.4], [-0.2, 2.8, 8.0], [0, 1.8, -0.2], [-0.25, 1.9, -0.3], 48, 45);
});
// 12b · en el postre
plano(palabra('postre', 'en') - 0.08, (t, k) => {
  postre(t);
  const e = ease(k * 1.4);
  pon(ramon, -0.95, 0, -0.7, 0.65);
  pon(paco, 0.9, 0, -0.8, -0.55);
  ramon.pose({ izq: [-0.3, 1.35, 0.7], der: [0.85, 1.45, 0.7], inclina: 0.12 + 0.2 * e, ladea: -0.22 * e });
  ramon.cara('duda');
  paco.pose({ izq: [-0.15, 1.45, 0.7] });
  paco.cara('feliz');
  cam(k, [0.1, 2.6, 8.0], [-0.1, 2.45, 7.0], [-0.05, 1.9, -0.4], undefined, 48, 45);
});
// 13 · el enlace
plano(L.enlace.t0 - 0.12, (t, k) => {
  postre(t);
  pon(ramon, -0.9, 0, -0.45, 0.18);
  ramon.pose({ izq: [-0.1, 1.55, 0.8], der: [0.35, 1.55, 0.8], inclina: 0.28, ladea: -0.12 });
  ramon.cara(t > L.enlace.t1 ? 'feliz' : 'triste', habla(ramon, t));
  cam(k, [-0.2, 2.45, 5.2], [-0.35, 2.4, 4.4], [-0.6, 2.05, -0.1], undefined, 42, 38);
});
// 14 · cierre: datos y fuentes
plano(datos.final - 0.05, (t, k) => {
  fiesta(0.75, 0.5, 0.3, t, 0.2);
  cam(k, [0.4, 3.4, 11.8], [-0.2, 3.3, 11.3], [0, 2.2, -1], undefined, 50, 50);
  extras.push(() => {
    const s = (d) => salta((t - datos.final - d) / 0.32);
    cx.fillStyle = 'rgba(5,8,22,.86)';
    cx.fillRect(0, 262, W, 1390);
    texto('3 BULOS, DESMONTADOS', W / 2, 345, 78, '#ffe14d', s(0));
    const bloque = (y, d, titulo, dato, nota, fuente) => {
      texto(titulo, W / 2, y, 50, '#ff7b7b', s(d));
      texto(dato, W / 2, y + 74, 58, '#fff', s(d + 0.05));
      texto(nota, W / 2, y + 136, 40, '#cfe0ff', 1);
      texto(fuente, W / 2, y + 188, 36, '#9ff3ff', 1);
    };
    bloque(465, 0.1, 'BATERÍA', '8 años de garantía', '160.000 o 192.000 km según versión · mín. 70 %', 'tesla.com · 85 % de media a 320.000 km (gran autonomía)');
    bloque(755, 0.2, 'INCENDIOS', '≈ 8 veces menos', 'Tesla frente a la media de EE. UU., 2012-2024', 'Informe de seguridad de Tesla (flota más nueva)');
    bloque(1045, 0.3, 'EMISIONES', '73 % menos', 'Eléctrico frente a gasolina en la UE, toda su vida', 'ICCT, julio de 2025 · theicct.org');
    texto('Fuentes enlazadas en la descripción', W / 2, 1380, 44, '#fff', s(0.4));
    texto('chollesla.es', W / 2, 1490, 108, '#ff5a5f', s(0.5));
    texto('Chollesla no es una web oficial de Tesla.', W / 2, 1595, 30, '#cfd6e8', 1);
  });
});

PLANOS.sort((a, b) => a.a - b.a);
window.PLANOS = PLANOS.map((p) => p.a);
window.DURACION = datos.dur;
window.FPS = FPS;

function reinicia() {
  paco.g.visible = ramon.g.visible = tenazas.visible = pila.visible = tacho.visible = dossier.visible = false;
  nube.visible = false;
  cocheP.abre(0);
  relleno.intensity = 0;
  relleno.color.set(0xffffff);
  extras = [];
}

window.fotograma = (n) => {
  const t = n / FPS;
  let i = PLANOS.length - 1;
  while (i > 0 && t < PLANOS[i].a) i--;
  const p = PLANOS[i], fin = PLANOS[i + 1] ? PLANOS[i + 1].a : datos.dur;
  const k = clamp((t - p.a) / (fin - p.a));
  reinicia();
  p.fn(t, k);
  // golpe de zoom en cada corte y temblor en los impactos
  if (i > 0) camara.fov *= 1 + 0.09 * (1 - ease((t - p.a) / 0.22));
  for (const [cuando, fuerza] of [[L.garantia.t0 + 0.15, 0.09], [palabra('bateria', 'basura') + 0.2, 0.08], [L.arden.t0, 0.1], [L.fuego.t0 + 0.2, 0.06], [L.barras.t0 + 0.2, 0.06]]) {
    const d = t - cuando;
    if (d > 0 && d < 0.4) {
      camara.position.x += Math.sin(t * 97) * fuerza * (1 - d / 0.4);
      camara.position.y += Math.cos(t * 83) * fuerza * (1 - d / 0.4);
    }
  }
  camara.updateProjectionMatrix();
  camara.updateMatrixWorld();
  brillo.strength = 0.42;
  compo.render();
  cx.drawImage(gl, 0, 0);
  for (const f of extras) f();
  if (t < datos.final) subtitulo(t);
  marca(cx, FUENTE);
};
window.foto = (n, calidad = 0.93) => {
  window.fotograma(n);
  return salida.toDataURL('image/jpeg', calidad).slice(23);
};
window.LISTO = true;
