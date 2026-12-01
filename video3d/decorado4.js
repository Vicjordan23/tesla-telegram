// Episodio 4 (Nochebuena): salón, mesa, langostinos, polvorones, atasco nevado, ciudad, microondas y reno.
import * as THREE from 'three';
import { toon, malla } from './personaje.js';
import { caja, cartel, azar } from './decorado.js';

const luz = (r, g, b, extra = {}) => new THREE.MeshBasicMaterial({ color: new THREE.Color(r, g, b), ...extra });
const cil = (r1, r2, h, color, x = 0, y = 0, z = 0, s = 24) =>
  malla(new THREE.CylinderGeometry(r1, r2, h, s), toon(color), x, y, z);
const bola = (r, mat, x, y, z, sombra = true) => malla(new THREE.SphereGeometry(r, 18, 12), mat, x, y, z, sombra);
const COLORES = [[2.3, 1.6, 0.4], [2.2, 0.35, 0.3], [0.35, 1.3, 2.3], [0.5, 2.0, 0.5]];

// Árbol de Navidad: g.pinta(t, encendido)
function abeto() {
  const g = new THREE.Group();
  g.add(cil(0.2, 0.24, 0.6, 0x6b4426, 0, 0.3, 0));
  const bombillas = [];
  [[1.35, 1.5, 1.2], [1.08, 1.35, 2.05], [0.8, 1.2, 2.85], [0.5, 0.95, 3.55]].forEach(([r, h, y], n) => {
    g.add(malla(new THREE.ConeGeometry(r, h, 18), toon(n % 2 ? 0x2c7a3c : 0x23683a), 0, y, 0));
    for (let i = 0; i < 11 - n; i++) {
      const a = (i / (11 - n)) * Math.PI * 2 + n, k = 0.74;
      const rr = r * k + 0.05;
      const b = bola(0.07, luz(1, 1, 1), Math.cos(a) * rr, y - h / 2 + h * (1 - k) + 0.04, Math.sin(a) * rr, false);
      bombillas.push({ b, c: (i + n) % 4, f: i * 1.7 + n });
      g.add(b);
    }
  });
  const estrella = malla(new THREE.OctahedronGeometry(0.24), luz(2.6, 1.9, 0.4), 0, 4.22, 0, false);
  estrella.scale.z = 0.4;
  g.add(estrella);
  g.pinta = (t, on = 1) => {
    for (const { b, c, f } of bombillas) {
      const v = on * (0.65 + 0.35 * Math.sin(t * 4 + f)) + 0.04;
      b.material.color.setRGB(...COLORES[c].map((x) => x * v));
    }
    estrella.material.color.setRGB(2.6 * on + 0.15, 1.9 * on + 0.12, 0.4 * on + 0.04);
  };
  g.pinta(0);
  return g;
}

// copos que caen: devuelve Points con p.pon(t)
function nieve(n, ancho, alto, fondo, tam) {
  const base = [];
  for (let i = 0; i < n; i++) base.push([(azar() - 0.5) * ancho, azar() * alto, (azar() - 0.5) * fondo, 0.5 + azar()]);
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(new Float32Array(n * 3), 3));
  const c = document.createElement('canvas');
  c.width = c.height = 64;
  const x = c.getContext('2d');
  x.fillStyle = '#fff';
  x.beginPath();
  x.arc(32, 32, 26, 0, Math.PI * 2);
  x.fill();
  const p = new THREE.Points(geo, new THREE.PointsMaterial({ color: 0xffffff, size: tam, map: new THREE.CanvasTexture(c), transparent: true, depthWrite: false }));
  p.frustumCulled = false;
  p.pon = (t) => {
    const a = geo.attributes.position;
    base.forEach(([bx, by, bz, v], i) => {
      const y = ((by - t * v * 0.9) % alto + alto) % alto;
      a.setXYZ(i, bx + Math.sin(t * v + i) * 0.18, y, bz);
    });
    a.needsUpdate = true;
  };
  p.pon(0);
  return p;
}

export function salon() {
  const g = new THREE.Group();
  const suelo = malla(new THREE.PlaneGeometry(40, 30), toon(0x8a5a36), 0, 0, 0, false);
  suelo.rotation.x = -Math.PI / 2;
  g.add(suelo);
  for (let x = -12; x <= 12; x += 0.9) g.add(caja(0.03, 0.01, 22, 0x6f4528, x, 0.006, 0, 0.003));
  g.add(caja(36, 16, 0.3, 0x8e2f34, 0, 8, -5.4, 0.02), caja(36, 0.3, 0.36, 0xf2e3c6, 0, 1.15, -5.36, 0.05), caja(36, 1.1, 0.32, 0x6b2227, 0, 0.55, -5.37, 0.02));
  // ventana con noche y nieve
  const v = new THREE.Group();
  v.position.set(0.75, 3.7, -5.18);
  v.add(caja(2.7, 2.5, 0.08, 0xf2e3c6, 0, 0, 0, 0.05));
  v.add(malla(new THREE.PlaneGeometry(2.4, 2.2), luz(0.03, 0.06, 0.17), 0, 0, 0.06, false));
  v.add(caja(0.08, 2.2, 0.04, 0xf2e3c6, 0, 0, 0.1, 0.01), caja(2.4, 0.08, 0.04, 0xf2e3c6, 0, 0, 0.1, 0.01));
  v.add(bola(0.22, luz(1.3, 1.35, 1.5), 0.7, 0.62, 0.08, false));
  const copos = nieve(70, 2.3, 2.1, 0.01, 0.06);
  copos.position.set(0, -1.05, 0.085);
  v.add(copos);
  g.add(v);
  // guirnalda
  const luces = [];
  for (let i = 0; i <= 30; i++) {
    const x = -4.5 + i * 0.3;
    const y = 5.75 - 0.28 * Math.abs(Math.sin((i / 30) * Math.PI * 3));
    const b = bola(0.075, luz(1, 1, 1), x, y, -5.15, false);
    luces.push(b);
    g.add(b, bola(0.13, toon(0x23683a), x, y + 0.1, -5.24, false));
  }
  const arbol = abeto();
  arbol.position.set(-2.45, 0, -3.9);
  arbol.scale.setScalar(1.05);
  g.add(arbol);
  const cuadro = cartel('FELIZ\nNAVIDAD', 1.5, 1.0, '#14532d', '#ffe9a8', 150);
  cuadro.position.set(3.35, 3.6, -5.16);
  g.add(caja(1.66, 1.16, 0.05, 0xc99a3a, 3.35, 3.6, -5.22, 0.03), cuadro);
  g.pinta = (t, on = 1) => {
    arbol.pinta(t, on);
    copos.pon(t);
    luces.forEach((b, i) => {
      const k = on * (0.7 + 0.3 * Math.sin(t * 5 + i * 2.1)) + 0.04;
      b.material.color.setRGB(...COLORES[i % 4].map((c) => c * k));
    });
  };
  g.pinta(0);
  return g;
}

function langostino(x, y, z, ry) {
  const l = new THREE.Group();
  const c = malla(new THREE.TorusGeometry(0.13, 0.052, 8, 18, Math.PI * 1.35), toon(0xff7a4d));
  c.rotation.x = -Math.PI / 2;
  const cola = malla(new THREE.ConeGeometry(0.07, 0.13, 8), toon(0xd9452a), -0.09, 0, 0.11);
  cola.rotation.set(Math.PI / 2, 0, 0.9);
  l.add(c, cola);
  l.position.set(x, y, z);
  l.rotation.y = ry;
  return l;
}
export function langostinoSuelto() {
  const g = new THREE.Group();
  const l = langostino(0, 0, 0, 0);
  l.rotation.set(Math.PI / 2, 0, 0.5);
  l.scale.setScalar(1.5);
  g.add(l);
  return g;
}
export function polvoron() {
  const g = new THREE.Group();
  g.add(cil(0.13, 0.13, 0.13, 0xf6f0dc, 0, 0, 0), cil(0.135, 0.135, 0.05, 0xc9403a, 0, 0, 0));
  for (const k of [-1, 1]) {
    const p = malla(new THREE.ConeGeometry(0.09, 0.12, 8), toon(0xf6f0dc), 0.17 * k, 0, 0);
    p.rotation.z = (Math.PI / 2) * k;
    g.add(p);
  }
  return g;
}

export function mesaNavidad() {
  const g = new THREE.Group();
  g.add(caja(4.1, 0.12, 1.35, 0xf7f3ea, 0, 1.1, 0, 0.05), caja(4.14, 0.5, 1.39, 0xb81f2e, 0, 0.82, 0, 0.06));
  for (const x of [-1.8, 1.8]) for (const z of [-0.5, 0.5]) g.add(cil(0.07, 0.07, 0.62, 0x5a3a22, x, 0.3, z, 10));
  g.add(cil(0.62, 0.55, 0.05, 0xdfe3ea, 0, 1.19, 0.12));
  for (let i = 0; i < 17; i++) {
    const a = i * 2.4, r = 0.42 * Math.sqrt(i / 17);
    g.add(langostino(Math.cos(a) * r, 1.25 + (i < 6 ? 0.08 : 0), 0.12 + Math.sin(a) * r * 0.7, a * 1.3));
  }
  g.add(cil(0.3, 0.27, 0.05, 0xd9b45a, -1.45, 1.19, 0.18));
  [[-1.58, 0.1], [-1.32, 0.14], [-1.46, 0.3]].forEach(([x, z], i) => {
    const p = polvoron();
    p.position.set(x, 1.28 + (i === 1 ? 0.03 : 0), z);
    p.rotation.y = i * 1.1;
    g.add(p);
  });
  for (const x of [-0.95, 0.95, 1.65]) {
    g.add(cil(0.02, 0.02, 0.24, 0xcfe8f4, x, 1.28, 0.25, 8), cil(0.12, 0.05, 0.22, 0xf3c95c, x, 1.5, 0.25, 14), cil(0.09, 0.1, 0.02, 0xcfe8f4, x, 1.17, 0.25, 14));
  }
  g.add(cil(0.04, 0.05, 0.5, 0xf4ead2, 1.35, 1.41, -0.2, 12));
  const llama = malla(new THREE.ConeGeometry(0.05, 0.16, 10), luz(2.6, 1.3, 0.25), 1.35, 1.75, -0.2, false);
  g.add(llama);
  g.vela = (t) => llama.scale.set(1, 0.85 + 0.25 * Math.abs(Math.sin(t * 9)), 1);
  return g;
}

function pino(x, z, s) {
  const a = new THREE.Group();
  a.add(cil(0.18, 0.22, 0.7, 0x4a3222, 0, 0.35, 0));
  for (const [r, h, y] of [[1.2, 1.5, 1.3], [0.9, 1.3, 2.1], [0.6, 1.1, 2.8]]) {
    a.add(malla(new THREE.ConeGeometry(r, h, 12), toon(0x1f4d3c), 0, y, 0), malla(new THREE.ConeGeometry(r * 0.55, h * 0.45, 12), toon(0xdfeaf7), 0, y + h * 0.3, 0));
  }
  a.position.set(x, 0, z);
  a.scale.setScalar(s);
  return a;
}

// Exterior nevado de noche (atasco y reno). g.pon(t)
export function nevada() {
  const g = new THREE.Group();
  const suelo = malla(new THREE.CircleGeometry(70, 48), toon(0xc4d3ea), 0, 0, 0);
  suelo.rotation.x = -Math.PI / 2;
  g.add(suelo);
  for (const [x, z, s] of [[-6, -13, 1.5], [-9.5, -8, 1.3], [6.5, -14, 1.7], [10, -9, 1.2], [-2, -19, 2], [3, -22, 2.2]]) g.add(pino(x, z, s));
  for (let i = 0; i < 26; i++) {
    const m = bola(0.5 + azar() * 0.7, toon(0xd3e0f3), (azar() - 0.5) * 26, 0, -3 - azar() * 13);
    if (Math.abs(m.position.x) < 4) m.position.x += m.position.x < 0 ? -4 : 4;
    m.scale.y = 0.35;
    g.add(m);
  }
  const copos = nieve(900, 18, 9, 16, 0.075);
  g.add(copos);
  g.pon = (t) => copos.pon(t);
  return g;
}

// Bloque de hielo alrededor de un muñeco
export function hielo() {
  const g = new THREE.Group();
  const b = new THREE.Mesh(new THREE.BoxGeometry(1.75, 3.15, 1.35), new THREE.MeshBasicMaterial({ color: 0x8fd6ff, transparent: true, opacity: 0.32, depthWrite: false }));
  b.position.y = 1.55;
  const borde = new THREE.LineSegments(new THREE.EdgesGeometry(b.geometry), new THREE.LineBasicMaterial({ color: 0xe8fbff }));
  borde.position.copy(b.position);
  g.add(b, borde);
  for (let i = 0; i < 9; i++) {
    const p = malla(new THREE.ConeGeometry(0.07, 0.25 + azar() * 0.3, 6), luz(0.75, 0.95, 1.15), -0.8 + i * 0.2, 2.98, 0.7, false);
    p.rotation.x = Math.PI;
    g.add(p);
  }
  return g;
}

// Ciudad de noche: g.apaga(f 0..1) deja a oscuras los edificios de izquierda a derecha
export function ciudad() {
  const g = new THREE.Group();
  const suelo = malla(new THREE.CircleGeometry(60, 48), toon(0x2b3347), 0, 0, 0);
  suelo.rotation.x = -Math.PI / 2;
  g.add(suelo);
  const edificios = [];
  const geo = new THREE.PlaneGeometry(0.26, 0.34);
  for (let i = 0; i < 15; i++) {
    const w = 1.3 + azar() * 0.6, h = 2.4 + azar() * 3.4;
    const x = -8.4 + i * 1.2, z = -8 - (i % 3) * 1.8;
    const e = new THREE.Group();
    e.position.set(x, 0, z);
    e.add(caja(w, h, 1.2, [0x3a4670, 0x4a3f6b, 0x2f5470][i % 3], 0, h / 2, 0, 0.05));
    const vent = new THREE.MeshBasicMaterial({ color: 0xffffff });
    for (let y = 0.5; y < h - 0.3; y += 0.58) {
      for (let k = -w / 2 + 0.28; k < w / 2 - 0.15; k += 0.42) {
        if (azar() < 0.8) e.add(malla(geo, vent, k, y, 0.62, false));
      }
    }
    edificios.push({ vent, x });
    g.add(e);
  }
  g.apaga = (f) => {
    for (const { vent, x } of edificios) {
      if ((x + 8.5) / 17 < f) vent.color.setRGB(0.03, 0.04, 0.08);
      else vent.color.setRGB(0.88, 0.62, 0.24);
    }
  };
  g.apaga(0);
  return g;
}

// Microondas gigante con plato giratorio. g.plato es donde se pone el coche.
export function microondas() {
  const g = new THREE.Group();
  const c = 0xd7dbe4;
  g.add(caja(4.5, 0.3, 2.2, c, 0, 0.55, 0), caja(4.5, 0.3, 2.2, c, 0, 3.35, 0), caja(0.3, 2.8, 2.2, c, -2.1, 1.95, 0), caja(0.9, 2.8, 2.2, c, 1.8, 1.95, 0));
  g.add(caja(3.4, 2.7, 0.12, 0xb98a3a, -0.4, 1.95, -1.05, 0.02));
  g.add(malla(new THREE.PlaneGeometry(3.2, 2.45), luz(0.95, 0.6, 0.16), -0.4, 1.95, -0.97, false));
  const reloj = cartel('1:00', 0.66, 0.3, '#06130a', '#6dff8a', 360);
  reloj.position.set(1.8, 2.85, 1.12);
  g.add(reloj);
  for (let i = 0; i < 3; i++) {
    const mando = cil(0.14, 0.14, 0.08, 0x555b6b, 1.8, 2.25 - i * 0.45, 1.12);
    mando.rotation.x = Math.PI / 2;
    g.add(mando);
  }
  for (const x of [-1.9, 1.9]) g.add(cil(0.18, 0.18, 0.45, 0x23252c, x, 0.22, 0.6));
  const plato = new THREE.Group();
  plato.position.set(-0.4, 0.74, 0);
  plato.add(cil(1.2, 1.2, 0.08, 0xbfe6ff, 0, 0, 0, 48));
  g.add(plato);
  g.plato = plato;
  return g;
}

// Reno hinchable gigante con luces: g.pinta(t, on)
export function reno() {
  const g = new THREE.Group();
  const piel = toon(0xa8622f), clara = toon(0xf1d2a8);
  const parte = (r, mat, x, y, z, sx = 1, sy = 1, sz = 1) => {
    const m = bola(r, mat, x, y, z);
    m.scale.set(sx, sy, sz);
    g.add(m);
    return m;
  };
  parte(1.15, piel, 0, 1.75, -0.2, 1, 1.05, 0.9);
  parte(0.75, clara, 0, 1.6, 0.55, 0.85, 1, 0.5);
  parte(0.85, piel, 0, 3.45, 0.15);
  parte(0.5, clara, 0, 3.15, 0.8, 1.1, 0.8, 0.8);
  parte(0.22, luz(2.8, 0.15, 0.1), 0, 3.3, 1.25);
  for (const k of [-1, 1]) {
    parte(0.17, toon(0xffffff), 0.32 * k, 3.7, 0.86);
    parte(0.08, new THREE.MeshBasicMaterial({ color: 0x0b0b10 }), 0.32 * k, 3.7, 1.02);
    parte(0.3, piel, 0.9 * k, 3.75, 0.1, 1.3, 0.5, 0.4);
    parte(0.38, piel, 0.65 * k, 0.45, 0.35, 1, 1.4, 1);
    parte(0.3, piel, 1.15 * k, 1.9, 0.35, 0.7, 1.7, 0.8).rotation.z = 0.5 * k;
    for (const [x, y, l, a] of [[0.5, 4.5, 0.95, -0.35], [0.9, 4.75, 0.65, -1.15], [0.55, 5.05, 0.55, 0.45]]) {
      const c = malla(new THREE.CapsuleGeometry(0.09, l, 6, 10), toon(0xe0b057), x * k, y, 0.05);
      c.rotation.z = a * k;
      g.add(c);
    }
  }
  const bombillas = [];
  const poner = (x, y, z) => {
    const b = bola(0.07, luz(1, 1, 1), x, y, z, false);
    bombillas.push(b);
    g.add(b);
  };
  for (let i = 0; i < 150; i++) {
    const a = azar() * Math.PI * 2, h = Math.acos(2 * azar() - 1);
    const cabeza = i < 55;
    const r = cabeza ? 0.9 : 1.2;
    const x = r * Math.sin(h) * Math.cos(a), y = r * Math.cos(h), z = Math.abs(r * Math.sin(h) * Math.sin(a));
    if (cabeza && Math.abs(x) < 0.6 && y < 0.4 && z > 0.55) continue; // despeja la cara
    poner(x, (cabeza ? 3.45 : 1.75) + y * (cabeza ? 1 : 1.05), (cabeza ? 0.15 : -0.2) + z * (cabeza ? 1 : 0.9));
  }
  for (const k of [-1, 1]) for (let i = 0; i < 8; i++) poner((0.35 + i * 0.09) * k, 4.2 + i * 0.13, 0.17);
  g.pinta = (t, on = 1) => bombillas.forEach((b, i) => {
    const v = on * (0.75 + 0.25 * Math.sin(t * 8 + i * 1.3)) + 0.04;
    b.material.color.setRGB(...COLORES[i % 4].map((c) => c * v));
  });
  g.pinta(0);
  return g;
}
