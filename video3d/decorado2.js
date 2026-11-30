// Decorados del episodio 2: habitáculo con pantalla, carretera, ovejas, caja y demostración de reflejos.
import * as THREE from 'three';
import { toon, malla } from './personaje.js';
import { caja, cartel, azar } from './decorado.js';

const basico = (color, extra = {}) => new THREE.MeshBasicMaterial({ color, ...extra });
const hdr = (r, g, b) => new THREE.MeshBasicMaterial({ color: new THREE.Color(r, g, b) });

// ---------- pantalla dibujada ----------
export const PANT = { w: 2.3, h: 1.45, x: 0, y: 1.78, z: -0.72 };

function pantalla() {
  const c = document.createElement('canvas');
  c.width = 1024;
  c.height = 646;
  const x = c.getContext('2d');
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = 8;
  const marcas = Array.from({ length: 11 }, () => [90 + azar() * 840, 80 + azar() * 490, 38 + azar() * 34, azar() * 3]);
  // reflejo 0..1, huellas 0..1, limpio 0..1 (barrido de izquierda a derecha donde el mate ya está), desvio 0..1
  function pinta({ reflejo = 0, huellas = 0, limpio = 0, desvio = 0, t = 0 } = {}) {
    x.fillStyle = '#20304a';
    x.fillRect(0, 0, 1024, 646);
    x.fillStyle = '#2f5c48';
    for (const [a, b, w, h] of [[40, 40, 240, 190], [700, 60, 280, 220], [80, 400, 330, 200], [660, 420, 300, 180]]) {
      x.beginPath();
      x.roundRect(a, b, w, h, 50);
      x.fill();
    }
    x.lineCap = x.lineJoin = 'round';
    const camino = (pts, ancho, color) => {
      x.strokeStyle = color;
      x.lineWidth = ancho;
      x.beginPath();
      pts.forEach(([a, b], i) => (i ? x.lineTo(a, b) : x.moveTo(a, b)));
      x.stroke();
    };
    camino([[0, 330], [1024, 290]], 34, '#6f7f9c');
    camino([[510, 646], [505, 0]], 40, '#6f7f9c');
    camino([[270, 0], [330, 646]], 20, '#56657f');
    camino([[508, 580], [506, 312], [830, 298]], 30, '#2fb4ff');
    x.save();
    x.translate(508, 540 + Math.sin(t * 5) * 6);
    x.fillStyle = '#fff';
    x.beginPath();
    x.moveTo(0, -46);
    x.lineTo(34, 30);
    x.lineTo(0, 14);
    x.lineTo(-34, 30);
    x.closePath();
    x.fill();
    x.restore();
    x.fillStyle = '#0d1424';
    x.beginPath();
    x.roundRect(40, 36, 440, 130, 26);
    x.fill();
    x.fillStyle = desvio > 0.5 && Math.sin(t * 12) > -0.3 ? '#ffe14d' : '#fff';
    x.font = '900 62px "Arial Black", Arial';
    x.textBaseline = 'middle';
    x.fillText('➜ 300 m', 72, 85);
    x.font = '700 38px Arial';
    x.fillText('Desvío al pueblo', 74, 135);
    if (desvio > 0) {
      x.strokeStyle = `rgba(255,225,77,${desvio})`;
      x.lineWidth = 16;
      x.beginPath();
      x.arc(506, 305, 70 + Math.sin(t * 8) * 12, 0, Math.PI * 2);
      x.stroke();
    }
    const borde = limpio * 1124 - 50; // a la izquierda del borde ya hay protector mate
    x.save();
    x.beginPath();
    x.rect(Math.max(0, borde), 0, 1024, 646);
    x.clip();
    if (huellas > 0) {
      marcas.forEach(([a, b, r, g], i) => {
        if (i / marcas.length >= huellas) return;
        x.save();
        x.translate(a, b);
        x.rotate(g);
        x.fillStyle = 'rgba(235,240,255,.20)';
        x.beginPath();
        x.ellipse(0, 0, r * 0.75, r * 1.1, 0, 0, Math.PI * 2);
        x.fill();
        x.strokeStyle = 'rgba(255,255,255,.55)';
        x.lineWidth = 5;
        for (let k = 1; k <= 5; k++) {
          x.beginPath();
          x.ellipse(0, k * 2, (r * 0.75 * k) / 5.5, (r * 1.1 * k) / 5.5, 0, 0.35 * k, Math.PI * 2 - 0.2);
          x.stroke();
        }
        x.restore();
      });
    }
    if (reflejo > 0) {
      const g = x.createLinearGradient(0, 646, 1024, 0);
      g.addColorStop(0, `rgba(190,215,255,${0.25 * reflejo})`);
      g.addColorStop(0.42, `rgba(255,248,225,${0.92 * reflejo})`);
      g.addColorStop(0.6, `rgba(255,255,255,${0.98 * reflejo})`);
      g.addColorStop(1, `rgba(200,220,255,${0.5 * reflejo})`);
      x.fillStyle = g;
      x.fillRect(0, 0, 1024, 646);
      // la cara de Paco reflejada
      x.globalAlpha = 0.55 * reflejo;
      x.strokeStyle = '#34415f';
      x.lineWidth = 12;
      x.beginPath();
      x.arc(270, 420, 150, 0, Math.PI * 2);
      x.stroke();
      x.beginPath();
      x.arc(270, 390, 160, Math.PI * 1.15, Math.PI * 1.85);
      x.lineWidth = 34;
      x.stroke();
      x.fillStyle = '#34415f';
      for (const k of [-52, 52]) {
        x.beginPath();
        x.ellipse(270 + k, 400, 17, 24, 0, 0, Math.PI * 2);
        x.fill();
      }
      x.beginPath();
      x.arc(270, 480, 26, 0, Math.PI * 2);
      x.fill();
      x.globalAlpha = 1;
    }
    x.restore();
    if (limpio > 0) {
      x.fillStyle = 'rgba(200,210,225,.05)';
      x.fillRect(0, 0, Math.max(0, borde), 646);
      if (limpio < 0.995) {
        x.fillStyle = '#9ff3ff';
        x.fillRect(borde - 6, 0, 12, 646);
      }
    }
    tex.needsUpdate = true;
  }
  pinta();
  return { tex, pinta };
}

export function cristal(w = PANT.w, h = PANT.h) {
  const g = new THREE.Group();
  g.add(new THREE.Mesh(new THREE.PlaneGeometry(w, h), basico(0xaee6ff, { transparent: true, opacity: 0.14, depthWrite: false })));
  const canto = hdr(0.7, 1.5, 1.8);
  for (const [a, b, cw, ch] of [[0, h / 2, w, 0.025], [0, -h / 2, w, 0.025], [-w / 2, 0, 0.025, h], [w / 2, 0, 0.025, h]]) {
    const borde = new THREE.Mesh(new THREE.BoxGeometry(cw, ch, 0.02), canto);
    borde.position.set(a, b, 0);
    g.add(borde);
  }
  for (const [d, a] of [[-0.45, 0.11], [-0.2, 0.05]]) {
    const brillo = new THREE.Mesh(new THREE.PlaneGeometry(a, h * 0.8), basico(0xffffff, { transparent: true, opacity: 0.35, depthWrite: false }));
    brillo.position.set(d * w, 0, 0.004);
    brillo.rotation.z = -0.5;
    g.add(brillo);
  }
  return g;
}

// Habitáculo: +z es la parte de atrás (cámara), -z el parabrisas.
export function cabina() {
  const g = new THREE.Group();
  const frente = new THREE.Group();
  const fondo = new THREE.Group();
  g.add(frente, fondo);
  g.add(malla(new THREE.PlaneGeometry(90, 90).rotateX(-Math.PI / 2), toon(0x5cab52), 0, -0.9, -20, false));
  g.add(malla(new THREE.PlaneGeometry(9, 90).rotateX(-Math.PI / 2), toon(0x666b78), 0, -0.88, -30, false));
  g.add(caja(7.4, 0.1, 6.4, 0x23262e, 0, -0.05, 0.6, 0.03));
  // salpicadero, pantalla y volante
  frente.add(caja(7.2, 0.75, 0.9, 0x2b2f3a, 0, 0.62, -1.35, 0.2));
  frente.add(caja(7.2, 0.08, 0.1, 0xe8e2d4, 0, 0.82, -0.88, 0.03));
  const p = pantalla();
  frente.add(caja(PANT.w + 0.12, PANT.h + 0.12, 0.08, 0x0a0b10, PANT.x, PANT.y, PANT.z - 0.06, 0.04));
  const vidrio = new THREE.Mesh(new THREE.PlaneGeometry(PANT.w, PANT.h), basico(0xffffff, { map: p.tex }));
  vidrio.position.set(PANT.x, PANT.y, PANT.z);
  frente.add(vidrio, caja(0.35, 0.5, 0.2, 0x14161c, 0, 0.98, -0.95, 0.06));
  const volante = malla(new THREE.TorusGeometry(0.55, 0.075, 14, 40), toon(0x14151a), -1.85, 1.0, -0.55);
  volante.rotation.x = -0.35;
  volante.add(caja(1.0, 0.12, 0.08, 0x1d1f26, 0, 0, 0, 0.03), malla(new THREE.SphereGeometry(0.14, 16, 10), toon(0x2b2f3a)));
  frente.add(volante);
  // montantes y techo del parabrisas
  for (const k of [-1, 1]) {
    const m = caja(0.22, 3.6, 0.22, 0x1a1c24, 3.15 * k, 2.2, -1.5, 0.08);
    m.rotation.z = 0.2 * k;
    frente.add(m);
  }
  frente.add(caja(6.4, 0.3, 0.3, 0x1a1c24, 0, 4.05, -1.5, 0.1));
  // asientos y luneta
  for (const x of [-1.25, 1.25]) {
    fondo.add(caja(1.45, 1.7, 0.35, 0x3a3f4e, x, 0.95, 1.55, 0.22), caja(0.7, 0.42, 0.28, 0x3a3f4e, x, 2.05, 1.62, 0.12));
  }
  const atras = new THREE.Group();
  atras.add(caja(7.6, 1.35, 0.3, 0x20232c, 0, 0.55, 3.2, 0.1), caja(7.6, 0.45, 0.3, 0x20232c, 0, 3.85, 3.2, 0.1));
  for (const x of [-3.2, 0, 3.2]) atras.add(caja(0.28, 2.6, 0.3, 0x20232c, x, 2.4, 3.2, 0.1));
  fondo.add(atras);
  for (let i = 0; i < 26; i++) {
    const x = (i % 2 ? 1 : -1) * (6.5 + azar() * 9), z = 14 - azar() * 45, s = 0.7 + azar();
    const a = malla(new THREE.ConeGeometry(0.9 * s, 2.6 * s, 9), toon(0x2f8f5b), x, 0.4 * s, z);
    g.add(a);
  }
  return { g, frente, fondo, atras, volante, pinta: p.pinta };
}

export function cajaGigante() {
  const g = new THREE.Group();
  g.add(caja(2.75, 1.85, 0.75, 0xc08a4f, 0, 0, 0, 0.05));
  g.add(caja(0.3, 1.87, 0.77, 0xe0c28a, 0, 0, 0, 0.02));
  for (const k of [-1, 1]) {
    const s = caja(1.3, 0.07, 0.7, 0xb07a40, 0.74 * k, 1.05, 0, 0.02);
    s.rotation.z = 0.45 * k;
    g.add(s);
  }
  for (const k of [1, -1]) {
    const r = cartel('SOMBRA\nXXL', 1.9, 1.15, '#c08a4f', '#3a2410', 190);
    r.position.z = 0.385 * k;
    if (k < 0) r.rotation.y = Math.PI;
    g.add(r);
  }
  return g;
}

export function oveja() {
  const g = new THREE.Group();
  const lana = toon(0xf4f1e8, { emissive: 0x1f1c16 });
  const negro = toon(0x2a2630);
  for (const [x, y, z, r] of [[0, 0.75, 0, 0.45], [0.28, 0.78, 0.05, 0.34], [-0.28, 0.74, -0.05, 0.36], [0, 0.98, -0.1, 0.3], [0.05, 0.72, -0.28, 0.32], [-0.05, 0.72, 0.28, 0.32]]) {
    g.add(malla(new THREE.SphereGeometry(r, 18, 12), lana, x, y, z));
  }
  const cabeza = new THREE.Group();
  cabeza.position.set(0, 0.98, 0.52);
  const c = malla(new THREE.SphereGeometry(0.22, 18, 14), negro);
  c.scale.set(0.9, 1.15, 0.95);
  cabeza.add(c, malla(new THREE.SphereGeometry(0.15, 12, 10), lana, 0, 0.25, -0.03));
  for (const k of [-1, 1]) {
    cabeza.add(malla(new THREE.SphereGeometry(0.065, 12, 8), basico(0xffffff), 0.085 * k, 0.04, 0.19, false));
    cabeza.add(malla(new THREE.SphereGeometry(0.032, 10, 8), basico(0x000000), 0.085 * k, 0.04, 0.245, false));
    const oreja = malla(new THREE.SphereGeometry(0.09, 10, 8), negro, 0.24 * k, 0.08, 0);
    oreja.scale.set(1.4, 0.55, 0.6);
    cabeza.add(oreja);
  }
  g.add(cabeza);
  for (const x of [-0.22, 0.22]) for (const z of [-0.2, 0.2]) g.add(malla(new THREE.CylinderGeometry(0.06, 0.06, 0.5, 8), negro, x, 0.25, z));
  return { g, cabeza };
}

function senal(texto, w, h, fondo, color, tam, y) {
  const g = new THREE.Group();
  for (const x of [-w * 0.35, w * 0.35]) g.add(malla(new THREE.CylinderGeometry(0.08, 0.08, y, 8), toon(0x9aa0ad), x, y / 2, 0));
  g.add(caja(w + 0.16, h + 0.16, 0.08, 0xffffff, 0, y + h / 2, -0.05, 0.03));
  const r = cartel(texto, w, h, fondo, color, tam);
  r.position.set(0, y + h / 2, 0);
  g.add(r);
  return g;
}

// Carretera hacia +z (los coches avanzan hacia la cámara). `mueve(d)` desplaza el suelo.
export function carretera() {
  const g = new THREE.Group();
  g.add(malla(new THREE.CircleGeometry(90, 60).rotateX(-Math.PI / 2), toon(0x69b455), 0, -0.02, 0, false));
  g.add(malla(new THREE.PlaneGeometry(10.5, 140).rotateX(-Math.PI / 2), toon(0x5c616e), 0, 0, -20, false));
  for (const x of [-5.0, 5.0]) g.add(caja(0.16, 0.02, 140, 0xf2f2f6, x, 0.008, -20, 0.004));
  const rayas = Array.from({ length: 24 }, (_, i) => {
    const r = caja(0.16, 0.02, 2.2, 0xffd84d, 0, 0.012, 0, 0.004);
    g.add(r);
    return { r, z0: i * 4.5 };
  });
  const arboles = Array.from({ length: 40 }, (_, i) => {
    const a = new THREE.Group();
    a.add(malla(new THREE.CylinderGeometry(0.14, 0.2, 1.1, 8), toon(0x6d4426), 0, 0.55, 0));
    for (let j = 0; j < 3; j++) a.add(malla(new THREE.ConeGeometry(1.1 - j * 0.28, 1.3, 9), toon(j % 2 ? 0x2f8f5b : 0x27764d), 0, 1.45 + j * 0.7, 0));
    a.position.x = (i % 2 ? 1 : -1) * (7.5 + azar() * 12);
    a.scale.setScalar(0.7 + azar() * 0.8);
    g.add(a);
    return { a, z0: azar() * 108 };
  });
  for (let i = 0; i < 9; i++) {
    const m = malla(new THREE.SphereGeometry(9 + azar() * 9, 24, 14), toon(i % 2 ? 0x3f8c62 : 0x4f9c58), -60 + i * 14, -5, -70 - azar() * 10, false);
    m.scale.y = 0.65;
    g.add(m);
  }
  const desvio = senal('PUEBLO ➜', 3.6, 1.2, '#1c63c7', '#ffffff', 150, 2.4);
  g.add(desvio);
  const mueve = (d) => {
    for (const { r, z0 } of rayas) r.position.z = -90 + ((z0 + 2 * d) % 108);
    for (const { a, z0 } of arboles) a.position.z = -90 + ((z0 + d) % 108);
  };
  mueve(0);
  return { g, mueve, desvio };
}

export function prado() {
  const g = new THREE.Group();
  g.add(malla(new THREE.CircleGeometry(90, 60).rotateX(-Math.PI / 2), toon(0x74bd4f), 0, -0.02, 0, false));
  for (let i = 0; i < 9; i++) {
    const m = malla(new THREE.SphereGeometry(9 + azar() * 9, 24, 14), toon(i % 2 ? 0x3f8c62 : 0x4f9c58), -60 + i * 14, -5, -40 - azar() * 12, false);
    m.scale.y = 0.65;
    g.add(m);
  }
  for (let x = -12; x <= 12; x += 1.5) g.add(caja(0.16, 1.1, 0.16, 0x8a5a34, x, 0.55, -9, 0.03));
  for (const y of [0.55, 0.95]) g.add(caja(25, 0.1, 0.08, 0x8a5a34, 0, y, -9, 0.02));
  for (let i = 0; i < 90; i++) {
    const x = (azar() - 0.5) * 24, z = (azar() - 0.5) * 20;
    g.add(malla(new THREE.SphereGeometry(0.07, 8, 6), basico(i % 3 ? 0xffffff : 0xffe14d), x, 0.05, z, false));
  }
  const ovejas = Array.from({ length: 9 }, () => oveja());
  ovejas.forEach((o) => g.add(o.g));
  const cartelito = senal('PUEBLO\n32 km ⬅', 2.6, 1.4, '#1c63c7', '#ffffff', 150, 1.9);
  cartelito.position.set(-3.2, 0, -5);
  g.add(cartelito);
  return { g, ovejas };
}

// Demostración: rayos sobre cristal liso (rebotan juntos) o mate (se reparten).
export function demo() {
  const g = new THREE.Group();
  g.add(malla(new THREE.PlaneGeometry(40, 30).rotateX(-Math.PI / 2), toon(0x2a3152), 0, -1.6, 0, false));
  g.add(caja(5.4, 0.35, 2.2, 0x10131c, 0, -0.2, 0, 0.08));
  const liso = new THREE.Group();
  liso.add(caja(5.2, 0.08, 2.05, 0x7fd4ff, 0, 0, 0, 0.03));
  const brillo = new THREE.Mesh(new THREE.BoxGeometry(5.2, 0.015, 0.03), hdr(1.8, 2.2, 2.6));
  brillo.position.set(0, 0.05, 1.03);
  liso.add(brillo);
  const mate = new THREE.Group();
  mate.add(caja(5.2, 0.05, 2.05, 0x8fa0b8, 0, -0.02, 0, 0.02));
  for (let x = -2.5; x <= 2.5; x += 0.14) {
    for (let z = -0.9; z <= 0.95; z += 0.2) {
      const d = malla(new THREE.ConeGeometry(0.08, 0.06 + azar() * 0.09, 5), toon(0xb9c6da), x + azar() * 0.05, 0.04, z + azar() * 0.08, false);
      d.rotation.set((azar() - 0.5) * 0.9, azar() * 3, (azar() - 0.5) * 0.9);
      mate.add(d);
    }
  }
  g.add(liso, mate);
  const sol = new THREE.Mesh(new THREE.SphereGeometry(0.42, 28, 18), hdr(2.0, 1.45, 0.35));
  sol.position.set(-1.9, 3.75, 0);
  g.add(sol);
  // ojo que mira desde la derecha
  const ojo = new THREE.Group();
  const blanco = malla(new THREE.SphereGeometry(0.5, 30, 22), toon(0xfbf6ee, { emissive: 0x2a241c }));
  blanco.scale.set(1, 0.85, 0.7);
  const iris = malla(new THREE.SphereGeometry(0.24, 22, 16), toon(0x2f62c9), -0.27, -0.2, 0.2, false);
  const pupila = malla(new THREE.SphereGeometry(0.11, 16, 12), basico(0x000000), -0.4, -0.3, 0.36, false);
  const parpado = malla(new THREE.SphereGeometry(0.54, 30, 12, 0, Math.PI * 2, 0, Math.PI * 0.5), toon(0xf47b20));
  parpado.scale.set(1, 0.85, 0.72);
  ojo.add(blanco, iris, pupila, parpado);
  ojo.position.set(1.7, 3.15, 0);
  g.add(ojo);
  const ARRIBA = new THREE.Vector3(0, 1, 0);
  function rayo(color, r) {
    const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r, 1, 8), color);
    const punto = new THREE.Mesh(new THREE.SphereGeometry(r * 2.6, 10, 8), color);
    g.add(m, punto);
    return (a, b, frac, fase) => {
      m.visible = punto.visible = frac > 0.01;
      const fin = a.clone().lerp(b, Math.min(1, frac));
      const d = fin.clone().sub(a);
      m.position.copy(a).addScaledVector(d, 0.5);
      m.scale.set(1, d.length(), 1);
      m.quaternion.setFromUnitVectors(ARRIBA, d.normalize());
      punto.position.copy(a).lerp(fin, fase % 1);
    };
  }
  const V = (x, y, z = 0) => new THREE.Vector3(x, y, z);
  const N = 6;
  const entran = Array.from({ length: N }, () => rayo(hdr(1.35, 0.95, 0.12), 0.026));
  const salen = Array.from({ length: N }, () => rayo(hdr(1.4, 1.25, 0.6), 0.028));
  const reparten = Array.from({ length: N * 5 }, () => rayo(hdr(1.1, 0.85, 0.35), 0.014));
  const ANGULOS = [22, 55, 88, 122, 158];
  // esMate: cuál; e: avance 0..1 de los que entran; s: avance de los que salen; t: tiempo
  function pon(esMate, e, s, t) {
    liso.visible = !esMate;
    mate.visible = esMate;
    parpado.rotation.set(0, 0, 0);
    parpado.position.y = !esMate && s > 0.9 ? -0.02 : 0.34;
    parpado.rotation.z = !esMate && s > 0.9 ? 0 : -0.25;
    for (let i = 0; i < N; i++) {
      const x = -0.85 + i * 0.27;
      const golpe = V(x, 0.08, (i % 3 - 1) * 0.25);
      entran[i](V(x - 1.55, 3.25, golpe.z), golpe, e, t * 1.7 + i * 0.13);
      salen[i](golpe, V(x + 1.55, 3.25, golpe.z), esMate ? 0 : s, t * 1.7 + i * 0.13 + 0.5);
      ANGULOS.forEach((a, k) => {
        const r = ((a + ((i * 17 + k * 7) % 23) - 11) * Math.PI) / 180;
        const largo = 1.15 + ((i * 5 + k * 3) % 7) * 0.13;
        reparten[i * 5 + k](golpe, V(x + Math.cos(r) * largo, 0.08 + Math.sin(r) * largo, golpe.z + ((k % 3) - 1) * 0.5), esMate ? s : 0, t * 1.5 + k * 0.2 + i * 0.1);
      });
    }
  }
  return { g, pon, ojo };
}
