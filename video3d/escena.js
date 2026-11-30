// Montaje: planos, cámara, luces, acción y rótulos. window.fotograma(n) es determinista.
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { Muneco, toon } from './personaje.js';
import { marca } from './marca.js';
import * as D from './decorado.js';
import * as E from './decorado2.js';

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
const calle = D.calle();
const cena = D.restaurante();
cena.g.position.set(-80, 0, 0);
const cab = E.cabina();
const carre = E.carretera();
const prado = E.prado();
const demo = E.demo();
escena.add(calle.g, cena.g, cab.g, carre.g, prado.g, demo.g);

const cocheP = D.coche(0xd6303f), cocheR = D.coche(0x2f62c9);
escena.add(cocheP.g, cocheR.g);
const paco = new Muneco({ cuerpo: 0x1fb6a6, gorro: 0xffc43d });
const ramon = new Muneco({ cuerpo: 0xf47b20, gorro: 0x33384a, bigote: true, ancho: 1.22 });
escena.add(paco.g, ramon.g);
const prot = E.cristal();
const bulto = E.cajaGigante();
escena.add(prot, bulto);
const astro = new THREE.Mesh(new THREE.SphereGeometry(0.5, 32, 20), new THREE.MeshBasicMaterial({ color: new THREE.Color(2.3, 1.6, 0.55) }));
const haz = new THREE.Mesh(
  new THREE.CylinderGeometry(0.35, 1.0, 1, 32, 1, true),
  new THREE.MeshBasicMaterial({ color: 0xffdf90, transparent: true, opacity: 0.22, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide }),
);
escena.add(astro, haz);

function ver(...cosas) {
  for (const o of [calle.g, cena.g, cab.g, carre.g, prado.g, demo.g, cocheP.g, cocheR.g]) o.visible = false;
  for (const o of cosas) o.visible = true;
}
function calleCon() {
  ambiente(0.15);
  ver(calle.g, cocheP.g, cocheR.g);
  cocheP.g.position.set(0, 0, 0);
  cocheR.g.position.set(-9, 0, 0);
}
// habitáculo: vista 'atras' (se ve la pantalla) o 'delante' (se ven las caras)
function dentro(vista, n = 0.12) {
  ambiente(n);
  ver(cab.g);
  cab.frente.visible = vista === 'atras';
  cab.fondo.visible = vista !== 'atras';
  hemi.intensity = 1.25 - n * 0.7;
  sol.position.set(-7, 8, vista === 'atras' ? 6 : -8);
  sol.target.position.set(0, 1, 0);
  sol.intensity = 1.7 - n * 1.1;
}
function ruta(n, d) {
  ambiente(n);
  ver(carre.g, cocheP.g, cocheR.g);
  carre.mueve(d);
  carre.desvio.visible = false;
  sol.target.position.set(0, 0, 0);
}
// conductor sentado
function sienta(m, x, ry, z = 0.35) {
  pon(m, x, -0.42, z, ry);
}
// punto del mundo en coordenadas del muñeco (para llevar la mano hasta un objeto)
function local(m, p) {
  m.g.updateMatrixWorld(true);
  return m.g.worldToLocal(new THREE.Vector3(...p)).toArray();
}
function ponProtector(x, y, z, esc = 1, rx = 0, ry = 0, rz = 0) {
  prot.visible = true;
  prot.position.set(x, y, z);
  prot.scale.setScalar(esc);
  prot.rotation.set(rx, ry, rz);
}
function ponCaja(x, y, z, esc = 1, rz = 0) {
  bulto.visible = true;
  bulto.position.set(x, y, z);
  bulto.scale.setScalar(esc);
  bulto.rotation.set(0, 0, rz);
}
function ponSol(de, a, fuerza) {
  astro.visible = haz.visible = fuerza > 0.01;
  astro.position.set(...de);
  astro.scale.setScalar(0.4 + 0.6 * fuerza);
  const p = new THREE.Vector3(...de), q = new THREE.Vector3(...a);
  const d = q.clone().sub(p);
  haz.position.copy(p).addScaledVector(d, 0.5);
  haz.scale.set(1, d.length(), 1);
  haz.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.normalize().negate());
  haz.material.opacity = 0.2 * fuerza;
}
const PY = E.PANT.y, PZ = E.PANT.z;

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
  hemi.color.copy(C(0xdcecff)).lerp(C(0x5c74c0), n);
  hemi.groundColor.copy(C(0x6b7a4a)).lerp(C(0x101525), n);
  hemi.intensity = mix(1.35, 0.42, n);
  sol.color.copy(C(0xffe0b0)).lerp(C(0x8ea8ff), n);
  sol.intensity = mix(2.1, 0.3, n);
  sol.position.set(mix(9, -8, n), mix(11, 13, n), 9);
  sol.target.position.set(-3, 0, 0);
  estrellas.material.opacity = ease(n * 1.4 - 0.4);
  luna.position.set(-26, mix(8, 40, ease(n)), -95);
  luna.visible = n > 0.55;
  for (const v of calle.ventanas) v.material.color.copy(C(0x35506b)).lerp(C(0xffd36b), ease(n * 2 - 0.6));
  for (const nube of calle.nubes.children) for (const b of nube.children) b.material.color.copy(C(0xfff3e6)).lerp(C(0x1b2749), n);
}
function interior(color, fondo, x, z = 0, fuerza = 1.5) {
  cieloU.arriba.value.set(fondo);
  cieloU.abajo.value.set(fondo);
  hemi.color.set(color);
  hemi.groundColor.set(0x443322);
  hemi.intensity = fuerza;
  sol.color.set(color);
  sol.intensity = 1.2;
  sol.position.set(x + 6, 11, z + 8);
  sol.target.position.set(x, 0, z);
  estrellas.material.opacity = 0;
  luna.visible = false;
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

// 1 · gancho: un cristal encima de la pantalla
const CLAC = 1.25;
plano(0, (t) => {
  dentro('atras');
  cab.pinta({ huellas: 0.35, reflejo: 0.22, t });
  const e = ease(t / CLAC);
  const x = mix(0.35, 0, e), y = mix(1.55, PY, e), z = mix(1.5, PZ + 0.035, e);
  ponProtector(x, y, z, 1, mix(-0.35, 0, e), mix(0.4, 0, e), mix(0.14, 0, e));
  sienta(paco, -1.25, 0.75, 0.95);
  paco.pose({ izq: [-0.5, 1.2, 0.35], der: local(paco, [x - 1.17, y - 0.3, z]) });
  paco.cara('chulo');
  mira(v3([0.9, 2.75, 6.2], [0.0, 2.2, 5.5], ease(t / 2)), [-0.6, 1.75, -0.4], mix(54, 50, ease(t / 2)));
  extras.push(() => {
    const d = t - CLAC;
    if (d < 0 || d > 0.8) return;
    const [a, b] = proyecta([0, PY, PZ]);
    if (d < 0.25) { cx.fillStyle = `rgba(220,250,255,${0.55 * (1 - d / 0.25)})`; cx.fillRect(0, 0, W, H); }
    texto('¡CLAC!', a, b - 470, 120, '#9ff3ff', salta(d / 0.3));
  });
});
plano(palabra('gancho', 'para') - 0.12, (t, k) => {
  dentro('delante');
  sienta(paco, -0.1, Math.PI);
  paco.pose({ der: [0.55, 2.0, 0.55], izq: [-0.55, 1.15, 0.4], ladea: 0.08 });
  paco.cara('chulo');
  cam(k, [0.7, 2.25, -4.4], [0.35, 2.15, -3.5], [-0.1, 1.55, 0.35], undefined, 44, 40);
  extras.push(() => texto('¿¿PARA VER MEJOR??', W / 2, 390, 82, '#ffe14d', salta(k * 3)));
});
// 2 · Ramón se atraganta
plano(L.risa.t0 - 0.05, (t, k) => {
  calleCon();
  const s = Math.abs(Math.sin(t * 13));
  pon(ramon, -4.5, s * 0.07, 2.4, 0.1);
  ramon.pose({ izq: [-0.2, 1.3, 0.55], der: [0.9, 1.75 + s * 0.15, 0.7], inclina: -0.12 + s * 0.2, agacha: 0.15 });
  ramon.cara('risa', s);
  cam(k, [-4.9, 2.4, 6.9], [-4.6, 2.35, 5.6], [-4.45, 2.0, 2.4], undefined, 46, 40);
  extras.push(() => {
    texto('JA', 215, 520 - s * 30, 110, '#ffe14d', salta(k * 3));
    texto('JA JA', 820, 720 + s * 26, 96, '#ffe14d', salta(k * 3 - 0.8));
  });
});
// 3a · salen de viaje
plano(L.viaje.t0 - 0.1, (t, k) => {
  ruta(0.18, t * 13);
  cocheP.g.position.set(-2.35, Math.abs(Math.sin(t * 17)) * 0.035, 0.6 - k * 0.3);
  cocheR.g.position.set(2.35, Math.abs(Math.sin(t * 15 + 1)) * 0.035, -1.6 + k * 1.2);
  cam(k, [-1.5, 6.4, 15.5], [0.6, 5.2, 13.6], [0, 1.2, -1.6], undefined, 52, 50);
  extras.push(() => texto('¡DE VIAJE!', W / 2, 430, 120, '#ffe14d', salta(k * 3)));
});
// 3b · el sol entra de lado
plano(palabra('viaje', 'el') - 0.1, (t, k) => {
  dentro('atras');
  const s = ease((t - palabra('viaje', 'sol') + 0.15) / 0.7);
  cab.pinta({ reflejo: s * 0.55, huellas: 0.25, t });
  ponSol([-2.3, 3.75, -3.2], [0.1, 1.75, -0.6], s);
  sienta(paco, -1.4, 0.8, 0.75);
  paco.pose({ der: [0.5, 1.75, 0.75], izq: [-0.5, 1.1, 0.4] });
  paco.cara(s > 0.6 ? 'duda' : 'feliz');
  cam(k, [0.7, 2.9, 7.0], [0.2, 2.6, 6.2], [-0.55, 2.2, -0.8], [-0.5, 2.05, -0.8], 54, 52);
});
// 3c · la pantalla, un espejo
plano(palabra('viaje', 'pantalla') - 0.12, (t, k) => {
  dentro('atras');
  const s = ease((t - palabra('viaje', 'parece') + 0.35) / 0.65);
  cab.pinta({ reflejo: 0.4 + 0.6 * s, huellas: 0.25, t });
  ponSol([-2.2, 3.6, -3.0], [0.1, 1.75, -0.6], 0.8);
  cam(k, [0.55, 2.35, 4.9], [0.05, 1.95, 4.2], [0, 1.85, PZ], [0, 1.8, PZ], 48, 45);
  extras.push(() => rotulo(t, palabra('viaje', 'espejo') - 0.08, '¡UN ESPEJO!', 440, 110, '#ffe14d'));
});
// 4 · reflejos, huellas y sin mapa
plano(L.huellas.t0 - 0.1, (t, k) => {
  dentro('atras');
  const h = ease((t - palabra('huellas', 'huellas') + 0.1) / 0.8);
  const m = ease((t - palabra('huellas', 'mapa')) / 0.9);
  cab.pinta({ reflejo: 0.45 + 0.55 * m, huellas: h, t });
  cam(k, [-0.55, 1.95, 4.3], [0.4, 2.05, 4.1], [0, 1.8, PZ], undefined, 46, 44);
  extras.push(() => {
    rotulo(t, L.huellas.t0, 'REFLEJOS', 380, 96, '#ffffff');
    rotulo(t, palabra('huellas', 'huellas'), '+ HUELLAS', 500, 96, '#ffffff');
    rotulo(t, palabra('huellas', 'desaparecido') - 0.1, '¿Y EL MAPA?', 650, 112, '#ff5252');
  });
});
// 5a · el plan de Ramón
plano(L.plan.t0 - 0.1, (t, k) => {
  calleCon();
  const e = salta((t - palabra('plan', 'plan') + 0.2) / 0.55);
  pon(ramon, -4.5, 0, 2.4, 0.05);
  const y = mix(1.0, 3.45, e);
  ponCaja(-4.5, y + 0.38, 2.5, 0.85, Math.sin(t * 5) * 0.03);
  ramon.pose({ izq: [-0.95, y - 0.4, 0.3], der: [0.95, y - 0.4, 0.3], inclina: -0.04 });
  ramon.cara('chulo');
  cam(k, [-3.0, 1.2, 12.2], [-4.2, 1.5, 11.0], [-4.5, 2.5, 2.4], [-4.5, 2.7, 2.4], 50, 47);
});
// 5b · la caja, a la pantalla
plano(palabra('plan', 'tapar') - 0.1, (t, k) => {
  dentro('atras');
  cab.pinta({ reflejo: 0.9, huellas: 0.8, t });
  const e = ease((t - palabra('plan', 'caja') + 0.35) / 0.75);
  const x = mix(0.2, 0, e), y = mix(2.7, PY, e), z = mix(1.9, PZ + 0.42, e);
  ponCaja(x, y, z, 0.94, mix(-0.25, 0, e));
  sienta(ramon, 1.9, -1.2, 0.85);
  ramon.pose({ izq: local(ramon, [x + 1.32, y - 0.45, z]), der: [0.55, 1.4, 0.6] });
  ramon.cara('chulo');
  cam(k, [-0.5, 3.0, 7.0], [0.1, 2.7, 6.0], [0.2, 2.0, -0.3], [0.15, 1.9, -0.4], 52, 50);
  extras.push(() => rotulo(t, palabra('plan', 'gigante') - 0.1, 'PLAN XXL', 420, 120, '#ffe14d'));
});
// 6 · burla
plano(L.burla.t0 - 0.1, (t, k) => {
  calleCon();
  const h = habla(ramon, t);
  const b = ease((t - palabra('burla', 'sombra') + 0.15) / 0.4);
  pon(ramon, -3.75, 0, 2.0, 0.45);
  ponCaja(-3.85, 3.75 + b * 0.25, 2.1, 0.6, Math.sin(t * 7) * 0.05);
  ramon.pose({ izq: [-0.95, 2.75 + b * 0.25, 0.25], der: [0.95, 2.75 + b * 0.25, 0.25], inclina: 0.04 * Math.sin(t * 9) });
  ramon.cara(t > palabra('burla', 'aquí') ? 'chulo' : 'risa', h);
  pon(paco, -2.1, 0, 3.4, -0.5);
  paco.pose({ izq: [-0.55, 1.5, 0.6], der: [0.15, 1.5, 0.75] });
  paco.cara('duda');
  paco.g.updateMatrixWorld(true);
  const c = paco.g.localToWorld(new THREE.Vector3(-0.2, 1.52, 0.8)).toArray();
  ponProtector(c[0], c[1], c[2], 0.37, 0, -0.5, 0.05);
  cam(k, [-2.3, 2.5, 11.4], [-2.85, 2.45, 10.2], [-3.0, 2.2, 2.6], [-3.05, 2.3, 2.6], 51, 49);
  extras.push(() => {
    const [x, y] = proyecta(c);
    if (t < palabra('burla', 'aquí')) texto('CRISTALITO ▲', clamp(x, 330, W - 330), y + 260, 74, '#9ff3ff', salta((t - L.burla.t0) / 0.3));
  });
});
// 7a · la apuesta
plano(L.apuesta.t0 - 0.1, (t, k) => {
  calleCon();
  const e = ease(k * 2);
  pon(paco, -3.5, 0, 2.2, -0.9);
  pon(ramon, -5.2, 0, 2.2, 0.9);
  paco.pose({ izq: [-0.15, 1.45, 1.0], der: [0.5, 1.0, 0], inclina: 0.1 * e });
  ramon.pose({ der: [0.15, 1.45 + 0.1 * Math.sin(t * 14), 1.0], izq: [-0.7, 1.05, 0], inclina: 0.12 * e });
  paco.cara('chulo');
  ramon.cara('chulo');
  cam(k, [-4.35, 2.3, 10.8], [-4.35, 2.2, 9.4], [-4.35, 1.85, 2.2], undefined, 48, 46);
  extras.push(() => {
    rotulo(t, palabra('apuesta', 'comida') - 0.08, '🍲 LA COMIDA', 520, 104, '#ffe14d');
    texto('VS', W / 2, 740, 90, '#ff4d4d', salta(k * 4));
  });
});
// 7b · carrera al pueblo
plano(palabra('apuesta', 'gana') - 0.08, (t, k) => {
  ruta(0.25, t * 16);
  cocheP.g.position.set(-2.35, Math.abs(Math.sin(t * 18)) * 0.04, -0.5 + Math.sin(t * 3) * 0.8);
  cocheR.g.position.set(2.35, Math.abs(Math.sin(t * 16)) * 0.04, -0.5 - Math.sin(t * 3) * 0.8);
  cam(k, [0.8, 1.5, 15.0], [-0.8, 1.9, 13.6], [0, 0.7, -1], undefined, 56, 54);
  extras.push(() => rotulo(t, palabra('apuesta', 'pueblo') - 0.2, '🏁 AL PUEBLO', 440, 110, '#ffe14d'));
});
// 8 · algo rarísimo
plano(L.raro.t0 - 0.12, (t, k) => {
  dentro('delante', 0.55);
  relleno.position.set(1.2, 2.4, -1.6);
  relleno.color.set(0xffb070);
  relleno.intensity = 1.0;
  sienta(ramon, 0.1, Math.PI);
  ramon.pose({ izq: [-0.55, 1.45, 0.65], der: [0.55, 1.45, 0.65] });
  ramon.cara(t > palabra('raro', 'rarísimo') ? 'duda' : 'chulo');
  cam(k, [-0.5, 2.1, -4.6], [0.1, 1.95, -2.7], [0.1, 1.5, 0.35], [0.1, 1.65, 0.35], 44, 38);
  extras.push(() => { if (t > palabra('raro', 'rarísimo') - 0.05) texto('❓', 870, 520, 170, '#fff', salta((t - palabra('raro', 'rarísimo') + 0.05) / 0.3)); });
});
// 9a · sombra perfecta
plano(L.falla.t0 - 0.12, (t, k) => {
  dentro('atras', 0.35);
  cab.pinta({ reflejo: 0.4, t });
  ponCaja(0, PY, PZ + 0.42, 0.94);
  sienta(ramon, 1.45, -0.75, 1.0);
  ramon.pose({ izq: [-0.7, 1.9, 0.7], der: [0.55, 1.2, 0.5] });
  ramon.cara('risa', 0.2);
  cam(k, [-0.4, 2.7, 7.0], [0.2, 2.45, 6.2], [0.4, 1.85, -0.3], undefined, 52, 50);
  extras.push(() => rotulo(t, palabra('falla', 'sombra') - 0.1, 'SOMBRA PERFECTA ✔', 430, 82, '#7dff9b'));
});
// 9b · tan perfecta…
plano(palabra('falla', 'tan') - 0.08, (t, k) => {
  dentro('atras', 0.4 + 0.5 * ease(k));
  cab.pinta({ t });
  const e = ease(k * 1.3);
  ponCaja(0, PY, PZ + 0.42, 0.94);
  sienta(ramon, mix(1.9, 1.15, e), -1.15, mix(0.85, 0.65, e));
  ramon.pose({ izq: [-0.45, 1.85, 0.8], der: [0.55, 1.3, 0.6], inclina: 0.45 * e });
  ramon.cara('duda');
  cam(k, [-1.6, 2.4, 4.6], [-1.9, 2.2, 3.8], [0.55, 1.7, -0.2], [0.65, 1.65, -0.2], 50, 45);
});
// 9c · negro total
function ojosOscuros(t) {
  cx.fillStyle = '#04050a';
  cx.fillRect(0, 0, W, H);
  const abre = Math.sin(t * 7.3) > 0.9 ? 0.12 : 1;
  const mx = W / 2 + Math.sin(t * 3.2) * 110;
  for (const k of [-1, 1]) {
    cx.fillStyle = '#fff';
    cx.beginPath();
    cx.ellipse(mx + k * 150, 900, 110, 130 * abre, 0, 0, Math.PI * 2);
    cx.fill();
    cx.fillStyle = '#000';
    cx.beginPath();
    cx.ellipse(mx + k * 150 + Math.sin(t * 9) * 30, 910, 42, 48 * abre, 0, 0, Math.PI * 2);
    cx.fill();
  }
  cx.fillStyle = '#6b4a30';
  for (const k of [-1, 1]) {
    cx.save();
    cx.translate(mx + k * 90, 1090);
    cx.rotate(-0.25 * k);
    cx.beginPath();
    cx.ellipse(0, 0, 110, 34, 0, 0, Math.PI * 2);
    cx.fill();
    cx.restore();
  }
}
plano(palabra('falla', 'que') - 0.05, (t) => {
  dentro('atras', 1);
  extras.push(() => {
    ojosOscuros(t);
    rotulo(t, palabra('falla', 'pantalla') - 0.15, '¿Y LA PANTALLA?', 520, 98, '#ff5252');
  });
});
// 10 · no veo ni la salida
plano(L.grita.t0 - 0.08, (t, k) => {
  dentro('delante', 0.3);
  sienta(ramon, 0.05, Math.PI);
  const s = Math.sin(t * 20);
  ramon.pose({ izq: [-0.95, 2.3 + 0.2 * s, 0.5], der: [0.95, 2.3 - 0.2 * s, 0.5] });
  ramon.cara('sorpresa', habla(ramon, t));
  relleno.position.set(0, 2.2, -1.8);
  relleno.intensity = 0.8;
  cam(k, [0.2, 1.95, -3.7], [0, 1.95, -3.1], [0.05, 1.75, 0.35], undefined, 46, 42);
  extras.push(() => {
    texto('❗', 190, 560 + s * 20, 150, '#ff3b3b', salta(k * 3));
    texto('❗', 890, 640 - s * 20, 150, '#ff3b3b', salta(k * 3 - 0.4));
  });
});
// 11a · se salta el desvío
plano(L.ovejas.t0 - 0.1, (t, k) => {
  ruta(0.2, 0);
  carre.desvio.visible = true;
  carre.desvio.position.set(3.0, 0, -6);
  carre.desvio.rotation.y = -0.15;
  cocheP.g.visible = false;
  cocheR.g.position.set(-1.5, Math.abs(Math.sin(t * 19)) * 0.04, mix(-11, 6.5, k));
  cocheR.g.rotation.z = Math.sin(t * 8) * 0.025;
  cam(k, [-0.4, 4.2, 15.0], [0.0, 4.0, 14.5], [0.1, 2.0, -3], undefined, 52, 52);
  extras.push(() => rotulo(t, palabra('ovejas', 'desvío') - 0.1, '✖ ¡SE LO SALTA!', 430, 96, '#ff5252'));
});
// 11b · rodeado de ovejas
plano(palabra('ovejas', 'aparece') - 0.2, (t, k) => {
  ambiente(0.25);
  ver(prado.g, cocheR.g);
  cocheR.g.position.set(1.6, 0, -2.6);
  sol.target.position.set(0, 0, 0);
  pon(ramon, 0, 0, 1.2, 0);
  const s = Math.sin(t * 6);
  ramon.pose({ izq: [-0.85, 2.0 + 0.12 * s, 0.35], der: [0.85, 2.0 - 0.12 * s, 0.35], inclina: -0.08 });
  ramon.cara(t > palabra('ovejas', 'ovejas') ? 'triste' : 'sorpresa');
  const sitios = [[-1.45, 2.2, 0.9], [1.5, 2.0, -0.8], [-2.3, 0.2, 0.7], [2.4, 0.1, -0.6], [-1.0, -1.0, 0.25], [0.9, 3.9, -2.5], [-1.5, 4.2, 2.4], [-3.6, 2.5, 1.2], [3.7, 2.6, -1.3]];
  const ini = palabra('ovejas', 'aparece') - 0.2;
  prado.ovejas.forEach((o, i) => {
    const [x, z, ry] = sitios[i];
    o.g.visible = true;
    o.g.position.set(x, Math.abs(Math.sin(t * 5 + i * 2)) * 0.09, z);
    o.g.rotation.y = ry;
    o.g.scale.setScalar(salta((t - ini - i * 0.07) / 0.45) * (i > 4 ? 0.85 : 0.95));
    o.cabeza.rotation.z = Math.sin(t * 3 + i) * 0.18;
  });
  cam(k, [0.3, 3.7, 10.2], [-0.4, 4.7, 11.6], [0, 1.4, 0.8], [0, 1.3, 0.6], 50, 52);
  extras.push(() => {
    rotulo(t, palabra('ovejas', 'rodeado') - 0.05, 'BEEE', 460, 110, '#ffffff');
    if (t > palabra('ovejas', 'ovejas')) texto('BEEE', 800, 640, 80, '#ffffff', salta((t - palabra('ovejas', 'ovejas')) / 0.3));
  });
});
// 12 · Paco pone el protector mate
plano(L.paco.t0 - 0.12, (t, k) => {
  dentro('atras', 0.1);
  const pone = ease((t - L.paco.t0 + 0.1) / 0.8);
  const ini = palabra('paco', 'mate');
  const limpio = ease((t - ini) / (palabra('paco', 'apaga') - ini + 0.35));
  cab.pinta({ reflejo: 0.95, huellas: 0.8, limpio, t });
  ponSol([-2.3, 3.75, -3.2], [0.1, 1.75, -0.6], 0.8);
  const x = mix(0.3, 0, pone), y = mix(1.6, PY, pone), z = mix(1.4, PZ + 0.035, pone);
  if (limpio < 0.05) ponProtector(x, y, z, 1, mix(-0.3, 0, pone), mix(0.35, 0, pone), mix(0.1, 0, pone));
  sienta(paco, -1.25, 0.75, 0.95);
  paco.pose({ izq: [-0.5, 1.2, 0.35], der: local(paco, [x - 1.17, y - 0.35, z]) });
  paco.cara(limpio > 0.8 ? 'risa' : 'chulo');
  cam(k, [0.8, 2.7, 6.8], [0.0, 2.4, 6.0], [-0.65, 1.9, -0.5], [-0.5, 1.8, -0.6], 53, 49);
  extras.push(() => rotulo(t, ini - 0.05, 'PROTECTOR MATE', 430, 94, '#9ff3ff'));
});
// 13 · ¡anda, mi desvío!
plano(L.mapa.t0 - 0.1, (t, k) => {
  dentro('delante', 0.1);
  sienta(paco, -0.05, Math.PI);
  paco.pose({ der: [0.45, 1.75, 0.95], izq: [-0.55, 1.2, 0.5], inclina: 0.1 });
  paco.cara('sorpresa', habla(paco, t));
  cam(k, [0.4, 2.1, -3.8], [0.15, 2.05, -3.3], [-0.05, 1.65, 0.35], undefined, 46, 42);
});
plano(palabra('mapa', 'desvío') - 0.15, (t, k) => {
  dentro('atras', 0.1);
  cab.pinta({ limpio: 1, desvio: 1, t });
  ponSol([-2.3, 3.75, -3.2], [0.1, 1.75, -0.6], 0.55);
  cam(k, [-0.35, 2.05, 4.6], [-0.15, 1.9, 3.9], [0, 1.8, PZ], undefined, 46, 42);
  extras.push(() => texto('¡AHÍ ESTÁ!', W / 2, 430, 110, '#7dff9b', salta(k * 3)));
});
// 14 · el truco: cristal liso
function laboratorio() {
  ambiente(1);
  ver(demo.g);
  estrellas.material.opacity = 0;
  luna.visible = false;
  cieloU.arriba.value.set('#0c1130');
  cieloU.abajo.value.set('#1d2750');
  hemi.color.set(0xdfe8ff);
  hemi.intensity = 0.9;
  sol.color.set(0xffffff);
  sol.intensity = 0.8;
  sol.position.set(3, 9, 8);
  sol.target.position.set(0, 0, 0);
}
plano(L.truco.t0 - 0.12, (t, k) => {
  laboratorio();
  const e = ease((t - L.truco.t0) / 0.9);
  const s = ease((t - palabra('truco', 'devuelve') + 0.1) / 0.7);
  demo.pon(false, e, s, t);
  cam(k, [-0.2, 3.1, 12.4], [0.2, 2.9, 11.8], [0, 1.75, 0], undefined, 50, 49);
  extras.push(() => {
    rotulo(t, L.truco.t0, 'CRISTAL LISO', 380, 108, '#9ff3ff');
    rotulo(t, palabra('truco', 'toda') - 0.1, 'TODA LA LUZ JUNTA', 500, 76, '#ffffff');
    rotulo(t, palabra('truco', 'espejo') - 0.08, '= ESPEJO 😖', 1570, 96, '#ff6b6b');
  });
});
// 15 · mate
plano(L.linea.t0 - 0.05, (t, k) => {
  laboratorio();
  const e = ease((t - L.linea.t0 + 0.2) / 0.55);
  const s = ease((t - palabra('linea', 'reparte') + 0.1) / 0.7);
  demo.pon(true, e, s, t);
  cam(k, [0.35, 3.0, 11.9], [-0.2, 3.1, 12.3], [0, 1.75, 0], undefined, 49, 50);
  extras.push(() => {
    rotulo(t, L.linea.t0, 'MATE', 380, 120, '#ffe14d');
    rotulo(t, palabra('linea', 'mil') - 0.15, 'LA REPARTE', 500, 84, '#ffffff');
    rotulo(t, palabra('linea', 'casi') - 0.1, '= CASI NO MOLESTA 😎', 1570, 74, '#7dff9b');
  });
});
// 16a · Ramón paga
function mesa(t) {
  interior(0xffdcb0, '#3a0f1c', -80, 0, 1.15);
  ver(cena.g);
  relleno.position.set(-80, 2.4, 1.2);
  relleno.color.set(0xffb45e);
  relleno.intensity = 1.1 + 0.15 * Math.sin(t * 17);
}
plano(L.comida.t0 - 0.12, (t, k) => {
  mesa(t);
  pon(ramon, -81.1, 0, -0.65, 0.35);
  pon(paco, -78.9, 0, -0.65, -0.35);
  ramon.pose({ izq: [-0.15, 1.75, 0.75], der: [0.5, 1.55, 0.75] });
  ramon.cara('triste');
  paco.pose({ der: [0.1, 1.45 + 0.35 * Math.abs(Math.sin(t * 6)), 0.65] });
  paco.cara('risa', 0.2);
  cena.cuenta.visible = true;
  cena.cuenta.position.set(-0.2, 1.72 + 0.04 * Math.sin(t * 8), 0.7);
  cena.cuenta.rotation.set(-0.1, 0.1, -0.12);
  cam(k, [-79.6, 3.0, 8.4], [-80.6, 2.6, 6.4], [-80, 1.8, 0], [-80.6, 1.95, 0], 48, 44);
});
// 16b · en el postre
plano(palabra('comida', 'en') - 0.08, (t, k) => {
  mesa(t);
  pon(ramon, -81.0, 0, -0.55, 0.65);
  pon(paco, -78.85, 0, -0.65, -0.55);
  const e = ease(k * 1.4);
  ramon.pose({ izq: [-0.3, 1.35, 0.7], der: [0.85, 1.4, 0.7], inclina: 0.12 + 0.2 * e, ladea: -0.22 * e });
  ramon.cara('duda');
  paco.pose({ izq: [-0.15, 1.45, 0.7] });
  paco.cara('feliz');
  cam(k, [-79.9, 2.5, 6.6], [-80.15, 2.35, 5.4], [-80.1, 1.9, 0], undefined, 48, 44);
});
// 17 · el enlace
plano(L.enlace.t0 - 0.12, (t, k) => {
  mesa(t);
  pon(ramon, -80.9, 0, -0.35, 0.18);
  ramon.pose({ izq: [-0.1, 1.55, 0.8], der: [0.35, 1.55, 0.8], inclina: 0.28, ladea: -0.12 });
  ramon.cara(t > L.enlace.t1 ? 'feliz' : 'triste', habla(ramon, t));
  cam(k, [-80.4, 2.45, 4.8], [-80.65, 2.35, 3.7], [-80.85, 2.05, 0], undefined, 42, 36);
});
// 18 · cierre
plano(datos.final - 0.05, (t, k) => {
  dentro('atras', 0.45);
  cab.pinta({ limpio: 1, t });
  cam(k, [-0.5, 1.9, 9.4], [0.5, 1.9, 9.2], [0, 1.85, PZ], undefined, 50, 50);
  extras.push(() => {
    const s = (d) => salta((t - datos.final - d) / 0.32);
    cx.fillStyle = 'rgba(5,8,20,.78)';
    cx.fillRect(0, 262, W, 560);
    texto('PROTECTOR MATE PARA', W / 2, 330, 62, '#fff', s(0));
    texto('LA PANTALLA', W / 2, 410, 68, '#fff', s(0.05));
    texto('15,4″  ·  32,99 €', W / 2, 530, 92, '#ffe14d', s(0.15));
    texto('16″  ·  33,99 €', W / 2, 645, 92, '#ffe14d', s(0.22));
    texto('en Amazon · precio del 30/11', W / 2, 740, 42, '#fff', s(0.3));
    texto('MIRA LA MEDIDA DE TU PANTALLA', W / 2, 795, 34, '#9ff3ff', s(0.34));
    cx.fillStyle = 'rgba(5,8,20,.82)';
    cx.fillRect(0, 1130, W, 460);
    texto('15,4″: Model 3 2024-2026 y Model Y 2025*', W / 2, 1175, 38, '#cfe0ff', 1);
    texto('16″: Model 3 2027 y Model Y 2026-2027*', W / 2, 1232, 38, '#cfe0ff', 1);
    texto('Enlace en la descripción', W / 2, 1320, 58, '#fff', s(0.4));
    texto('chollesla.es', W / 2, 1405, 76, '#ff5a5f', s(0.5));
    texto('*Según el vendedor (LANTU).', W / 2, 1478, 30, '#cfd6e8', 1);
    texto('En calidad de Afiliado de Amazon, obtengo ingresos', W / 2, 1522, 30, '#cfd6e8', 1);
    texto('por las compras adscritas que cumplen los requisitos.', W / 2, 1560, 30, '#cfd6e8', 1);
  });
});

PLANOS.sort((a, b) => a.a - b.a);
window.PLANOS = PLANOS.map((p) => p.a);
window.DURACION = datos.dur;
window.FPS = FPS;

function reinicia() {
  paco.g.visible = ramon.g.visible = prot.visible = bulto.visible = astro.visible = haz.visible = false;
  cocheP.abre(0);
  cocheR.abre(0);
  cocheP.g.rotation.set(0, 0, 0);
  cocheR.g.rotation.set(0, 0, 0);
  prado.ovejas.forEach((o) => (o.g.visible = false));
  focoR.intensity = 0;
  anillo.forEach((s) => (s.intensity = 0));
  relleno.intensity = 0;
  relleno.color.set(0xffffff);
  cena.cuenta.visible = false;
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
  for (const [cuando, fuerza] of [[CLAC, 0.07], [palabra('plan', 'caja') + 0.4, 0.08], [L.grita.t0, 0.09]]) {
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
