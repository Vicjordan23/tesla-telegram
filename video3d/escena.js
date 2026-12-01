// Montaje: planos, cámara, luces, acción y rótulos. window.fotograma(n) es determinista.
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { Muneco } from './personaje.js';
import { marca } from './marca.js';
import * as D from './decorado.js';
import * as N from './decorado4.js';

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

// ---------- luces (siempre las mismas; cada plano las ajusta) ----------
const hemi = new THREE.HemisphereLight(0xffffff, 0x556644, 1);
const sol = new THREE.DirectionalLight(0xffffff, 2);
sol.castShadow = true;
sol.shadow.mapSize.set(2048, 2048);
Object.assign(sol.shadow.camera, { left: -14, right: 14, top: 14, bottom: -14, far: 80 });
sol.shadow.bias = -0.0006;
sol.shadow.normalBias = 0.03;
const relleno = new THREE.PointLight(0xffffff, 0, 11, 1);
escena.add(hemi, sol, sol.target, relleno);

// ---------- escenarios ----------
const sala = N.salon();
const mesa = N.mesaNavidad();
const exterior = N.nevada();
const urbe = N.ciudad();
const micro = N.microondas();
const ciervo = N.reno();
const cubito = N.hielo();
const gamba = N.langostinoSuelto(), dulce = N.polvoron();
const cocheP = D.coche(0xd6303f), cocheR = D.coche(0x2f62c9), cocheM = D.coche(0xd6303f);
micro.plato.add(cocheM.g);
cocheM.g.scale.setScalar(0.56);
cocheM.g.position.y = 0.04;
escena.add(sala, mesa, exterior, urbe, micro, ciervo, cubito, gamba, dulce, cocheP.g, cocheR.g);
const paco = new Muneco({ cuerpo: 0x1fb6a6, gorro: 0xffc43d });
const ramon = new Muneco({ cuerpo: 0xf47b20, gorro: 0x33384a, bigote: true, ancho: 1.22 });
escena.add(paco.g, ramon.g);

function ver(...cosas) {
  for (const o of [sala, mesa, exterior, urbe, micro, ciervo, cocheP.g, cocheR.g]) o.visible = false;
  for (const o of cosas) o.visible = true;
}

// ---------- utilidades ----------
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const ease = (v) => { v = clamp(v); return v * v * (3 - 2 * v); };
const salta = (v) => { v = clamp(v); const c = 1.9; return 1 + (c + 1) * (v - 1) ** 3 + c * (v - 1) ** 2; };
const mix = (a, b, k) => a + (b - a) * k;
const v3 = (a, b, k) => [mix(a[0], b[0], k), mix(a[1], b[1], k), mix(a[2], b[2], k)];
const palabra = (id, trozo) => (L[id].palabras.find((p) => p.w.toLowerCase().includes(trozo)) || L[id].palabras[0]).t;
// n-ésima aparición (0 = primera) de una palabra exacta dentro de una frase
const palabraN = (id, w, n) => {
  const c = L[id].palabras.filter((p) => p.w.toLowerCase() === w);
  return (c[n] || c[0] || L[id].palabras[0]).t;
};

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
function agarra(objeto, m, i, dx = 0, dy = 0.1, dz = 0.12) {
  const p = mano(m, i);
  objeto.visible = true;
  objeto.position.set(p[0] + dx, p[1] + dy, p[2] + dz);
}
function mira(pos, hacia, fov = 50) {
  camara.position.set(...pos);
  camara.fov = fov;
  camara.lookAt(...hacia);
}
function cam(k, de, a, miraDe, miraA = miraDe, fov = 50, fovA = fov) {
  const e = ease(k);
  mira(v3(de, a, e), v3(miraDe, miraA, e), mix(fov, fovA, e));
}

// ---------- ambientes ----------
function cieloDe(arriba, abajo) {
  cieloU.arriba.value.setHex(arriba);
  cieloU.abajo.value.setHex(abajo);
}
function iluminar(h1, h2, ih, cs, is, pos = [4, 10, 9]) {
  hemi.color.setHex(h1);
  hemi.groundColor.setHex(h2);
  hemi.intensity = ih;
  sol.color.setHex(cs);
  sol.intensity = is;
  sol.position.set(...pos);
  sol.target.position.set(0, 0, 0);
}
// salón: on = 1 con luz, 0 apagón
function cena(t, on = 1, conMesa = true) {
  cieloDe(0x1a1024, 0x2a1830);
  ver(sala, ...(conMesa ? [mesa] : []));
  sala.pinta(t, on);
  mesa.vela(t);
  mesa.position.set(0, 0, 0.35);
  if (on > 0.5) iluminar(0xfff0dc, 0x6a3a30, 1.25, 0xffe2bc, 1.7);
  else iluminar(0x7d93d8, 0x1a1c30, 0.75, 0x93aaff, 0.75, [-5, 9, 8]);
  relleno.position.set(0.9, 2.6, 1.2);
  relleno.color.setHex(0xffaa52);
  relleno.intensity = on > 0.5 ? 0.9 : 1.15 + 0.15 * Math.sin(t * 13);
}
function invierno(t) {
  cieloDe(0x08122e, 0x3a5288);
  ver(exterior);
  exterior.pon(t);
  iluminar(0xb9ccff, 0x4a5680, 0.95, 0xcfdcff, 1.05, [-6, 11, 8]);
}
function atasco(t) {
  invierno(t);
  cocheP.g.visible = cocheR.g.visible = true;
  cocheP.g.position.set(-2.7, 0, -4.6);
  cocheP.g.rotation.set(0, 0.35, 0);
  cocheR.g.position.set(2.8, 0, -6.4);
  cocheR.g.rotation.set(0, -0.35, 0);
  relleno.position.set(0.4, 2.9, 2.6);
  relleno.color.setHex(0xffd2a0);
  relleno.intensity = 1.25;
  hemi.color.setHex(0xeee6e4);
}
function noche(t, f) {
  cieloDe(0x070b22, 0x263566);
  ver(urbe);
  urbe.apaga(f);
  iluminar(0xaebfff, 0x2a2c48, 1.0 - 0.25 * f, 0xdfe6ff, 1.2 - 0.4 * f);
  relleno.position.set(0, 2.5, 2.2);
  relleno.color.setHex(0xffc070);
  relleno.intensity = 0.8 * (1 - f) + 0.25;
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

function panel(x, y, w, h, color = 'rgba(8,12,30,.88)', r = 38) {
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
  cx.roundRect(-190, -72, 380, 144, 70);
  cx.stroke();
  cx.fill();
  cx.beginPath();
  cx.moveTo(-30, 66);
  cx.lineTo(0, 128);
  cx.lineTo(34, 66);
  cx.fill();
  cx.fillStyle = '#10121c';
  cx.font = `900 50px ${FUENTE}`;
  cx.textAlign = 'center';
  cx.textBaseline = 'middle';
  cx.fillText(txt, 0, 4, 340);
  cx.restore();
}

function cunado(t, extra = {}) {
  pon(ramon, extra.x ?? -1.15, 0, extra.z ?? -0.8, extra.ry ?? 0.28);
  ramon.pose(extra.pose ?? { izq: [-0.8, 1.35, 0.5], der: [0.5, 1.75, 0.75] });
  ramon.cara(extra.cara ?? 'chulo', habla(ramon, t));
}
function listo(t, extra = {}) {
  pon(paco, extra.x ?? 1.25, 0, extra.z ?? -0.8, extra.ry ?? -0.3);
  paco.pose(extra.pose ?? { izq: [-0.55, 1.35, 0.65], der: [0.55, 1.35, 0.65] });
  paco.cara(extra.cara ?? 'feliz', habla(paco, t));
}
// Paco explicando: señala hacia arriba, bajo el panel de datos
function explica(t, cara = 'chulo') {
  const m = Math.sin(t * 5) * 0.07;
  listo(t, { x: 1.25, z: 0.2, ry: -0.25, cara, pose: { izq: [-0.5, 1.15, 0.45], der: [0.7, 2.55 + m, 0.35] } });
}
const CAM_DATOS = [[1.5, 3.1, 8.4], [1.25, 3.0, 7.8], [1.3, 3.0, 0.2]];
const camDatos = (k) => cam(k, CAM_DATOS[0], CAM_DATOS[1], CAM_DATOS[2], CAM_DATOS[2], 50, 49);

// 1 · llega con tres bulos y ningún regalo
plano(0, (t, k) => {
  cena(t, 1, false);
  const m = Math.sin(t * 11);
  const anda = ease(t / 1.4);
  cunado(t, { x: -0.1, z: mix(-1.6, 0.4, anda), ry: 0.04, cara: 'risa', pose: { izq: [-1.0, 1.8 + 0.18 * m, 0.45], der: [1.0, 1.8 - 0.18 * m, 0.45], inclina: -0.05, paso: t < 1.4 ? t * 11 : 0 } });
  cam(k, [0.5, 2.7, 7.4], [0.1, 2.5, 6.7], [-0.1, 2.4, 0], [-0.1, 2.35, 0.2], 50, 50);
  extras.push(() => {
    const ini = palabra('gancho', 'tres') - 0.15;
    const g = (d) => 1.3 * salta((t - ini - d) / 0.25);
    globo(285, 470, '¡NIEVE!', g(0));
    globo(795, 640, '¡APAGÓN!', g(0.25));
    globo(720, 340, '¡MICROONDAS!', g(0.5));
  });
});
plano(palabra('gancho', 'ningún') - 0.12, (t, k) => {
  cena(t, 1, false);
  cunado(t, { x: -0.1, z: 0.4, ry: 0.05, cara: 'chulo', pose: { izq: [-1.15, 1.55, 0.5], der: [1.15, 1.55, 0.5], ladea: 0.1 } });
  cam(k, [-0.1, 2.5, 6.3], [-0.1, 2.4, 5.6], [-0.1, 2.15, 0.4], undefined, 48, 46);
  extras.push(() => rotulo(t, palabra('gancho', 'ningún'), '0 REGALOS 🎁', 440, 122, '#ffe14d'));
});
// 2 · antes de los langostinos
plano(L.langostinos.t0 - 0.1, (t, k) => {
  cena(t);
  cunado(t, { cara: 'risa' });
  agarra(gamba, ramon, 1);
  listo(t, { cara: 'duda' });
  cam(k, [0.8, 3.5, 10.4], [0.2, 3.1, 9.2], [0, 1.95, -0.4], undefined, 50, 49);
  extras.push(() => rotulo(t, palabra('langostinos', 'soltado') - 0.1, 'BULO Nº 1…', 430, 108, '#ff5252'));
});
// 3a · yo no digo nada, pero…
plano(L.atasco.t0 - 0.12, (t, k) => {
  cena(t);
  const e = ease(k);
  cunado(t, { x: -0.85, z: -0.7, ry: 0.15, cara: 'chulo', pose: { izq: [-0.7, 1.3, 0.55], der: [0.8, 1.75, 0.7], inclina: 0.08 + 0.1 * e } });
  agarra(gamba, ramon, 1);
  cam(k, [-0.5, 2.9, 6.4], [-0.75, 2.7, 4.7], [-0.85, 2.4, -0.7], undefined, 46, 40);
});
// 3b · nevada y atasco: Paco acaba hecho un cubito
plano(palabra('atasco', 'te') - 0.1, (t, k) => {
  atasco(t);
  const f = palabra('atasco', 'congelas') - 0.1;
  const helado = t > f;
  listo(t, { x: 0.15, z: 0.2, ry: -0.05, cara: helado ? 'cegado' : 'sorpresa', pose: { izq: [-0.15, 1.55, 0.6], der: [0.2, 1.45, 0.62], ladea: Math.sin(t * 40) * 0.025 } });
  if (helado) {
    cubito.visible = true;
    cubito.position.set(0.15, 0, 0.2);
    cubito.scale.setScalar(0.6 + 0.4 * salta((t - f) / 0.3));
  }
  cam(k, [0.9, 3.3, 10.4], [0.35, 2.9, 8.6], [0.1, 2.05, 0], undefined, 50, 48);
  extras.push(() => {
    rotulo(t, L.atasco.t0 + 1.0, 'ATASCO + NEVADA', 400, 90, '#9ff3ff');
    rotulo(t, f, '−10 °C 🥶', 540, 140, '#fff');
  });
});
// 4a · lo que gasta la calefacción
plano(L.calor.t0 - 0.1, (t, k) => {
  atasco(t);
  explica(t);
  camDatos(k);
  extras.push(() => {
    const horas = palabra('calor', 'doce') - 0.15;
    const kwh = palabra('calor', 'veinte') - 0.3;
    panel(70, 280, 940, 690);
    texto('PARADO EN UN ATASCO', W / 2, 345, 62, '#9ff3ff', 1);
    texto('con calefacción, a −10 °C', W / 2, 415, 44, '#cfd6e8', 1);
    if (t <= horas) texto('❄️ 🚗 ❄️', W / 2, 640, 150, '#fff', 1 + 0.06 * Math.sin(t * 6));
    if (t > horas) {
      const h = Math.round(12 * ease((t - horas) / 1.1));
      texto(`${h} HORAS`, W / 2, 545, 140, '#fff', salta((t - horas) / 0.3));
    }
    if (t > kwh) texto('18–24 kWh', W / 2, 720, 150, '#7dff9b', salta((t - kwh) / 0.3));
    texto('Dato del ADAC, club del automóvil alemán (2023)', W / 2, 900, 34, '#cfd6e8', 1);
    sello(t, L.calor.t0 + 0.05, 820, 1070, 0.6);
  });
});
// 4b · menos de media batería
plano(palabra('calor', 'menos') - 0.1, (t, k) => {
  atasco(t);
  explica(t, 'feliz');
  camDatos(k);
  extras.push(() => {
    const m = palabra('calor', 'menos') - 0.05;
    const gasto = 0.4 * ease((t - m) / 1.0);
    panel(70, 280, 940, 690);
    texto('EN UNA BATERÍA DE 60 kWh', W / 2, 345, 56, '#9ff3ff', 1);
    cx.strokeStyle = '#fff';
    cx.lineWidth = 14;
    cx.beginPath();
    cx.roundRect(190, 430, 660, 240, 34);
    cx.stroke();
    cx.fillStyle = '#fff';
    cx.fillRect(862, 505, 30, 90);
    cx.fillStyle = '#35c96a';
    cx.beginPath();
    cx.roundRect(210, 450, 620 * (1 - gasto), 200, 20);
    cx.fill();
    texto(`${Math.round(100 - gasto * 100)} %`, 520, 553, 130);
    texto('SOBRA MÁS DE LA MITAD', W / 2, 750, 60, '#ffe14d', salta((t - m - 0.8) / 0.3));
    texto('Ejemplo gastando 24 kWh y saliendo llena', W / 2, 835, 38, '#cfd6e8', 1);
    rotulo(t, palabra('calor', 'reserva') - 0.5, '⚠️ NO SALGAS EN RESERVA', 915, 50, '#ffb45e');
  });
});
// 5 · apagón en toda España
plano(L.apagon.t0 - 0.12, (t, k) => {
  const f = ease((t - palabra('apagon', 'luz') + 0.15) / 0.9);
  noche(t, f);
  cunado(t, { x: -0.15, z: 0.5, ry: 0.03, cara: f > 0.4 ? 'sorpresa' : 'enfado', pose: { izq: [-1.1, 2.4, 0.35], der: [1.05, 2.5, 0.35], inclina: -0.1 } });
  cam(k, [0.4, 2.7, 9.2], [-0.1, 2.8, 8.0], [-0.1, 2.5, 0], undefined, 52, 50);
  extras.push(() => {
    rotulo(t, L.apagon.t0, 'BULO Nº 2', 380, 100, '#ff5252');
    rotulo(t, palabra('apagon', 'toda') - 0.1, '¡SE VA LA LUZ! 💡', 520, 90, '#ffe14d');
  });
});
// 6 · un uno por ciento por cada millón
plano(L.red.t0 - 0.1, (t, k) => {
  noche(t, 0);
  explica(t);
  camDatos(k);
  extras.push(() => {
    const millon = palabra('red', 'millón') - 0.2;
    const uno = palabra('red', 'uno') - 0.25;
    const sube = ease((t - uno) / 0.5);
    panel(70, 280, 940, 690);
    texto('CONSUMO ELÉCTRICO DE ESPAÑA', W / 2, 345, 54, '#9ff3ff', 1);
    rotulo(t, millon, 'con 1 millón más de eléctricos', 425, 46, '#fff');
    cx.fillStyle = '#6d7690';
    cx.fillRect(130, 500, 800, 120);
    cx.fillStyle = '#35c96a';
    cx.fillRect(930, 500, 8 * sube, 120);
    texto('LO DE SIEMPRE', 530, 562, 58, '#fff', 1);
    if (t > uno) texto('≈ +1 %', W / 2, 745, 180, '#7dff9b', salta((t - uno) / 0.3));
    texto('Estimación de Red Eléctrica (2018)', W / 2, 900, 38, '#cfd6e8', 1);
    sello(t, L.red.t0 + 0.05, 820, 1070, 0.6);
  });
});
// 7 · artillería pesada
plano(L.artilleria.t0 - 0.12, (t, k) => {
  cena(t);
  cunado(t, { x: -0.7, z: -0.65, ry: 0.1, cara: 'enfado', pose: { izq: [-0.5, 1.6, 0.75], der: [0.45, 1.6, 0.75], inclina: 0.18 } });
  cam(k, [-0.3, 2.6, 6.6], [-0.65, 2.55, 4.2], [-0.7, 2.35, -0.6], undefined, 46, 38);
  extras.push(() => rotulo(t, palabra('artilleria', 'artillería') - 0.08, 'ARTILLERÍA DE CUÑADO', 430, 76, '#ffe14d'));
});
// 8 · microondas con ruedas
function enMicro(t) {
  cieloDe(0x1b0f33, 0x5a2c52);
  ver(micro, sala);
  sala.pinta(t, 1);
  micro.position.set(0.25, 0.9, -2.0);
  micro.plato.rotation.y = t * 2.2;
  iluminar(0xfff0dc, 0x5a3040, 1.1, 0xffe2bc, 1.5);
  relleno.position.set(-0.2, 2.9, -1.0);
  relleno.color.setHex(0xffc23d);
  relleno.intensity = 1.1 + 0.4 * Math.sin(t * 20);
}
plano(L.micro.t0 - 0.1, (t, k) => {
  enMicro(t);
  cunado(t, { x: -1.25, z: 1.1, ry: 0.4, cara: 'risa', pose: { izq: [-0.7, 1.2, 0.4], der: [0.95, 2.45, -0.1], inclina: -0.05 } });
  cam(k, [0.5, 3.3, 10.6], [0.1, 3.0, 9.4], [0, 2.4, -1], undefined, 50, 49);
  extras.push(() => rotulo(t, L.micro.t0, 'BULO Nº 3', 380, 100, '#ff5252'));
});
plano(palabra('micro', 'me') - 0.08, (t, k) => {
  enMicro(t);
  cunado(t, { x: -1.2, z: 1.0, ry: 0.25, cara: 'chulo', pose: { izq: [-0.6, 1.2, 0.4], der: [0.35, 2.35, 0.7], inclina: 0.1 } });
  cam(k, [-0.2, 2.7, 6.5], [-0.4, 2.6, 5.6], [-0.5, 2.35, 0.8], undefined, 47, 45);
  extras.push(() => rotulo(t, palabra('micro', 'uno') - 0.15, '«UNO QUE ENTIENDE» 🤓', 430, 72, '#ffe14d'));
});
// 9 · once eléctricos medidos
plano(L.campos.t0 - 0.1, (t, k) => {
  cena(t, 1, false);
  explica(t);
  camDatos(k);
  extras.push(() => {
    const once = palabra('campos', 'once') - 0.2;
    const todos = palabra('campos', 'todos') - 0.1;
    panel(70, 280, 940, 690);
    texto('CAMPOS MAGNÉTICOS', W / 2, 345, 62, '#9ff3ff', 1);
    texto('Medición oficial en Alemania', W / 2, 415, 44, '#cfd6e8', 1);
    if (t <= once) texto('🧲 🔍 🚗', W / 2, 610, 150, '#fff', 1 + 0.06 * Math.sin(t * 6));
    for (let i = 0; i < 11; i++) {
      const s = salta((t - once - i * 0.07) / 0.22);
      if (s <= 0) continue;
      const x = i < 6 ? 215 + i * 130 : 280 + (i - 6) * 130, y = i < 6 ? 530 : 665;
      texto('🚗', x, y, 76, '#fff', s);
      if (t > todos + i * 0.07) texto('✓', x + 40, y + 30, 70, '#3ddc76', salta((t - todos - i * 0.07) / 0.22));
    }
    rotulo(t, todos, '11 DE 11, DENTRO', 800, 78, '#7dff9b');
    rotulo(t, todos, 'de las recomendaciones · BfS, 2025', 890, 40, '#fff');
    sello(t, L.campos.t0 + 0.05, 820, 1070, 0.6);
  });
});
// 10 · salta la luz de casa
plano(L.salta.t0 - 0.12, (t, k) => {
  const fuera = palabra('salta', 'luz') - 0.1;
  const apagado = t > fuera;
  cena(t, apagado ? 0 : 1);
  cunado(t, { cara: apagado ? 'sorpresa' : 'chulo', pose: apagado ? { izq: [-1.0, 2.3, 0.4], der: [0.9, 2.4, 0.5], inclina: -0.12 } : undefined });
  listo(t, { cara: apagado ? 'sorpresa' : 'feliz' });
  cam(k, [0.4, 3.4, 10.4], [0.0, 3.1, 9.2], [0, 1.95, -0.4], undefined, 50, 49);
  extras.push(() => rotulo(t, fuera, '¡CLAC! 🔌', 430, 140, '#ffe14d'));
});
// 11a · no era el coche
plano(L.reno.t0 - 0.12, (t, k) => {
  invierno(t);
  cocheP.g.visible = true;
  cocheP.g.position.set(0.1, 0, -1.6);
  cocheP.g.rotation.set(0, -0.35, 0);
  cam(k, [0.8, 3.4, 9.4], [0.3, 3.0, 8.0], [0, 1.2, -1.2], undefined, 50, 48);
  extras.push(() => rotulo(t, L.reno.t0 - 0.1, 'EL COCHE, INOCENTE 😇', 430, 72, '#7dff9b'));
});
// 11b · era el reno
plano(palabraN('reno', 'era', 1) - 0.12, (t, k) => {
  invierno(t);
  ciervo.visible = true;
  ciervo.position.set(0.55, 0, -2.4);
  ciervo.rotation.set(0, -0.1 + Math.sin(t * 2.4) * 0.05, Math.sin(t * 3.1) * 0.025);
  ciervo.pinta(t, 1);
  cunado(t, { x: -1.15, z: 0.5, ry: 0.45, cara: 'duda', pose: { izq: [-0.5, 1.0, 0.2], der: [0.75, 2.2, -0.1] } });
  relleno.position.set(0.4, 3.0, 0.4);
  relleno.color.setHex(0xffc060);
  relleno.intensity = 1.3 + 0.3 * Math.sin(t * 9);
  cam(k, [0.1, 2.0, 8.2], [0.2, 3.6, 11.6], [0.2, 2.8, -1.2], [0, 2.7, -1.4], 50, 50);
  extras.push(() => {
    const d = palabra('reno', 'diez') - 0.2;
    if (t > d) {
      const n = Math.round(10000 * ease((t - d) / 1.0));
      texto(n.toLocaleString('de-DE'), W / 2, 380, 150, '#ffe14d', salta((t - d) / 0.3));
      texto('LUCES', W / 2, 510, 90, '#fff', salta((t - d - 0.1) / 0.3));
    }
  });
});
// 12a · Ramón se calla
plano(L.polvorones.t0 - 0.12, (t, k) => {
  cena(t);
  cunado(t, { x: -0.95, ry: 0.35, cara: 'triste', pose: { izq: [-0.6, 1.3, 0.6], der: [0.45, 1.7, 0.75] } });
  agarra(dulce, ramon, 1);
  listo(t, { x: 0.95, ry: -0.35, cara: 'risa', pose: { izq: [-0.35, 1.85, 0.65], der: [0.55, 1.35, 0.65] } });
  cam(k, [0.3, 3.2, 9.4], [-0.15, 2.95, 8.0], [0, 1.95, -0.4], [-0.2, 2.0, -0.5], 48, 45);
});
// 12b · con los polvorones preguntó, bajito
plano(palabra('polvorones', 'con') - 0.08, (t, k) => {
  cena(t);
  const e = ease(k * 1.4);
  cunado(t, { x: -0.95, z: -0.7, ry: 0.65, cara: 'duda', pose: { izq: [-0.3, 1.35, 0.7], der: [0.85, 1.55, 0.7], inclina: 0.12 + 0.18 * e, ladea: -0.22 * e } });
  agarra(dulce, ramon, 1);
  listo(t, { x: 0.9, ry: -0.55, cara: 'feliz' });
  cam(k, [0.1, 2.9, 8.2], [-0.1, 2.7, 7.2], [-0.05, 2.05, -0.5], undefined, 48, 45);
});
// 13 · el enlace
plano(L.enlace.t0 - 0.12, (t, k) => {
  cena(t);
  cunado(t, { x: -0.9, z: -0.55, ry: 0.18, cara: t > L.enlace.t1 ? 'feliz' : 'triste', pose: { izq: [-0.15, 1.55, 0.8], der: [0.35, 1.55, 0.8], inclina: 0.25, ladea: -0.12 } });
  agarra(dulce, ramon, 1);
  cam(k, [-0.3, 2.75, 5.6], [-0.5, 2.65, 4.6], [-0.7, 2.25, -0.55], undefined, 42, 38);
});
// 14 · cierre: datos y fuentes
plano(datos.final - 0.05, (t, k) => {
  cena(t, 1, false);
  cam(k, [0.4, 3.4, 11.8], [-0.2, 3.3, 11.3], [0, 2.4, -1], undefined, 50, 50);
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
    bloque(465, 0.1, 'ATASCO CON NIEVE', '12 h = 18–24 kWh', 'Calefacción a −10 °C, saliendo con batería suficiente', 'ADAC (Alemania), 2023');
    bloque(755, 0.2, 'APAGÓN', '≈ +1 % de consumo', 'Por cada millón de coches eléctricos en España', 'Estimación de Red Eléctrica, 2018');
    bloque(1045, 0.3, '«MICROONDAS»', 'Dentro de lo recomendado', 'Campos magnéticos, coches de 2019-2021', 'BfS (Alemania), 2025');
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
  paco.g.visible = ramon.g.visible = cubito.visible = gamba.visible = dulce.visible = false;
  cocheP.abre(0);
  cocheR.abre(0);
  cocheM.abre(0);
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
  for (const [cuando, fuerza] of [[L.calor.t0 + 0.25, 0.08], [palabra('atasco', 'congelas'), 0.08], [L.red.t0 + 0.25, 0.07], [L.campos.t0 + 0.25, 0.07], [palabra('salta', 'luz'), 0.12]]) {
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
