// Episodio 3 (los bulos): jardín con barbacoa, batería, cubo, carpeta de datos y mesa del postre.
import * as THREE from 'three';
import { toon, malla } from './personaje.js';
import { caja, cartel, azar } from './decorado.js';

const luz = (r, g, b, extra = {}) => new THREE.MeshBasicMaterial({ color: new THREE.Color(r, g, b), ...extra });
const cil = (r1, r2, h, color, x = 0, y = 0, z = 0, s = 24) =>
  malla(new THREE.CylinderGeometry(r1, r2, h, s), toon(color), x, y, z);

function arbol(x, z, s) {
  const a = new THREE.Group();
  a.add(cil(0.18, 0.26, 1.6, 0x6b4426, 0, 0.8, 0));
  for (const [dx, y, r, c] of [[0, 2.4, 1.15, 0x3f8f3a], [-0.7, 1.95, 0.75, 0x377f33], [0.75, 2.05, 0.8, 0x4aa044]]) {
    a.add(malla(new THREE.IcosahedronGeometry(r, 1), toon(c), dx, y, 0));
  }
  a.position.set(x, 0, z);
  a.scale.setScalar(s);
  return a;
}

export function jardin() {
  const g = new THREE.Group();
  const suelo = malla(new THREE.CircleGeometry(60, 48), toon(0x68a84a), 0, 0, 0, false);
  suelo.rotation.x = -Math.PI / 2;
  g.add(suelo);
  for (let i = 0; i < 260; i++) {
    const m = malla(new THREE.ConeGeometry(0.05, 0.14 + azar() * 0.1, 5), toon(0x548f3b), (azar() - 0.5) * 18, 0.07, (azar() - 0.6) * 16, false);
    g.add(m);
  }
  // valla y árboles
  for (let x = -16; x <= 16; x += 0.62) g.add(caja(0.46, 1.9, 0.12, 0xc99a63, x, 0.95, -10, 0.1));
  g.add(caja(33, 0.18, 0.1, 0xa87b48, 0, 1.45, -9.9), caja(33, 0.18, 0.1, 0xa87b48, 0, 0.55, -9.9));
  for (const [x, z, s] of [[-7.5, -13, 1.5], [-2.8, -15, 1.9], [4.5, -13.5, 1.6], [9, -12, 1.3], [-11.5, -6, 1.2]]) g.add(arbol(x, z, s));
  // guirnalda de bombillas
  const colores = [[2.2, 1.6, 0.5], [2.0, 0.55, 0.45], [0.5, 1.5, 2.0], [0.7, 1.9, 0.6]];
  for (let i = 0; i <= 26; i++) {
    const x = -6.5 + i * 0.5;
    const y = 4.55 - 0.45 * Math.sin((i / 26) * Math.PI);
    g.add(malla(new THREE.SphereGeometry(0.065, 10, 8), luz(...colores[i % 4]), x, y, -6.6, false));
    g.add(caja(0.52, 0.018, 0.018, 0x222222, x, y + 0.08, -6.6, 0.005));
  }
  for (const x of [-6.7, 6.7]) g.add(cil(0.08, 0.08, 4.7, 0x7a5a38, x, 2.35, -6.6));
  return g;
}

// Barbacoa: pinta({ quemado 0..1, llama 0..1, t })
export function barbacoa() {
  const g = new THREE.Group();
  g.add(caja(2.1, 0.42, 1.0, 0x23252c, 0, 0.9, 0, 0.16));
  g.add(caja(1.94, 0.06, 0.86, 0x101115, 0, 1.12, 0, 0.02));
  for (const x of [-0.9, 0.9]) for (const z of [-0.36, 0.36]) g.add(cil(0.05, 0.05, 0.75, 0x3a3d46, x, 0.36, z, 10));
  g.add(caja(0.12, 0.08, 0.7, 0x8a5a30, 1.14, 1.0, 0), caja(0.12, 0.08, 0.7, 0x8a5a30, -1.14, 1.0, 0));
  const brasas = [];
  for (let i = 0; i < 14; i++) {
    const b = malla(new THREE.SphereGeometry(0.07, 8, 6), luz(2.2, 0.55, 0.12), (azar() - 0.5) * 1.75, 1.145, (azar() - 0.5) * 0.7, false);
    b.scale.y = 0.4;
    g.add(b);
    brasas.push(b);
  }
  for (let i = -8; i <= 8; i++) g.add(caja(0.025, 0.025, 0.86, 0x9aa0ad, i * 0.115, 1.19, 0, 0.01));
  const chuletas = [];
  for (const [x, z, r] of [[-0.66, -0.2, 0.3], [-0.12, 0.17, -0.5], [0.45, -0.17, 0.8], [0.72, 0.22, -0.2], [-0.58, 0.25, 1.2]]) {
    const c = new THREE.Group();
    const carne = malla(new THREE.CapsuleGeometry(0.13, 0.16, 6, 14).rotateZ(Math.PI / 2), toon(0xd96a5a));
    carne.scale.set(1, 0.38, 1);
    const hueso = cil(0.028, 0.028, 0.2, 0xf4ead2, 0.27, 0, 0, 10);
    hueso.rotation.z = Math.PI / 2;
    c.add(carne, hueso);
    c.position.set(x, 1.25, z);
    c.rotation.y = r;
    g.add(c);
    chuletas.push(carne);
  }
  const llamas = [];
  for (let i = 0; i < 13; i++) {
    const f = new THREE.Group();
    const fuera = malla(new THREE.ConeGeometry(0.15, 0.58, 10), luz(1.5, 0.3, 0.03, { transparent: true, opacity: 0.82 }), 0, 0.29, 0, false);
    const dentro = malla(new THREE.ConeGeometry(0.07, 0.3, 8), luz(1.8, 0.95, 0.12), 0, 0.17, 0.06, false);
    f.add(fuera, dentro);
    f.position.set(-0.8 + (i % 7) * 0.265, 1.2, i < 7 ? -0.18 : 0.18);
    g.add(f);
    llamas.push(f);
  }
  const base = new THREE.Color(0xd96a5a), hecho = new THREE.Color(0x7a3d1e), negro = new THREE.Color(0x120d0b);
  g.pinta = ({ quemado = 0, llama = 0, t = 0 } = {}) => {
    for (const c of chuletas) {
      if (quemado < 0.35) c.material.color.copy(base).lerp(hecho, quemado / 0.35);
      else c.material.color.copy(hecho).lerp(negro, Math.min(1, (quemado - 0.35) / 0.65));
    }
    llamas.forEach((f, i) => {
      f.visible = llama > 0.02;
      const s = llama * (0.75 + 0.35 * Math.abs(Math.sin(t * 11 + i * 2.3)));
      f.scale.set(0.6 + 0.4 * llama, s * (1 + (i % 3) * 0.28), 0.6 + 0.4 * llama);
      f.rotation.z = Math.sin(t * 8 + i) * 0.14;
    });
    brasas.forEach((b, i) => b.material.color.setRGB(1.7 + 0.6 * Math.sin(t * 4 + i), 0.45, 0.1));
  };
  g.pinta();
  return g;
}

// Humo: pon(x, y, z, fuerza, t)
export function humo(n = 34) {
  const g = new THREE.Group();
  const bolas = [];
  for (let i = 0; i < n; i++) {
    const m = new THREE.Mesh(
      new THREE.IcosahedronGeometry(0.22, 1),
      new THREE.MeshBasicMaterial({ color: 0x8d9098, transparent: true, opacity: 0.4, depthWrite: false }),
    );
    g.add(m);
    bolas.push({ m, a: azar(), b: azar(), c: azar() });
  }
  g.pon = (x, y, z, fuerza, t, ancho = 1) => {
    g.visible = fuerza > 0.01;
    bolas.forEach(({ m, a, b, c }, i) => {
      const v = (t * (0.32 + 0.2 * b) + i / n) % 1;
      m.position.set(x + (a - 0.5) * (0.7 + v * 2.2) * ancho + Math.sin(t * 2 + i) * 0.12, y + v * 3.0, z + (c - 0.5) * 0.6);
      m.scale.setScalar((0.35 + v * 1.7) * (0.5 + 0.5 * fuerza));
      m.material.opacity = 0.5 * fuerza * Math.sin(Math.PI * v);
    });
  };
  return g;
}

export function pinzas() {
  const g = new THREE.Group();
  for (const k of [-1, 1]) {
    const p = caja(0.05, 0.75, 0.03, 0xc9ced8, 0.05 * k, 0.34, 0, 0.01);
    p.rotation.z = -0.1 * k;
    g.add(p, caja(0.13, 0.14, 0.05, 0xaab0bd, 0.095 * k, 0.74, 0, 0.02));
  }
  g.add(caja(0.18, 0.2, 0.07, 0x8a5a30, 0, 0, 0, 0.03));
  return g;
}

export function bateria() {
  const g = new THREE.Group();
  g.add(caja(1.05, 0.62, 0.5, 0x4b5160, 0, 0, 0, 0.09));
  for (let i = -1; i <= 1; i++) g.add(caja(0.2, 0.4, 0.03, 0x57d977, i * 0.27, -0.02, 0.26, 0.02));
  g.add(caja(0.16, 0.1, 0.2, 0xd9dde6, -0.28, 0.36, 0), caja(0.16, 0.1, 0.2, 0xd63a3a, 0.28, 0.36, 0));
  return g;
}

export function cubo() {
  const g = new THREE.Group();
  const cuerpo = malla(new THREE.CylinderGeometry(0.62, 0.48, 1.15, 28, 1, true), toon(0x2f8f55, { side: THREE.DoubleSide }), 0, 0.58, 0);
  const borde = malla(new THREE.TorusGeometry(0.62, 0.05, 8, 32).rotateX(Math.PI / 2), toon(0x1f6b3d), 0, 1.15, 0);
  const letrero = cartel('BASURA', 0.8, 0.26, '#eaf6ee', '#1f6b3d', 120);
  letrero.position.set(0, 0.62, 0.6);
  g.add(cuerpo, borde, letrero);
  return g;
}

export function carpeta() {
  const g = new THREE.Group();
  g.add(caja(0.98, 0.72, 0.06, 0xe0a52c, 0, 0, 0, 0.03), caja(0.34, 0.12, 0.06, 0xe0a52c, -0.28, 0.4, 0, 0.03));
  g.add(caja(0.88, 0.66, 0.02, 0xffffff, 0.02, 0.05, -0.03, 0.01));
  const letrero = cartel('DATOS', 0.7, 0.28, '#fff7e0', '#1d2433', 150);
  letrero.position.set(0, -0.04, 0.04);
  g.add(letrero);
  return g;
}

export function mesaPostre() {
  const g = new THREE.Group();
  g.add(cil(1.55, 1.55, 0.1, 0xc9403a, 0, 1.12, 0, 40), cil(1.57, 1.6, 0.34, 0xf4efe6, 0, 0.92, 0, 40), cil(0.12, 0.2, 0.8, 0x7a5a38, 0, 0.4, 0));
  for (const x of [-0.72, 0.72]) {
    g.add(cil(0.34, 0.3, 0.05, 0xf8f8fb, x, 1.2, 0.35), cil(0.14, 0.2, 0.2, 0xf0b84a, x, 1.32, 0.35), cil(0.145, 0.145, 0.04, 0x8a4a18, x, 1.44, 0.35));
  }
  g.add(cil(0.1, 0.08, 0.3, 0x9fd4ee, 0.05, 1.32, -0.35));
  const cuenta = cartel('CUENTA', 0.62, 0.34, '#ffffff', '#20242e', 130);
  g.add(cuenta);
  g.cuenta = cuenta;
  return g;
}
