// Montaje: planos, cámara, luces, acción y rótulos. window.fotograma(n) es determinista.
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { Muneco } from './personaje.js';
import { marca } from './marca.js';
import * as N from './decorado5.js';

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
const cieloU = { arriba: { value: new THREE.Color(0x070c24) }, abajo: { value: new THREE.Color(0x2b3d70) } };
const cielo = new THREE.Mesh(new THREE.SphereGeometry(150, 32, 16), new THREE.ShaderMaterial({
  side: THREE.BackSide, depthWrite: false, uniforms: cieloU,
  vertexShader: 'varying vec3 p; void main(){p=position; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader: 'uniform vec3 arriba; uniform vec3 abajo; varying vec3 p; void main(){float h=clamp(normalize(p).y*2.6,0.,1.); gl_FragColor=vec4(mix(abajo,arriba,pow(h,.7)),1.);\n#include <colorspace_fragment>\n}',
}));
escena.add(cielo);

// ---------- luces ----------
const hemi = new THREE.HemisphereLight(0xd4ddff, 0x3a3f5a, 1.15);
const sol = new THREE.DirectionalLight(0xe8eeff, 1.35);
sol.castShadow = true;
sol.shadow.mapSize.set(2048, 2048);
Object.assign(sol.shadow.camera, { left: -14, right: 14, top: 14, bottom: -14, far: 80 });
sol.shadow.bias = -0.0006;
sol.shadow.normalBias = 0.03;
sol.position.set(3, 10, 9);
const relleno = new THREE.PointLight(0xffffff, 0, 11, 1);
escena.add(hemi, sol, sol.target, relleno);

// ---------- escenarios ----------
const parking = N.aparcamiento();
const coche = N.lateral();
const delante = N.panelDelantero();
const detras = N.panelTrasero();
escena.add(parking, coche, delante, detras);
const paco = new Muneco({ cuerpo: 0x1fb6a6, gorro: 0xffc43d, logo: true });
const ramon = new Muneco({ cuerpo: 0xf47b20, gorro: 0x33384a, bigote: true, ancho: 1.22 });
const suegra = new Muneco({ cuerpo: 0x8e5bd6, gorro: 0xd9dbe6 });
escena.add(paco.g, ramon.g, suegra.g);

// ---------- utilidades ----------
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const ease = (v) => { v = clamp(v); return v * v * (3 - 2 * v); };
const salta = (v) => { v = clamp(v); const c = 1.9; return v <= 0 ? 0 : 1 + (c + 1) * (v - 1) ** 3 + c * (v - 1) ** 2; };
const mix = (a, b, k) => a + (b - a) * k;
const v3 = (a, b, k) => [mix(a[0], b[0], k), mix(a[1], b[1], k), mix(a[2], b[2], k)];
const limpia = (w) => w.toLowerCase().replace(/[¿?¡!.,:;…]/g, '');
const palabra = (id, trozo, n = 0) => {
  const c = L[id].palabras.filter((p) => limpia(p.w) === trozo);
  return (c[n] || c[0] || L[id].palabras[0]).t;
};

function habla(quien, t) {
  const voz = quien === ramon ? 'ramon' : quien === paco ? 'paco' : null;
  const l = datos.lineas.find((x) => x.voz === voz && t >= x.t0 && t <= x.t1);
  return l ? 0.55 + 0.45 * Math.abs(Math.sin(t * 22)) : 0;
}
function actor(m, t, { x, z, y = 0, ry = 0, pose = {}, cara = 'feliz' }) {
  m.g.visible = true;
  m.g.position.set(x, y, z);
  m.g.rotation.set(0, ry, 0);
  m.pose(pose);
  m.cara(cara, habla(m, t));
}
function cam(k, de, a, miraDe, miraA = miraDe, fov = 50, fovA = fov) {
  const e = ease(k);
  camara.position.set(...v3(de, a, e));
  camara.fov = mix(fov, fovA, e);
  camara.lookAt(...v3(miraDe, miraA, e));
  camara.updateProjectionMatrix();
  camara.updateMatrixWorld();
}
function ver(...cosas) {
  for (const o of [parking, coche, delante, detras]) o.visible = false;
  for (const o of cosas) o.visible = true;
}
// exterior: aparcamiento con el coche (puertas d, tr)
function fuera(d = 0, tr = 0) {
  ver(parking, coche);
  coche.abre(d, tr);
  hemi.color.setHex(0xf0e8ee);
  hemi.intensity = 1.25;
  sol.intensity = 1.4;
  relleno.position.set(-0.8, 3.2, 2.2);
  relleno.color.setHex(0xffd2a0);
  relleno.intensity = 1.45;
}
function dentroDelCoche(t, golpe = true) {
  const m = golpe ? Math.sin(t * 15) : 0;
  actor(ramon, t, { x: -1.3, z: -0.85, y: 0.1, ry: 0.05, cara: 'sorpresa', pose: { izq: [-0.62, 1.95 + 0.22 * m, 0.62], der: [0.62, 1.95 - 0.22 * m, 0.62] } });
}
function primerPlano(panel) {
  ver(panel);
  hemi.intensity = 1.25;
  sol.intensity = 1.5;
  relleno.position.set(-1.2, 3.6, 2.4);
  relleno.color.setHex(0xfff1dc);
  relleno.intensity = 0.55;
}

// ---------- rótulos 2D ----------
let extras = [];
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
function panel(x, y, w, h, color = 'rgba(8,12,30,.9)', r = 38) {
  cx.fillStyle = color;
  cx.beginPath();
  cx.roundRect(x, y, w, h, r);
  cx.fill();
}
function proyecta(p) {
  const v = new THREE.Vector3(...p).project(camara);
  return [(v.x * 0.5 + 0.5) * W, (-v.y * 0.5 + 0.5) * H];
}
function anillo(p, t, desde, radio = 90, color = '#ffe14d') {
  if (t < desde) return;
  const [x, y] = proyecta(p);
  cx.save();
  cx.strokeStyle = color;
  cx.lineWidth = 14;
  cx.beginPath();
  cx.arc(x, y, Math.max(1, radio * salta((t - desde) / 0.3) * (1 + 0.06 * Math.sin(t * 9))), 0, Math.PI * 2);
  cx.stroke();
  cx.restore();
}
function flecha(p, dx, dy, t, desde, color = '#ffe14d') {
  if (t < desde) return;
  const [x, y] = proyecta(p);
  const m = 22 * Math.sin(t * 8);
  const largo = Math.hypot(dx, dy), ux = dx / largo, uy = dy / largo;
  cx.save();
  cx.translate(x + ux * m, y + uy * m);
  cx.rotate(Math.atan2(uy, ux));
  const s = salta((t - desde) / 0.3);
  cx.scale(s, s);
  cx.fillStyle = color;
  cx.strokeStyle = '#08080c';
  cx.lineWidth = 12;
  cx.beginPath();
  cx.moveTo(0, -28); cx.lineTo(largo - 70, -28); cx.lineTo(largo - 70, -68); cx.lineTo(largo, 0);
  cx.lineTo(largo - 70, 68); cx.lineTo(largo - 70, 28); cx.lineTo(0, 28); cx.closePath();
  cx.stroke();
  cx.fill();
  cx.restore();
}
const orientativo = () => texto('Esquema orientativo · mira tu manual', W / 2, 1520, 40, '#cfd6e8', 1);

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
  if (c) texto(c.txt, W / 2, 1330, 94, '#fff', 0.82 + 0.18 * salta((t - c.t + 0.03) / 0.14), 930);
}

// ---------- planos ----------
const PLANOS = [];
const plano = (a, fn) => PLANOS.push({ a, fn });

// 1 · encerrado
plano(0, (t, k) => {
  fuera();
  dentroDelCoche(t);
  cam(k, [-0.2, 3.1, 9.6], [-0.8, 2.9, 7.6], [-0.8, 2.2, 0], [-1.15, 2.3, 0], 50, 48);
  extras.push(() => {
    rotulo(t, 0.05, '⚠️ TU TESLA SIN BATERÍA', 420, 80, '#ff5252');
    rotulo(t, palabra('gancho', 'contigo') - 0.05, 'Y TÚ DENTRO', 540, 100, '#fff');
  });
});
plano(palabra('gancho', 'sabes') - 0.12, (t, k) => {
  fuera();
  dentroDelCoche(t, false);
  cam(k, [-0.9, 2.75, 6.0], [-1.15, 2.65, 5.0], [-1.25, 2.35, 0], undefined, 46, 42);
  extras.push(() => rotulo(t, palabra('gancho', 'sabes') - 0.05, '¿SABES SALIR?', 440, 118, '#ffe14d'));
});
// 2 · el botón no responde
plano(L.boton.t0 - 0.1, (t, k) => {
  primerPlano(delante);
  const pulsa = Math.max(0, Math.sin(t * 14));
  delante.tira(0);
  delante.pulsa(pulsa);
  actor(ramon, t, { x: 1.75, z: 1.2, y: -0.2, ry: -0.55, cara: 'enfado', pose: { izq: [-0.75, 2.95 + 0.06 * pulsa, -0.45 - 0.12 * pulsa], der: [0.55, 1.0, 0.1] } });
  cam(k, [0.7, 3.4, 8.6], [0.8, 3.2, 7.4], [0.5, 2.5, 0], undefined, 46, 43);
  extras.push(() => {
    anillo(delante.puntos.boton, t, L.boton.t0 + 0.15, 85, '#ff5252');
    rotulo(t, L.boton.t0 + 0.4, '❌ NO RESPONDE', 440, 104, '#ff5252');
  });
});
plano(palabra('boton', 'voy') - 0.1, (t, k) => {
  fuera();
  const m = Math.sin(t * 17);
  actor(ramon, t, { x: -1.3, z: -0.75, y: 0.1, ry: 0.05, cara: 'enfado', pose: { izq: [-0.7, 1.7, 0.5], der: [0.45, 2.9 + 0.15 * m, 0.55], inclina: 0.06 } });
  cam(k, [-0.9, 2.75, 6.2], [-1.15, 2.65, 5.2], [-1.25, 2.35, 0], undefined, 48, 44);
  extras.push(() => rotulo(t, palabra('boton', 'romper') - 0.1, '¡NO LO ROMPAS! ✋', 440, 100, '#ffe14d'));
});
// 3 · la palanca de delante
plano(L.palanca.t0 - 0.1, (t, k) => {
  primerPlano(delante);
  const tira = ease((t - palabra('palanca', 'tira') - 0.1) / 0.5);
  delante.pulsa(0);
  delante.tira(tira);
  const gira = ease((t - palabra('palanca', 'palanca') + 0.45) / 0.55);
  cam(gira, [0.9, 3.5, 9.2], [-0.3, 3.15, 7.6], [0.75, 2.2, 0], [-0.35, 2.35, 0], 48, 43);
  extras.push(() => {
    const botones = palabra('palanca', 'botones') - 0.1;
    const pal = palabra('palanca', 'palanca') - 0.1;
    const sube = palabra('palanca', 'tira') - 0.05;
    rotulo(t, L.palanca.t0 + 0.05, 'PUERTA DELANTERA', 380, 92, '#9ff3ff');
    if (t < pal) {
      anillo(delante.puntos.ventanillas, t, botones, 200, '#ffffff');
      rotulo(t, botones, 'BOTONES DE LAS VENTANILLAS', 520, 58, '#fff');
    } else {
      anillo(delante.puntos.palanca, t, pal, 150);
      if (t < sube) rotulo(t, pal, 'LA PALANCA, JUSTO DELANTE', 520, 66, '#ffe14d');
      else rotulo(t, sube, 'TIRA HACIA ARRIBA ⬆️', 520, 80, '#ffe14d');
    }
    flecha([-1.65, 1.8, 0.5], 0, -330, t, sube);
    orientativo();
  });
});
// 4a · sale como un héroe
plano(L.heroe.t0 - 0.12, (t, k) => {
  const abre = ease((t - L.heroe.t0 + 0.1) / 0.6);
  fuera(abre, 0);
  const sale = ease((t - L.heroe.t0) / 0.9);
  actor(ramon, t, { x: mix(-1.3, -0.7, sale), z: mix(-0.85, 2.0, sale), ry: 0.1, cara: 'risa', pose: { izq: [-0.95, 2.75, 0.3], der: [0.95, 2.75, 0.3], inclina: -0.08 } });
  actor(suegra, t, { x: 1.3, z: -0.85, y: -0.05, ry: -0.05, cara: 'duda', pose: { izq: [-0.45, 1.5, 0.5], der: [0.45, 1.5, 0.5] } });
  cam(k, [-0.6, 3.1, 10.2], [-0.3, 2.9, 9.6], [-0.4, 2.1, 0], undefined, 50, 49);
  extras.push(() => rotulo(t, palabra('heroe', 'héroe') - 0.15, '¡LIBRE! 🦸', 430, 140, '#7dff9b'));
});
// 4b · la suegra sigue dentro
plano(palabra('heroe', 'pero') - 0.1, (t, k) => {
  fuera(1, 0);
  const m = Math.sin(t * 6);
  actor(suegra, t, { x: 1.3, z: -0.85, y: -0.05, ry: -0.05, cara: 'enfado', pose: { izq: [-0.45, 1.5, 0.5], der: [0.5, 2.55 + 0.12 * m, 0.6] } });
  cam(k, [0.7, 2.9, 7.4], [1.15, 2.7, 5.4], [1.1, 2.3, 0], [1.25, 2.35, 0], 48, 44);
  extras.push(() => rotulo(t, palabra('heroe', 'detrás') - 0.3, '¿Y LA SUEGRA? 👵', 430, 106, '#ffe14d'));
});
// 5 · el cable de detrás
plano(L.cable.t0 - 0.1, (t, k) => {
  primerPlano(detras);
  const quita = ease((t - palabra('cable', 'quita') - 0.05) / 0.55);
  const tira = ease((t - palabra('cable', 'tira') - 0.05) / 0.6);
  detras.pon(quita, tira);
  cam(k, [0.1, 4.6, 8.4], [-0.2, 4.1, 7.2], [0, 1.75, 0], [-0.2, 1.9, 0], 46, 43);
  extras.push(() => {
    const tapa = palabra('cable', 'tapa') - 0.1;
    const fondo = palabra('cable', 'fondo') - 0.1;
    const q = palabra('cable', 'quita') - 0.05;
    const ti = palabra('cable', 'tira') - 0.05;
    rotulo(t, L.cable.t0 + 0.05, 'PUERTA TRASERA', 370, 92, '#9ff3ff');
    rotulo(t, palabra('cable', 'muchos') - 0.1, 'en muchos modelos', 460, 52, '#fff');
    if (t < q) {
      anillo(detras.puntos.tapa, t, tapa, 170);
      rotulo(t, fondo, 'TAPA EN EL FONDO DEL HUECO', 560, 60, '#ffe14d');
    } else if (t < ti) {
      rotulo(t, q, '1 · QUITA LA TAPA', 560, 82, '#ffe14d');
    } else {
      rotulo(t, ti, '2 · TIRA HACIA DELANTE', 560, 76, '#ffe14d');
      flecha([-0.2, 2.75, 0.4], -360, 0, t, ti);
    }
    orientativo();
  });
});
// 6 · avisos
plano(L.ojo.t0 - 0.1, (t, k) => {
  fuera(1, 0);
  actor(paco, t, { x: 0.15, z: 2.4, ry: -0.05, cara: 'duda', pose: { izq: [-0.75, 1.0, 0.2], der: [0.75, 1.0, 0.2] } });
  cam(k, [0.2, 3.4, 10.6], [0.0, 3.2, 9.8], [0, 2.5, 0], undefined, 50, 49);
  extras.push(() => {
    const fila = (y, desde, icono, txt, color) => {
      if (t < desde) return;
      const s = salta((t - desde) / 0.3);
      cx.save();
      cx.translate(W / 2, y);
      cx.scale(s, s);
      panel(-480, -72, 960, 144);
      texto(icono, -390, 4, 76);
      texto(txt, 60, 2, 56, color, 1, 760);
      cx.restore();
    };
    rotulo(t, L.ojo.t0, '⚠️ OJO', 340, 120, '#ffb45e');
    fila(500, palabra('ojo', 'todos') - 0.15, '🚗', 'NO TODOS LO TIENEN', '#fff');
    fila(665, palabra('ojo', 'emergencias') - 0.2, '🆘', 'SOLO EN EMERGENCIAS', '#fff');
    fila(830, palabra('ojo', 'dañar') - 0.15, '🚪', 'PUEDE DAÑAR LA VENTANILLA', '#ffb45e');
  });
});
// 7 · búscalo en el manual
plano(L.manual.t0 - 0.1, (t, k) => {
  fuera(1, 0);
  actor(paco, t, { x: 0.55, z: 2.4, ry: -0.15, cara: 'chulo', pose: { izq: [-0.6, 0.95, 0.35], der: [0.8, 2.5 + 0.07 * Math.sin(t * 5), 0.35] } });
  cam(k, [0.7, 3.2, 8.8], [0.5, 3.05, 8.1], [0.3, 2.75, 0.5], undefined, 50, 48);
  extras.push(() => {
    const man = palabra('manual', 'manual') - 0.15;
    panel(80, 300, 920, 520);
    texto('📘 MANUAL DE TU TESLA', W / 2, 385, 66, '#9ff3ff', 1);
    texto('En la pantalla del coche o en tesla.com', W / 2, 470, 40, '#cfd6e8', 1);
    panel(150, 530, 780, 190, '#ffffff', 95);
    if (t <= man) texto('🔍 …', W / 2, 628, 90, '#ffe14d', 1 + 0.07 * Math.sin(t * 8));
    if (t > man) {
      texto('🔍 Apertura de las puertas', W / 2, 590, 48, '#ffe14d', salta((t - man) / 0.3), 700);
      texto('sin electricidad', W / 2, 665, 54, '#ffe14d', salta((t - man - 0.1) / 0.3), 700);
    }
    rotulo(t, palabra('manual', 'antes') - 0.1, 'HOY, NO EL DÍA DEL APURO', 775, 52, '#7dff9b');
  });
});
// 8a · la suegra sale
function tresFuera(t, extra = {}) {
  actor(ramon, t, { x: -1.25, z: 1.7, ry: 0.35, cara: 'triste', pose: { izq: [-0.6, 1.05, 0.2], der: [0.6, 1.15, 0.35] }, ...extra.ramon });
  actor(paco, t, { x: 0.15, z: 2.2, ry: -0.1, cara: 'feliz', ...extra.paco });
  actor(suegra, t, { x: 1.55, z: 1.4, ry: -0.35, cara: 'enfado', pose: { izq: [-0.5, 1.2, 0.5], der: [0.65, 1.6, 0.4] }, ...extra.suegra });
}
plano(L.suegra.t0 - 0.1, (t, k) => {
  const abre = ease((t - L.suegra.t0 + 0.1) / 0.5);
  fuera(1, abre);
  const sale = ease((t - L.suegra.t0) / 0.9);
  tresFuera(t, { suegra: { x: mix(1.3, 1.55, sale), z: mix(-0.85, 1.4, sale) } });
  cam(k, [0.2, 3.2, 10.6], [-0.1, 3.0, 9.4], [0.1, 1.9, 0.8], undefined, 50, 48);
});
plano(palabra('suegra', 'y') - 0.08, (t, k) => {
  fuera(1, 1);
  const e = ease(k * 1.4);
  tresFuera(t, { ramon: { x: -0.85, z: 2.1, ry: 0.65, cara: 'duda', pose: { izq: [-0.3, 1.35, 0.7], der: [0.85, 1.55, 0.7], inclina: 0.12 + 0.16 * e, ladea: -0.2 * e } }, paco: { x: 0.65, z: 2.1, ry: -0.5 }, suegra: { x: 2.1, z: 0.6 } });
  cam(k, [-0.1, 2.95, 9.4], [-0.2, 2.7, 8.3], [-0.1, 2.05, 1.7], undefined, 48, 45);
});
// 9 · el enlace
plano(L.enlace.t0 - 0.12, (t, k) => {
  fuera(1, 1);
  actor(ramon, t, { x: -0.75, z: 2.0, ry: 0.15, cara: t > L.enlace.t1 ? 'feliz' : 'triste', pose: { izq: [-0.15, 1.55, 0.8], der: [0.35, 1.55, 0.8], inclina: 0.22, ladea: -0.12 } });
  cam(k, [-0.5, 2.7, 7.4], [-0.65, 2.55, 6.5], [-0.6, 1.75, 2.0], undefined, 43, 40);
});
// 10 · resumen
plano(datos.final - 0.05, (t, k) => {
  fuera(1, 1);
  cam(k, [0.4, 3.4, 11.8], [-0.2, 3.3, 11.3], [0, 2.4, -1], undefined, 50, 50);
  extras.push(() => {
    const s = (d) => salta((t - datos.final - d) / 0.32);
    cx.fillStyle = `rgba(5,8,22,${0.84 * clamp((t - datos.final) / 0.5)})`;
    cx.fillRect(0, 262, W, 1390);
    texto('SIN BATERÍA EN TU TESLA', W / 2, 350, 74, '#ffe14d', s(0));
    texto('DELANTE', W / 2, 490, 62, '#9ff3ff', s(0.08));
    texto('Palanca delante de los', W / 2, 575, 54, '#fff', s(0.12));
    texto('botones: tira hacia arriba', W / 2, 645, 54, '#fff', s(0.16));
    texto('DETRÁS (si lo tiene)', W / 2, 780, 62, '#9ff3ff', s(0.2));
    texto('Quita la tapa del hueco', W / 2, 865, 54, '#fff', s(0.24));
    texto('y tira del cable hacia delante', W / 2, 935, 54, '#fff', s(0.28));
    texto('⚠️ Solo emergencias: puede dañar la ventanilla', W / 2, 1060, 42, '#ffb45e', s(0.32));
    texto('Los pasos cambian según modelo y año:', W / 2, 1140, 42, '#cfe0ff', s(0.36));
    texto('confírmalo en el manual de TU coche', W / 2, 1200, 42, '#cfe0ff', s(0.36));
    texto('Guía en la descripción', W / 2, 1350, 48, '#fff', s(0.42));
    texto('chollesla.es', W / 2, 1465, 108, '#ff5a5f', s(0.48) * (1 + 0.035 * Math.sin((t - datos.final) * 5)));
    texto('Chollesla no es una web oficial de Tesla.', W / 2, 1580, 30, '#cfd6e8', 1);
  });
});

PLANOS.sort((a, b) => a.a - b.a);
window.PLANOS = PLANOS.map((p) => p.a);
window.DURACION = datos.dur;
window.FPS = FPS;

function reinicia() {
  paco.g.visible = ramon.g.visible = suegra.g.visible = false;
  relleno.intensity = 0;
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
  for (const [cuando, fuerza] of [[0.1, 0.09], [palabra('boton', 'romper'), 0.1], [palabra('palanca', 'tira') + 0.35, 0.07], [palabra('cable', 'tira') + 0.4, 0.07]]) {
    const d = t - cuando;
    if (d > 0 && d < 0.4) {
      camara.position.x += Math.sin(t * 97) * fuerza * (1 - d / 0.4);
      camara.position.y += Math.cos(t * 83) * fuerza * (1 - d / 0.4);
    }
  }
  camara.updateProjectionMatrix();
  camara.updateMatrixWorld();
  brillo.strength = 0.4;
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
