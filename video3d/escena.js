// Montaje: planos, cámara, luces, acción y rótulos. window.fotograma(n) es determinista.
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { Muneco, toon } from './personaje.js';
import * as D from './decorado.js';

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
const tienda = D.ferreteria();
tienda.position.set(80, 0, 0);
const cena = D.restaurante();
cena.g.position.set(-80, 0, 0);
const lab = D.laboratorio();
lab.g.position.set(0, 0, 80);
escena.add(calle.g, tienda, cena.g, lab.g);

const XR = -9;
const cocheP = D.coche(0xd6303f), cocheR = D.coche(0x2f62c9);
cocheR.g.position.x = XR;
escena.add(cocheP.g, cocheR.g);
const tira = D.tira();
cocheP.g.add(tira.m);

const paco = new Muneco({ cuerpo: 0x1fb6a6, gorro: 0xffc43d });
const ramon = new Muneco({ cuerpo: 0xf47b20, gorro: 0x33384a, bigote: true, ancho: 1.22 });
escena.add(paco.g, ramon.g);
const lint = D.linterna();
escena.add(lint.g);
const llavero = D.llaves();
escena.add(llavero);
const bolsasR = [], bolsasP = [];
for (const [lista, c] of [[bolsasP, cocheP], [bolsasR, cocheR]]) {
  for (const [x, z, w, h, d, col] of [[-0.55, 0.12, 0.55, 0.6, 0.42, 0xc98a4b], [0.2, -0.22, 0.46, 0.72, 0.4, 0x6a9c4f], [0.6, 0.3, 0.4, 0.45, 0.36, 0x8b5fbf]]) {
    const b = D.bolsa(w, h, d, col);
    b.position.set(x, 0.47, z);
    c.g.add(b);
    lista.push(b);
  }
}
const rollo = new THREE.Group();
for (let i = 0; i < 3; i++) {
  const aro = new THREE.Mesh(new THREE.TorusGeometry(0.2 - i * 0.045, 0.018, 8, 40), new THREE.MeshBasicMaterial({ color: new THREE.Color(0.98, 0.93, 0.8) }));
  rollo.add(aro);
}
escena.add(rollo);
// goma que se levanta en el gancho
const gomaSuelta = new THREE.Mesh(new THREE.BufferGeometry(), toon(0x3d4352, { emissive: 0x11131a }));
gomaSuelta.castShadow = true;
cocheP.g.add(gomaSuelta);
const puntoGoma = new THREE.Vector3();
function levantaGoma(a) {
  const pts = [];
  for (let i = 0; i <= 60; i++) {
    const u = 0.30 + (i / 60) * 0.26;
    const p = D.curvaHueco(2.4, 1.65, 0.53, 1.19).getPointAt(u % 1);
    const k = Math.sin((i / 60) * Math.PI) ** 2 * a;
    p.y += k * 0.72;
    if (i === 30) puntoGoma.copy(p);
    pts.push(p);
  }
  gomaSuelta.geometry.dispose();
  gomaSuelta.geometry = new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 80, 0.09, 12);
}
const ojosCueva = new THREE.Group();
for (const x of [-0.22, 0.22]) {
  const o = new THREE.Mesh(new THREE.SphereGeometry(0.1, 16, 12), new THREE.MeshBasicMaterial({ color: new THREE.Color(0.85, 0.92, 0.55) }));
  const p = new THREE.Mesh(new THREE.SphereGeometry(0.055, 10, 8), new THREE.MeshBasicMaterial({ color: 0x000000 }));
  p.position.set(0, 0.06, 0.075);
  o.add(p);
  o.position.x = x;
  ojosCueva.add(o);
}
escena.add(ojosCueva);
// resto de la goma mientras un tramo está levantado
const gomaResto = (() => {
  const base = D.curvaHueco(2.4, 1.65, 0.53, 1.19);
  const pts = [];
  for (let i = 0; i <= 150; i++) pts.push(base.getPointAt((0.56 + (i / 150) * 0.74) % 1));
  const m = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 200, 0.055, 10), cocheP.goma.material);
  cocheP.g.add(m);
  return m;
})();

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
  calle.g.visible = cocheP.g.visible = cocheR.g.visible = false;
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

function luzTira(frac, v = 1) {
  tira.pon(frac, v);
  anillo.forEach((s, i) => {
    const u = (i + 0.5) / 8;
    const p = tira.curva.getPointAt(u);
    s.position.set(p.x * 0.97, 1.075, p.z * 0.97);
    s.target.position.set(-p.x * 0.55, 0.35, -p.z * 0.55);
    s.angle = 1.35;
    s.penumbra = 0.8;
    s.distance = 4.2;
    s.color.set(0xfff0d8);
    s.intensity = u <= frac ? 0.62 * v : 0;
  });
}
// linterna en `p` apuntando a `h`; v = potencia
function usaLinterna(p, h, v, haz = true) {
  lint.g.visible = true;
  lint.g.position.set(...p);
  lint.g.lookAt(...h);
  lint.enciende(v, haz);
  const dir = new THREE.Vector3(...h).sub(new THREE.Vector3(...p)).normalize();
  focoR.position.set(...p).addScaledVector(dir, 0.55);
  focoR.target.position.set(...h);
  focoR.angle = 0.55;
  focoR.penumbra = 0.15;
  focoR.distance = 9;
  focoR.color.set(0xfff6d5);
  focoR.intensity = 6.5 * v;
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

// 1 · gancho: la goma se levanta y sale luz
plano(0, (t, k) => {
  ambiente(0.75);
  hemi.intensity = 0.8;
  relleno.position.set(1.4, 2.6, 2.6);
  relleno.color.set(0xffd9b0);
  relleno.intensity = 1.5;
  cocheP.abre(1);
  const sube = 0.5 + 0.5 * ease(t / 0.55);
  levantaGoma(sube);
  cocheP.goma.visible = false;
  gomaSuelta.visible = true;
  gomaResto.visible = true;
  luzTira(0.3 + ease((t - 0.35) / 1.4) * 0.7, 0.66);
  pon(paco, 1.72, 0, 1.05, -1.0);
  paco.g.updateMatrixWorld(true);
  const agarre = paco.g.worldToLocal(puntoGoma.clone());
  paco.pose({ izq: [agarre.x, agarre.y, agarre.z - 0.05], inclina: 0.12 });
  paco.cara('chulo');
  const abre = ease((t - 1.05) / 0.5);
  const g = puntoGoma.toArray();
  const macro = [g[0] - 0.7 + t * 0.12, g[1] + 1.1, g[2] + 3.5 - t * 0.25];
  const lejos = [0.5 + k * 0.2, 4.2, 6.4];
  mira(v3(macro, lejos, abre), v3([g[0] - 0.12, g[1] - 0.12, g[2]], [0.65, 1.4, 0.2], abre), mix(46, 54, abre));
});
// 2 · el cuñado se ríe
plano(L.risa.t0 - 0.05, (t, k) => {
  ambiente(0.15);
  const s = Math.abs(Math.sin(t * 13));
  pon(ramon, -4.5, s * 0.07, 2.4, 0.1);
  ramon.pose({ izq: [-0.2, 1.3, 0.55], der: [0.9, 1.75 + s * 0.15, 0.7], inclina: -0.12 + s * 0.2, agacha: 0.15 });
  ramon.cara('risa', s);
  cam(k, [-4.9, 2.4, 6.6], [-4.6, 2.35, 5.2], [-4.45, 2.0, 2.4], undefined, 46, 40);
  extras.push(() => {
    texto('JA', 215, 520 - s * 30, 110, '#ffe14d', salta(k * 3));
    texto('JA JA', 820, 720 + s * 26, 96, '#ffe14d', salta(k * 3 - 0.8));
  });
});
// 3a · Paco estrena coche
plano(L.cueva.t0 - 0.1, (t, k) => {
  ambiente(0);
  const s = Math.abs(Math.sin(t * 7));
  pon(paco, 2.35, s * 0.5, 1.0, -0.35);
  paco.pose({ izq: [-0.85, 2.55, 0.1], der: [0.85, 2.55, 0.1] });
  paco.cara('risa', 0.3);
  cam(k, [6.8, 2.4, 8.2], [4.0, 3.1, 8.6], [0.6, 1.5, -0.6], [0.7, 1.4, 0], 52, 48);
});
// 3b · maletero delantero
plano(palabra('cueva', 'tiene') - 0.1, (t, k) => {
  ambiente(0.05);
  const a = salta((t - palabra('cueva', 'maletero') + 0.1) / 0.55);
  cocheP.abre(a);
  pon(paco, 2.25, 0, 0.8, -0.7);
  paco.pose({ izq: [-0.7, 1.9, 0.45], der: [0.4, 1.0, 0.2] });
  paco.cara('chulo');
  cam(k, [1.2, 3.0, 8.8], [0.2, 4.6, 5.4], [0.8, 1.35, 0], [0.05, 0.95, 0], 52, 48);
});
// 3c · la cueva
plano(palabra('cueva', 'pero') - 0.05, (t, k) => {
  const n = ease(k * 2.2);
  ambiente(n);
  hemi.intensity *= 1 - 0.6 * n;
  cocheP.abre(1);
  ojosCueva.visible = t > palabra('cueva', 'cueva') - 0.1;
  ojosCueva.position.set(-0.1, 1.0, 0.05);
  ojosCueva.scale.set(1, Math.sin(t * 9) > 0.92 ? 0.1 : 1, 1);
  pon(paco, 0.1, 0, -0.1, 0);
  paco.g.visible = false;
  cam(k, [0, 4.8, 4.6], [0, 2.9, 1.9], [0, 0.8, -0.1], [0, 0.6, -0.35], 48, 44);
});
// 4a · ferretería
plano(L.foco.t0 - 0.1, (t, k) => {
  interior(0xfff1dc, '#2f6f8f', 80);
  const paso = t * 9;
  const x = 80 + mix(-1.3, 0, ease(k * 1.6));
  pon(ramon, x, 0, 0, mix(0.8, 0, ease(k * 1.4)));
  ramon.pose({ izq: [-0.65, 1.0, 0.1], der: [0.9, 1.15, 0.4], paso: k < 0.7 ? paso : 0 });
  ramon.cara('chulo');
  const p1 = suma(mano(ramon, 1), [0.05, 0.05, 0.2]);
  usaLinterna(p1, suma(p1, [1.6, 0.1, 2.4]), 0.1, false);
  cam(k, [81.6, 1.4, 7.4], [80.7, 1.15, 6.4], [79.9, 2.0, 0], [80.35, 2.0, 0], 52, 50);
});
// 4b · el foco, plano heroico
plano(palabra('foco', 'foco') - 0.12, (t, k) => {
  interior(0xfff1dc, '#2f6f8f', 80, 0, 1.0);
  pon(ramon, 80, 0, 0, 0);
  ramon.pose({ izq: [-0.8, 1.25, 0.3], der: [0.95, 2.75, 0.35], inclina: -0.08 });
  ramon.cara('risa', 0.2);
  const v = t > palabra('foco', 'foco') + 0.1 ? 0.3 + 0.08 * Math.sin(t * 20) : 0.03;
  const p2 = suma(mano(ramon, 1), [0.02, 0.2, 0.1]);
  usaLinterna(p2, suma(p2, [1.1, 1.6, 3.4]), v, true);
  cam(k, [81.4, 0.9, 5.8], [80.9, 1.1, 5.0], [80.25, 2.2, 0], [80.3, 2.35, 0], 54, 50);
});
// 5 · burla
plano(L.burla.t0 - 0.1, (t, k) => {
  ambiente(0.15);
  cocheP.abre(1);
  const h = habla(ramon, t);
  pon(ramon, -3.6, 0, 2.2, 0.55);
  ramon.pose({ izq: [-1.0, 1.75, 0.45], der: [1.15, 1.7, 0.45], inclina: 0.1 + 0.05 * Math.sin(t * 9) });
  ramon.cara(t > palabra('burla', 'esto') ? 'chulo' : 'risa', h);
  const p3 = suma(mano(ramon, 0), [-0.05, 0.15, 0.2]);
  usaLinterna(p3, suma(p3, [-0.6, 2.6, 3.0]), t > palabra('burla', 'alumbra') - 0.1 ? 0.16 : 0.03, false);
  pon(paco, -2.15, 0, 3.2, -0.5);
  paco.pose({ izq: [-0.6, 1.5, 0.5], der: [0.1, 1.5, 0.6] });
  paco.cara('duda');
  rollo.visible = true;
  rollo.position.set(...suma(mano(paco, 1), [0, 0.12, 0.12]));
  tira.pon(0);
  extras.push(() => {
    const [x, y] = proyecta(rollo.position.toArray());
    texto('TIRA LED ▼', clamp(x, 300, W - 300), y - 520, 76, '#ffe14d', salta((t - L.burla.t0) / 0.3));
  });
  cam(k, [-2.4, 2.5, 11.4], [-3.0, 2.4, 10.0], [-3.15, 1.9, 2.6], [-3.25, 2.0, 2.6], 50, 48);
});
// 6a · apuesta
plano(L.apuesta.t0 - 0.1, (t, k) => {
  ambiente(0.3);
  const e = ease(k * 2);
  pon(paco, -3.5, 0, 2.2, -0.9);
  pon(ramon, -5.2, 0, 2.2, 0.9);
  paco.pose({ izq: [-0.15, 1.45, 1.0], der: [0.5, 1.0, 0], inclina: 0.1 * e });
  ramon.pose({ der: [0.15, 1.45 + 0.1 * Math.sin(t * 14), 1.0], izq: [-0.7, 1.05, 0], inclina: 0.12 * e });
  paco.cara('chulo');
  ramon.cara('chulo');
  cam(k, [-4.35, 2.3, 10.8], [-4.35, 2.2, 9.2], [-4.35, 1.85, 2.2], undefined, 48, 46);
  extras.push(() => {
    if (t > palabra('apuesta', 'cena') - 0.05) texto('🍝 CENA', W / 2, 520, 120, '#ffe14d', salta((t - palabra('apuesta', 'cena')) / 0.3));
    texto('VS', W / 2, 760, 90, '#ff4d4d', salta(k * 4));
  });
});
// 6b · las llaves
plano(palabra('apuesta', 'gana') - 0.08, (t, k) => {
  ambiente(0.4);
  cocheP.abre(1);
  const cae = ease((t - palabra('apuesta', 'llaves')) / 0.75);
  llavero.visible = true;
  llavero.position.set(mix(0.2, -0.12, cae), mix(1.85, 0.53, cae * cae), mix(0.5, 0.42, cae));
  llavero.rotation.set(t * 5 * (1 - cae), t * 3 * (1 - cae), 0);
  llavero.scale.setScalar(1.35);
  relleno.position.set(0.6, 3, 1.6);
  relleno.intensity = 1.2;
  cam(k, [0.5, 4.3, 4.6], [0.1, 4.1, 3.4], [0, 1.0, 0.2], [0, 0.6, 0.2], 46, 46);
});
// 7a · anochece
plano(L.noche.t0 - 0.12, (t, k) => {
  const n = 0.35 + 0.65 * ease(k * 1.15);
  ambiente(n);
  pon(paco, -2.7, 0, 3.2, -0.3);
  pon(ramon, -5.8, 0, 3.2, 0.3);
  paco.pose({});
  ramon.pose({ der: [0.6, 1.2, 0.3] });
  paco.cara('feliz');
  ramon.cara('chulo');
  cam(k, [-4.25, 2.2, 13.5], [-4.25, 3.2, 15], [-4.25, 2.4, -2], [-4.25, 4.0, -6], 52, 56);
});
// 7b · algo raro
plano(palabra('noche', 'pasa') - 0.1, (t, k) => {
  ambiente(1);
  pon(ramon, XR + 2.0, 0, 2.0, 0.15);
  ramon.pose({ der: [0.35, 1.55, 0.7] });
  ramon.cara(k < 0.55 ? 'chulo' : 'duda');
  usaLinterna([XR + 2.35, 1.65, 2.95], [XR + 3, 1.2, 8], 0.04, false);
  relleno.position.set(XR + 0.4, 2.8, 4);
  relleno.color.set(0x9db6ff);
  relleno.intensity = 1.1;
  cam(k, [XR + 2.1, 2.2, 6.6], [XR + 2.05, 2.25, 4.3], [XR + 2.0, 2.0, 2.0], [XR + 2.0, 2.15, 2.0], 42, 38);
});
// 8a · enciende el foco
plano(L.sombra.t0 - 0.12, (t, k) => {
  ambiente(1);
  cocheR.abre(1);
  const on = t > palabra('sombra', 'foco') - 0.02 ? 1 : 0;
  pon(ramon, XR - 2.35, 0, 0.75, 1.25);
  ramon.pose({ der: [-0.15, 1.75, 0.95], izq: [0.3, 1.55, 0.8], inclina: 0.18 });
  ramon.cara(on ? 'feliz' : 'chulo');
  usaLinterna([XR - 1.35, 1.95, 0.55], [XR + 0.25, 0.55, -0.05], on, true);
  llavero.visible = true;
  llavero.position.set(XR + 0.72, 0.52, -0.28);
  cam(k, [XR + 0.2, 3.4, 8.4], [XR - 0.1, 3.8, 7.2], [XR - 1.1, 1.5, 0], [XR - 0.9, 1.35, 0], 54, 52);
});
// 8b · sombras desde arriba
plano(palabra('sombra', 'cada') - 0.1, (t, k) => {
  ambiente(1);
  cocheR.abre(1);
  usaLinterna([XR - 1.95, 1.55, 0.4], [XR + 0.3, 0.55, -0.08], 1, false);
  hemi.intensity = 0.16;
  sol.intensity = 0.08;
  llavero.visible = true;
  llavero.position.set(XR + 0.72, 0.52, -0.28);
  cam(k, [XR + 0.15, 4.7, 2.7], [XR + 0.35, 3.8, 1.8], [XR, 0.6, 0], [XR + 0.3, 0.55, -0.1], 48, 44);
});
// 8c · primer plano de la sombra
plano(palabra('sombra', 'justo') - 0.08, (t, k) => {
  ambiente(1);
  cocheR.abre(1);
  usaLinterna([XR - 1.95, 1.55, 0.4], [XR + 0.3, 0.55, -0.08], 1, false);
  hemi.intensity = 0.2;
  sol.intensity = 0.08;
  llavero.visible = true;
  llavero.position.set(XR + 0.72, 0.52, -0.28);
  cam(k, [XR + 1.5, 3.0, 1.9], [XR + 1.1, 2.35, 1.0], [XR + 0.65, 0.55, -0.2], [XR + 0.72, 0.52, -0.26], 46, 40);
  extras.push(() => {
    const [x, y] = proyecta([XR + 0.72, 0.55, -0.28]);
    const s = salta((t - palabra('sombra', 'justo')) / 0.35);
    cx.save();
    cx.setLineDash([30, 18]);
    cx.lineDashOffset = -t * 90;
    cx.lineWidth = 14;
    cx.strokeStyle = '#ff3b3b';
    cx.beginPath();
    cx.arc(x, y, 165 * s, 0, Math.PI * 2);
    cx.stroke();
    cx.restore();
    texto('¿LLAVES?', clamp(x, 300, W - 300), y - 260, 104, '#ff5252', s);
  });
});
// 9a · se asoma
plano(L.cegado.t0 - 0.1, (t, k) => {
  ambiente(1);
  cocheR.abre(1);
  const e = ease(k * 1.3);
  pon(ramon, XR + 0.15, 0, 1.95, Math.PI);
  ramon.g.rotation.y = Math.PI - 0.75;
  ramon.pose({ izq: [-0.75, 1.25, 0.75], der: [0.75, 1.25, 0.75], inclina: 0.25 + 0.45 * e });
  ramon.cara('duda');
  usaLinterna([XR - 1.75, 1.75, 0.45], [XR + 0.1, 0.8, 0.3], 1, true);
  relleno.position.set(XR, 1.2, 0.3);
  relleno.intensity = 0.9;
  cam(k, [XR + 5.0, 2.2, -0.4], [XR + 4.0, 1.85, -0.3], [XR - 0.1, 1.55, 1.0], [XR + 0.1, 1.6, 1.0], 48, 44);
});
// 9b · en toda la cara
plano(palabra('cegado', 'rebota') - 0.15, (t, k) => {
  ambiente(1);
  const golpe = palabra('cegado', 'rebota');
  const ya = palabra('cegado', 'ya');
  const atras = ease((t - ya) / 0.7);
  pon(ramon, XR + 2.2 + atras * 0.5, 0, 2.1, 0.12);
  ramon.g.rotation.z = Math.sin(t * 11) * 0.09 * atras;
  ramon.pose({ izq: [-0.25 - atras * 0.8, 2.25 - atras * 0.2, 0.65], der: [0.25 + atras * 0.8, 2.0 + atras * 0.25, 0.65], inclina: -0.22 });
  ramon.cara(t > golpe ? 'cegado' : 'sorpresa');
  usaLinterna([XR + 4.2, 1.2, 5.0], [XR + 2.2, 1.9, 2.1], t > golpe ? 0.22 : 0.1, false);
  lint.g.visible = false;
  const sigue = XR + 2.25 + atras * 0.45;
  cam(k, [sigue + 0.1, 3.5, 6.6], [sigue + 0.05, 3.35, 5.6], [sigue, 2.02, 2.1], undefined, 45, 44);
  extras.push(() => {
    const [x, y] = proyecta([XR + 2.2 + atras * 0.5, 3.05, 2.1]);
    if (t > ya) for (let i = 0; i < 4; i++) {
      const a = t * 5 + (i * Math.PI) / 2;
      texto('★', x + Math.cos(a) * 190, y - 40 + Math.sin(a) * 50, 90, '#ffe14d');
    }
    const f = 1 - clamp((t - golpe) / 0.45);
    if (t > golpe && f > 0) { cx.fillStyle = `rgba(255,252,235,${f})`; cx.fillRect(0, 0, W, H); }
  });
});
// 10a · Paco abre el capó
plano(L.abre.t0 - 0.1, (t, k) => {
  ambiente(1);
  const a = ease((t - L.abre.t0) / 0.7);
  cocheP.abre(a);
  hemi.intensity = 0.75;
  relleno.position.set(2.6, 2.8, 3.2);
  relleno.color.set(0xb9ccff);
  relleno.intensity = 2.0;
  const luz = palabra('abre', 'luz');
  luzTira(ease((t - luz + 0.45) / 1.1));
  pon(paco, 2.3, 0, 0.9, -0.75);
  paco.pose({ izq: [-0.75, 1.5 + a * 0.55, 0.5] });
  paco.cara(t > luz ? 'sorpresa' : 'chulo');
  cam(k, [3.4, 2.6, 9.0], [2.0, 3.5, 7.4], [0.9, 1.5, 0], [0.65, 1.3, 0], 52, 50);
});
// 10b · hueco iluminado
plano(palabra('abre', 'rodea') - 0.1, (t, k) => {
  ambiente(1);
  cocheP.abre(1);
  luzTira(0.6 + ease(k * 1.8) * 0.4, 0.62);
  llavero.visible = true;
  llavero.position.set(-0.12, 0.53, 0.42);
  llavero.scale.setScalar(1.35);
  cam(k, [-1.5, 4.1, 2.9], [0.7, 4.2, 2.9], [0, 0.75, 0], undefined, 48, 46);
});
// 11 · ¡mis llaves!
plano(L.llaves.t0 - 0.12, (t, k) => {
  ambiente(1);
  cocheP.abre(1);
  luzTira(1);
  const s = salta(k * 2.4);
  pon(paco, 1.55, 0, 2.0, -0.12);
  paco.pose({ der: [0.55, 1.2 + 1.55 * s, 0.55], izq: [-0.8, 1.7, 0.4] });
  paco.cara('risa', habla(paco, t));
  llavero.visible = true;
  llavero.position.set(2.08, 1.2 + 1.55 * s + 0.17, 2.52);
  llavero.rotation.set(1.35, 0, Math.sin(t * 12) * 0.3);
  llavero.scale.setScalar(1.15);
  relleno.position.set(1.2, 2.5, 4.2);
  relleno.color.set(0xffe9c4);
  relleno.intensity = 1.6;
  cam(k, [1.5, 2.0, 7.3], [1.65, 2.15, 6.2], [1.7, 2.1, 2.0], undefined, 46, 42);
});
// 12 y 13 · la explicación
function escenaLab(t) {
  interior(0xdfe8ff, '#1a2140', 0, 80, 0.35);
  sol.intensity = 0.05;
}
plano(L.truco.t0 - 0.12, (t, k) => {
  escenaLab(t);
  lab.aro.visible = false;
  lab.una.visible = true;
  focoR.position.set(-2.1, 2.3, 80.4);
  lab.una.position.set(-2.1, 2.3, 0.4);
  focoR.target.position.set(0.3, 0.2, 80);
  Object.assign(focoR, { angle: 0.85, penumbra: 0.25, distance: 14, intensity: 2.3 });
  focoR.color.set(0xfff0cc);
  cam(k, [2.0, 6.0, 87.8], [0.9, 7.0, 87.0], [0.7, 1.0, 80], [0.95, 0.6, 80], 52, 52);
  const s = palabra('truco', 'sombra');
  extras.push(() => {
    texto('1 LUZ', W / 2, 360, 120, '#ffe14d', salta(k * 4));
    if (t > s) texto('= 1 SOMBRA NEGRA', W / 2, 500, 82, '#ff6b6b', salta((t - s) / 0.3));
  });
});
plano(L.linea.t0 - 0.03, (t, k) => {
  escenaLab(t);
  lab.aro.visible = true;
  lab.una.visible = false;
  const n = (t - L.linea.t0) / 0.17 + 2.5;
  anillo.forEach((s, i) => {
    const b = lab.bombillas[i];
    b.visible = n > i;
    s.position.set(b.position.x, b.position.y, b.position.z + 80);
    s.target.position.set(0, 0.2, 80);
    Object.assign(s, { angle: 0.8, penumbra: 0.7, distance: 12, intensity: n > i ? 0.27 : 0 });
    s.color.set(0xfff0cc);
  });
  cam(k, [0.2, 7.8, 85.6], [-1.7, 8.2, 84.6], [0.1, 0.9, 80], undefined, 50, 48);
  const d = palabra('linea', 'desaparecen');
  extras.push(() => {
    texto('MUCHAS LUCES', W / 2, 360, 104, '#ffe14d', salta(k * 5));
    if (t > palabra('linea', 'sombras') - 0.1) texto(t > d ? '= CASI SIN SOMBRA' : '= SOMBRAS…', W / 2, 500, 82, '#7dff9b', salta((t - palabra('linea', 'sombras') + 0.1) / 0.3));
  });
});
// 14a · Ramón paga
function mesa(t) {
  interior(0xffdcb0, '#3a0f1c', -80, 0, 1.15);
  relleno.position.set(-80, 2.4, 1.2);
  relleno.color.set(0xffb45e);
  relleno.intensity = 1.1 + 0.15 * Math.sin(t * 17);
}
plano(L.cena.t0 - 0.12, (t, k) => {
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
  cam(k, [-79.6, 3.0, 8.2], [-80.6, 2.6, 6.2], [-80, 1.8, 0], [-80.6, 1.95, 0], 48, 44);
});
// 14b · en el postre
plano(palabra('cena', 'en') - 0.08, (t, k) => {
  mesa(t);
  pon(ramon, -81.0, 0, -0.55, 0.65);
  pon(paco, -78.85, 0, -0.65, -0.55);
  const e = ease(k * 1.4);
  ramon.pose({ izq: [-0.3, 1.35, 0.7], der: [0.85, 1.4, 0.7], inclina: 0.12 + 0.2 * e, ladea: -0.22 * e });
  ramon.cara('duda');
  paco.pose({ izq: [-0.15, 1.45, 0.7] });
  paco.cara('feliz');
  cam(k, [-79.9, 2.5, 6.4], [-80.15, 2.35, 5.2], [-80.1, 1.9, 0], undefined, 48, 44);
});
// 15 · el enlace
plano(L.enlace.t0 - 0.12, (t, k) => {
  mesa(t);
  pon(ramon, -80.9, 0, -0.35, 0.18);
  ramon.pose({ izq: [-0.1, 1.55, 0.8], der: [0.35, 1.55, 0.8], inclina: 0.28, ladea: -0.12 });
  ramon.cara(t > L.enlace.t1 ? 'feliz' : 'triste', habla(ramon, t));
  cam(k, [-80.4, 2.45, 4.6], [-80.65, 2.35, 3.5], [-80.85, 2.05, 0], undefined, 42, 36);
});
// 16 · cierre
plano(datos.final - 0.05, (t, k) => {
  ambiente(1);
  cocheP.abre(1);
  luzTira(1);
  const a = -0.35 + k * 0.7;
  cam(1, [Math.sin(a) * 4.2, 5.2, Math.cos(a) * 4.2], [Math.sin(a) * 4.2, 5.2, Math.cos(a) * 4.2], [0, 1.9, 0], undefined, 52);
  extras.push(() => {
    const s = (d) => salta((t - datos.final - d) / 0.32);
    cx.fillStyle = 'rgba(5,8,20,.62)';
    cx.fillRect(0, 150, W, 560);
    texto('TIRA LED PARA EL', W / 2, 245, 66, '#fff', s(0));
    texto('MALETERO DELANTERO', W / 2, 335, 68, '#fff', s(0.05));
    texto('47,99 €', W / 2, 480, 150, '#ffe14d', s(0.2));
    texto('en Amazon · precio del 30/11', W / 2, 590, 42, '#fff', s(0.25));
    texto('Model Y Juniper y Model 3 Highland*', W / 2, 660, 40, '#cfe0ff', s(0.3));
    cx.fillStyle = 'rgba(5,8,20,.72)';
    cx.fillRect(0, 1210, W, 350);
    texto('Enlace en la descripción', W / 2, 1275, 58, '#fff', s(0.4));
    texto('chollesla.es', W / 2, 1370, 76, '#ff5a5f', s(0.5));
    texto('*Según el vendedor. Elige tu modelo.', W / 2, 1450, 32, '#cfd6e8', 1);
    texto('En calidad de Afiliado de Amazon, obtengo ingresos', W / 2, 1495, 30, '#cfd6e8', 1);
    texto('por las compras adscritas que cumplen los requisitos.', W / 2, 1535, 30, '#cfd6e8', 1);
  });
});

PLANOS.sort((a, b) => a.a - b.a);
window.PLANOS = PLANOS.map((p) => p.a);
window.DURACION = datos.dur;
window.FPS = FPS;

function reinicia() {
  paco.g.visible = ramon.g.visible = lint.g.visible = llavero.visible = ojosCueva.visible = rollo.visible = false;
  llavero.rotation.set(0, 0.6, 0);
  llavero.scale.setScalar(1.15);
  cocheP.abre(0);
  cocheR.abre(0);
  cocheP.goma.visible = true;
  gomaSuelta.visible = false;
  gomaResto.visible = false;
  tira.pon(0);
  focoR.intensity = 0;
  anillo.forEach((s) => (s.intensity = 0));
  relleno.intensity = 0;
  relleno.color.set(0xffffff);
  cena.cuenta.visible = false;
  calle.g.visible = cocheP.g.visible = cocheR.g.visible = true;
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
  for (const [cuando, fuerza] of [[palabra('foco', 'foco') + 0.1, 0.07], [palabra('sombra', 'foco'), 0.08], [palabra('cegado', 'rebota'), 0.16]]) {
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
  if (t < datos.final) {
    subtitulo(t);
    cx.font = `900 30px ${FUENTE}`;
    cx.textAlign = 'left';
    cx.textBaseline = 'middle';
    cx.fillStyle = 'rgba(0,0,0,.55)';
    cx.beginPath();
    cx.roundRect(36, 168, 258, 56, 28);
    cx.fill();
    cx.fillStyle = '#fff';
    cx.fillText('PUBLICIDAD', 56, 198);
  }
};
window.foto = (n, calidad = 0.93) => {
  window.fotograma(n);
  return salida.toDataURL('image/jpeg', calidad).slice(23);
};
window.LISTO = true;
