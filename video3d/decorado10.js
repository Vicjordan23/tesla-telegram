// Decorados y objetos de los episodios 3D 10-13 (pieza nueva: no la usan los episodios 1-9).
// Calle helada, gasolinera, garaje, aparcamiento del súper, entrada de casa y los productos (sin marcas ni logos).
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { azar, cartel } from './decorado.js';

export const std = (color, r = 0.75, m = 0, extra = {}) => new THREE.MeshStandardMaterial({ color, roughness: r, metalness: m, ...extra });
export const brilla = (color, k = 1) => new THREE.MeshBasicMaterial({ color: new THREE.Color(color).multiplyScalar(k) });
export function pieza(geo, mat, x = 0, y = 0, z = 0, sombra = true) {
  const m = new THREE.Mesh(geo, mat);
  m.position.set(x, y, z);
  m.castShadow = sombra;
  m.receiveShadow = true;
  return m;
}
export const bloque = (w, h, d, mat, x = 0, y = 0, z = 0, r = 0.04) =>
  pieza(new RoundedBoxGeometry(w, h, d, 3, Math.min(r, w / 2.1, h / 2.1, d / 2.1)), typeof mat === 'number' ? std(mat) : mat, x, y, z);
const cil = (r1, r2, h, mat, x = 0, y = 0, z = 0, s = 28) => pieza(new THREE.CylinderGeometry(r1, r2, h, s), typeof mat === 'number' ? std(mat) : mat, x, y, z);
const bola = (r, mat, x = 0, y = 0, z = 0) => pieza(new THREE.SphereGeometry(r, 20, 14), typeof mat === 'number' ? std(mat) : mat, x, y, z);
export { cartel };

// textura de suelo con grano (asfalto, hormigón…)
function grano(base, fuerza = 22, rep = 10, rayas = null) {
  const c = document.createElement('canvas');
  c.width = c.height = 512;
  const x = c.getContext('2d');
  x.fillStyle = base;
  x.fillRect(0, 0, 512, 512);
  const img = x.getImageData(0, 0, 512, 512);
  for (let i = 0; i < img.data.length; i += 4) {
    const n = (azar() - 0.5) * fuerza;
    img.data[i] += n;
    img.data[i + 1] += n;
    img.data[i + 2] += n;
  }
  x.putImageData(img, 0, 0);
  if (rayas) rayas(x);
  const t = new THREE.CanvasTexture(c);
  t.wrapS = t.wrapT = THREE.RepeatWrapping;
  t.repeat.set(rep, rep);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 8;
  return t;
}
function mancha(color = '255,255,255', a = 0.7) {
  const c = document.createElement('canvas');
  c.width = c.height = 128;
  const x = c.getContext('2d');
  const g = x.createRadialGradient(64, 64, 4, 64, 64, 64);
  g.addColorStop(0, `rgba(${color},${a})`);
  g.addColorStop(1, `rgba(${color},0)`);
  x.fillStyle = g;
  x.fillRect(0, 0, 128, 128);
  return new THREE.CanvasTexture(c);
}
function suelo(w, d, tex, rough = 0.9, extra = {}) {
  const m = pieza(new THREE.PlaneGeometry(w, d).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: tex, roughness: rough, ...extra }), 0, 0, 0, false);
  return m;
}

// Partículas que caen (nieve) o suben (vaho): p.pon(t)
export function particulas(n, caja, tam, color = 0xffffff, vel = 0.9) {
  const [ax, ay, az] = caja;
  const base = [];
  for (let i = 0; i < n; i++) base.push([(azar() - 0.5) * ax, azar() * ay, (azar() - 0.5) * az, 0.5 + azar()]);
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(new Float32Array(n * 3), 3));
  const p = new THREE.Points(geo, new THREE.PointsMaterial({ color, size: tam, map: mancha('255,255,255', 1), transparent: true, depthWrite: false }));
  p.frustumCulled = false;
  p.pon = (t) => {
    const a = geo.attributes.position;
    base.forEach(([bx, by, bz, v], i) => {
      const y = ((by - t * v * vel) % ay + ay) % ay;
      a.setXYZ(i, bx + Math.sin(t * v + i) * 0.15, y, bz);
    });
    a.needsUpdate = true;
  };
  p.pon(0);
  return p;
}

export function arbolDesnudo(x, z, s = 1, escarcha = true) {
  const g = new THREE.Group();
  const corteza = std(0x4a3426, 0.95);
  g.add(cil(0.09, 0.16, 2.6, corteza, 0, 1.3, 0, 10));
  for (let i = 0; i < 6; i++) {
    const a = i * 2.3, l = 1.0 + azar() * 0.6;
    const r = cil(0.025, 0.06, l, corteza, Math.cos(a) * 0.3, 1.9 + i * 0.22, Math.sin(a) * 0.3, 6);
    r.rotation.set(Math.sin(a) * 0.8, 0, -Math.cos(a) * 0.8);
    g.add(r);
  }
  if (escarcha) for (let i = 0; i < 7; i++) {
    const b = bola(0.35 + azar() * 0.25, std(0xe9f1fb, 0.6), (azar() - 0.5) * 1.1, 2.4 + azar() * 1.1, (azar() - 0.5) * 1.1);
    b.scale.y = 0.55;
    g.add(b);
  }
  g.position.set(x, 0, z);
  g.scale.setScalar(s);
  return g;
}
export function pino(x, z, s = 1, nieve = 0xeef4fb) {
  const g = new THREE.Group();
  g.add(cil(0.12, 0.16, 0.7, std(0x5a3b25), 0, 0.35, 0, 8));
  [[1.2, 1.6, 1.2], [0.95, 1.4, 2.0], [0.65, 1.2, 2.75]].forEach(([r, h, y]) => {
    g.add(pieza(new THREE.ConeGeometry(r, h, 14), std(0x23573a, 0.8), 0, y, 0));
    if (nieve) g.add(pieza(new THREE.ConeGeometry(r * 0.62, h * 0.4, 14), std(nieve, 0.6), 0, y + h * 0.33, 0));
  });
  g.position.set(x, 0, z);
  g.scale.setScalar(s);
  return g;
}

export function casa(color, x, z, ry = 0, { nieve = true, luces = false } = {}) {
  const g = new THREE.Group();
  g.add(bloque(6.4, 4.4, 4.6, std(color, 0.9), 0, 2.2, 0, 0.06));
  const tejado = pieza(new THREE.CylinderGeometry(0.01, 4.9, 2.4, 4, 1), std(0x7a3a30, 0.8), 0, 5.6, 0);
  tejado.rotation.y = Math.PI / 4;
  tejado.scale.set(1.0, 1, 0.75);
  g.add(tejado);
  if (nieve) {
    const n = pieza(new THREE.CylinderGeometry(0.01, 4.95, 1.0, 4, 1), std(0xf2f6fb, 0.55), 0, 6.3, 0);
    n.rotation.y = Math.PI / 4;
    n.scale.set(0.72, 1, 0.55);
    g.add(n);
  }
  const ventana = brilla(luces ? 0xffc778 : 0x5b7896, luces ? 1.3 : 1);
  for (const k of [-1.8, 1.8]) {
    g.add(bloque(1.3, 1.3, 0.1, std(0xf3efe6), k, 2.6, 2.31, 0.02));
    g.add(pieza(new THREE.PlaneGeometry(1.1, 1.1), ventana, k, 2.6, 2.37, false));
  }
  g.add(bloque(1.2, 2.2, 0.12, std(0x6d4426, 0.7), 0, 1.1, 2.32, 0.03));
  g.position.set(x, 0, z);
  g.rotation.y = ry;
  return g;
}

// ---------------------------------------------------------------- ep10
// Calle helada por la mañana (escarcha en el suelo, montones de nieve, casas).
export function calleHelada() {
  const g = new THREE.Group();
  const asfalto = grano('#6f7684', 26, 9, (x) => {
    x.fillStyle = 'rgba(235,242,252,.10)';
    for (let i = 0; i < 400; i++) { x.beginPath(); x.arc(azar() * 512, azar() * 512, 1 + azar() * 5, 0, 7); x.fill(); }
  });
  g.add(suelo(70, 70, asfalto, 0.55, { metalness: 0.05 }));
  // acera y bordillo
  const acera = grano('#b9bcc4', 18, 6);
  const ac = pieza(new THREE.BoxGeometry(70, 0.22, 6), new THREE.MeshStandardMaterial({ map: acera, roughness: 0.85 }), 0, 0.11, -9);
  g.add(ac, bloque(70, 0.26, 0.3, std(0xd4d6dc, 0.8), 0, 0.13, -5.9, 0.02));
  for (let i = 0; i < 18; i++) {
    const m = bola(0.6 + azar() * 0.6, std(0xf1f5fb, 0.5), -30 + i * 3.6 + azar(), 0.2, -6.4 - azar() * 0.5);
    m.scale.set(1.6, 0.45, 0.8);
    g.add(m);
  }
  // placas de escarcha
  const esc = mancha('240,248,255', 0.55);
  for (let i = 0; i < 26; i++) {
    const p = pieza(new THREE.PlaneGeometry(2 + azar() * 4, 1.5 + azar() * 3).rotateX(-Math.PI / 2),
      new THREE.MeshStandardMaterial({ map: esc, transparent: true, depthWrite: false, roughness: 0.2 }), (azar() - 0.5) * 40, 0.012, -5 + azar() * 22, false);
    g.add(p);
  }
  for (const [c, x] of [[0xe8d6b8, -14], [0xbfd0e2, -5], [0xd9a294, 5], [0xe5e0cf, 14]]) g.add(casa(c, x, -15.5));
  for (let i = 0; i < 6; i++) g.add(arbolDesnudo(-19 + i * 7.5, -7.6, 1.0 + azar() * 0.3));
  for (let i = 0; i < 9; i++) g.add(pino(-34 + i * 8.5, -26 - azar() * 6, 1.6 + azar()));
  // farola
  for (const x of [-9, 9]) {
    g.add(cil(0.08, 0.1, 5.2, std(0x30343c, 0.5, 0.6), x, 2.6, -6.6, 10));
    g.add(bloque(0.9, 0.18, 0.4, std(0x30343c, 0.5, 0.6), x + 0.35, 5.2, -6.6));
  }
  const nieve = particulas(500, [36, 14, 20], 0.06, 0xffffff, 0.5);
  nieve.position.set(0, 0, 3);
  g.add(nieve);
  g.pon = (t) => nieve.pon(t);
  return g;
}

// Escarcha sobre capó y maletero de un coche (puntos blancos)
export function escarcha(coche, n = 900) {
  const pos = [];
  const { D } = coche;
  for (let i = 0; i < n; i++) {
    const zona = azar();
    const z = zona < 0.7 ? 1.45 + azar() * 2.3 : -3.3 - azar() * 0.55;
    const a = D.ancho(z) * 0.78;
    const x = (azar() * 2 - 1) * a;
    pos.push(x, D.arriba(z) + 0.012 - Math.pow(Math.abs(x) / D.ancho(z), 4) * 0.25, z);
  }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  const p = new THREE.Points(geo, new THREE.PointsMaterial({ color: 0xf4f9ff, size: 0.07, map: mancha('255,255,255', 1), transparent: true, depthWrite: false, opacity: 0.9 }));
  coche.g.add(p);
  return p;
}

// coche genérico (los de la cola): nada de Tesla, carrocería de tres volúmenes
export function cocheGenerico(color) {
  const g = new THREE.Group();
  const p = new THREE.MeshPhysicalMaterial({ color, metalness: 0.35, roughness: 0.35, clearcoat: 0.8 });
  g.add(bloque(2.8, 0.95, 7.0, p, 0, 0.95, 0, 0.3));
  g.add(bloque(2.5, 0.9, 3.4, p, 0, 1.8, -0.4, 0.3));
  g.add(bloque(2.56, 0.66, 3.0, std(0x1a2230, 0.1, 0.3), 0, 1.82, -0.4, 0.2));
  g.add(bloque(2.2, 0.35, 0.1, std(0x23262c, 0.6), 0, 0.85, 3.52, 0.05)); // parrilla
  for (const k of [-0.95, 0.95]) g.add(bloque(0.5, 0.2, 0.08, brilla(0xfff4d8, 0.95), k, 1.08, 3.5, 0.04));
  for (const z of [2.3, -2.3]) for (const k of [-1, 1]) {
    const r = cil(0.58, 0.58, 0.45, std(0x15161a, 0.85), k * 1.3, 0.58, z, 24);
    r.rotation.z = Math.PI / 2;
    g.add(r);
  }
  return g;
}

// Gasolinera con compresor de monedas «FUERA DE SERVICIO»
export function gasolinera() {
  const g = new THREE.Group();
  g.add(suelo(70, 70, grano('#9a9ca2', 20, 8), 0.8));
  const blanco = std(0xf2f2f4, 0.5), rojo = std(0xd4262c, 0.5);
  for (const [x, z] of [[-6, -2], [6, -2], [-6, 6], [6, 6]]) g.add(cil(0.25, 0.25, 6, blanco, x, 3, z, 16));
  g.add(bloque(15, 0.8, 10, blanco, 0, 6.3, 2, 0.1), bloque(15.1, 0.4, 10.1, rojo, 0, 5.95, 2, 0.05));
  const rot = cartel('GASOLINERA', 7, 0.7, '#d4262c', '#ffffff', 120);
  rot.position.set(0, 6.3, 7.06);
  g.add(rot);
  for (const x of [-3, 3]) {
    g.add(bloque(1.1, 2.4, 0.7, blanco, x, 1.2, 2), bloque(1.12, 0.5, 0.72, rojo, x, 2.2, 2));
    g.add(pieza(new THREE.PlaneGeometry(0.7, 0.4), brilla(0x7fd6ff, 0.9), x, 1.6, 2.36, false));
  }
  // tienda al fondo
  g.add(bloque(16, 4.5, 5, std(0xe5e1d8, 0.9), 0, 2.25, -9));
  g.add(pieza(new THREE.PlaneGeometry(10, 2.4), brilla(0xbfe3ff, 0.8), 0, 1.7, -6.48, false));
  // compresor de monedas (a la derecha)
  const comp = new THREE.Group();
  comp.add(bloque(1.2, 2.2, 0.9, std(0x1f6fd1, 0.5), 0, 1.1, 0, 0.08));
  comp.add(cil(0.16, 0.16, 0.06, std(0xffffff, 0.4), 0, 2.0, 0.47, 28).rotateX(Math.PI / 2));
  comp.add(bloque(0.25, 0.08, 0.05, std(0x111111), 0, 0.7, 0.47));
  const manguera = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([
    new THREE.Vector3(0.55, 0.9, 0.2), new THREE.Vector3(0.9, 0.3, 0.6), new THREE.Vector3(0.5, 0.06, 1.1), new THREE.Vector3(-0.3, 0.06, 1.0)]), 40, 0.04, 8), std(0x111111, 0.7));
  manguera.castShadow = true;
  comp.add(manguera);
  const aviso = cartel('FUERA DE\nSERVICIO', 1.5, 1.0, '#ffffff', '#d4262c', 170);
  aviso.position.set(0, 1.35, 0.52);
  aviso.rotation.z = 0.12;
  comp.add(aviso);
  comp.position.set(9, 0, 0.5);
  comp.rotation.y = -0.4;
  g.add(comp);
  // cola de coches
  const cola = [0x7d8a99, 0xb9b3a6, 0x3d5a80, 0x8a2f3a, 0xdedede].map((c, i) => {
    const k = cocheGenerico(c);
    k.position.set(10.5, 0, 9 + i * 8.2);
    k.rotation.y = Math.PI;
    g.add(k);
    return k;
  });
  for (let i = 0; i < 8; i++) g.add(pino(-30 + i * 8, -20, 1.6, 0xeef4fb));
  return { g, comp, aviso, cola };
}

// Inflador digital de bolsillo: pantalla con la presión. f.pon(valor, color)
export function inflador() {
  const g = new THREE.Group();
  g.add(bloque(0.3, 0.46, 0.16, std(0x24262b, 0.45, 0.1), 0, 0.23, 0, 0.06));
  g.add(bloque(0.31, 0.08, 0.17, std(0xf08a1c, 0.5), 0, 0.42, 0, 0.03));
  const c = document.createElement('canvas');
  c.width = 256;
  c.height = 160;
  const x = c.getContext('2d');
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  const pant = pieza(new THREE.PlaneGeometry(0.22, 0.14), new THREE.MeshBasicMaterial({ map: tex }), 0, 0.29, 0.082, false);
  g.add(pant);
  for (const [k, col] of [[-0.06, 0x3ddc84], [0.06, 0xd9d9d9]]) g.add(cil(0.025, 0.025, 0.02, std(col, 0.4), k, 0.15, 0.08, 12).rotateX(Math.PI / 2));
  let antes = '';
  g.pon = (valor, color = '#7dffb2', unidad = 'bar') => {
    const k = valor + color;
    if (k === antes) return;
    antes = k;
    x.fillStyle = '#071612';
    x.fillRect(0, 0, 256, 160);
    x.fillStyle = color;
    x.font = '900 92px "Arial Black", Arial';
    x.textAlign = 'center';
    x.textBaseline = 'middle';
    x.fillText(valor, 128, 70);
    x.font = '700 34px Arial';
    x.fillText(unidad, 128, 132);
    tex.needsUpdate = true;
  };
  g.pon('2.5');
  g.traverse((o) => { if (o.isMesh) o.castShadow = true; });
  return g;
}

// Tubo flexible (cable, manguera) que se rehace con una lista de puntos: c.pon(puntos)
export function tubo(radio, mat, seg = 160) {
  const m = new THREE.Mesh(new THREE.BufferGeometry(), mat);
  m.castShadow = true;
  m.receiveShadow = true;
  m.frustumCulled = false;
  m.pon = (pts) => {
    m.geometry.dispose();
    const curva = new THREE.CatmullRomCurve3(pts.map((p) => (p.isVector3 ? p : new THREE.Vector3(...p))), false, 'centripetal');
    m.geometry = new THREE.TubeGeometry(curva, seg, radio, 10, false);
    m.curva = curva;
  };
  return m;
}

// ---------------------------------------------------------------- ep11
// Conector Tipo 2 (cabezal del cable): mira hacia +z
export function conectorT2() {
  const g = new THREE.Group();
  const negro = std(0x1a1b1f, 0.45, 0.1);
  g.add(cil(0.16, 0.17, 0.26, negro, 0, 0, 0, 28).rotateX(Math.PI / 2));
  const cara = pieza(new THREE.CircleGeometry(0.145, 28), std(0x2b2d33, 0.6), 0, 0, 0.132, false);
  g.add(cara);
  for (const [x, y] of [[0, 0.08], [-0.07, 0.04], [0.07, 0.04], [-0.07, -0.04], [0.07, -0.04], [-0.03, -0.09], [0.03, -0.09]])
    g.add(pieza(new THREE.CircleGeometry(0.024, 12), std(0x0a0a0a, 0.9), x, y, 0.134, false));
  const mango = bloque(0.2, 0.18, 0.42, negro, 0, -0.08, -0.3, 0.07);
  mango.rotation.x = -0.45;
  g.add(mango, bloque(0.06, 0.04, 0.08, std(0x3ddc84, 0.4), 0, 0.12, -0.08, 0.015));
  return g;
}

// Soporte de pared: placa, gancho para las vueltas del cable y funda para el conector
export function soporte() {
  const g = new THREE.Group();
  const gris = std(0x2a2c31, 0.4, 0.3);
  g.add(bloque(0.75, 0.42, 0.06, gris, 0, 0, 0, 0.04));
  const gancho = pieza(new THREE.TorusGeometry(0.34, 0.05, 10, 32, Math.PI), gris, 0, -0.05, 0.3);
  gancho.rotation.x = Math.PI / 2;
  gancho.rotation.z = Math.PI;
  g.add(gancho, bloque(0.12, 0.1, 0.34, gris, -0.3, -0.05, 0.16), bloque(0.12, 0.1, 0.34, gris, 0.3, -0.05, 0.16));
  // funda del conector, a la derecha
  const funda = cil(0.19, 0.19, 0.24, gris, 0.9, 0, 0.14, 28);
  funda.rotation.x = Math.PI / 2;
  g.add(funda, bloque(0.4, 0.4, 0.05, gris, 0.9, 0, 0.0, 0.04));
  g.gancho = new THREE.Vector3(0, -0.05, 0.3);
  g.funda = new THREE.Vector3(0.9, 0, 0.27);
  return g;
}

function cargadorPared(color = 0xf2f2f2) {
  const g = new THREE.Group();
  g.add(bloque(0.75, 1.0, 0.22, std(color, 0.35, 0.1), 0, 0, 0, 0.1));
  const aro = pieza(new THREE.TorusGeometry(0.14, 0.02, 8, 30), brilla(0x3ddc84, 1.6), 0, 0.18, 0.115, false);
  g.add(aro);
  g.salida = new THREE.Vector3(0, -0.5, 0.06);
  g.aro = aro;
  return g;
}

// Garaje doble de noche: dos plazas separadas por un murete. Ramón a la izquierda (x<0), Paco a la derecha.
export function garaje() {
  const g = new THREE.Group();
  const hormigon = grano('#8d9096', 16, 6, (x) => {
    x.strokeStyle = 'rgba(40,40,45,.25)';
    x.lineWidth = 2;
    for (let i = 0; i <= 512; i += 128) { x.beginPath(); x.moveTo(i, 0); x.lineTo(i, 512); x.stroke(); x.beginPath(); x.moveTo(0, i); x.lineTo(512, i); x.stroke(); }
  });
  g.add(suelo(40, 40, hormigon, 0.45, { metalness: 0.08 }));
  const pared = std(0xd8d3c8, 0.95), paredP = std(0xc9d6df, 0.95);
  g.add(bloque(11, 6.5, 0.3, pared, -5.6, 3.25, -5.2, 0.02), bloque(11, 6.5, 0.3, paredP, 5.6, 3.25, -5.2, 0.02));
  g.add(bloque(0.3, 6.5, 16, pared, -11.2, 3.25, 2.6, 0.02), bloque(0.3, 6.5, 16, paredP, 11.2, 3.25, 2.6, 0.02));
  g.add(bloque(0.35, 1.6, 9, std(0xa9a49b, 0.9), 0, 0.8, -0.8, 0.04)); // murete central
  g.add(bloque(22.6, 0.3, 16, std(0xe9e6df, 0.95), 0, 6.6, 2.6, 0.02));
  // tiras LED del techo
  for (const x of [-5.6, 5.6]) g.add(bloque(0.3, 0.08, 6, brilla(0xfff6e6, 1.8), x, 6.42, 0, 0.03));
  // estantería y herramientas en el lado de Ramón (desordenado)
  g.add(bloque(2.6, 0.08, 0.8, std(0x7b5a3a), -9.4, 1.2, -4.6), bloque(2.6, 0.08, 0.8, std(0x7b5a3a), -9.4, 2.4, -4.6));
  for (let i = 0; i < 6; i++) g.add(bloque(0.4 + azar() * 0.3, 0.4 + azar() * 0.4, 0.5, std([0xd9534f, 0x4a90d9, 0xf0ad4e, 0x6c757d][i % 4]), -10.4 + i * 0.4, 1.45 + (i % 2) * 1.2, -4.6));
  g.add(cil(0.35, 0.35, 0.9, std(0x2e7d32, 0.7), -9.8, 0.45, -3.6, 18));
  // lado de Paco: panel de herramientas ordenado
  g.add(bloque(2.8, 1.6, 0.06, std(0x5a6b78, 0.8), 8.6, 3.2, -5.0));
  for (let i = 0; i < 5; i++) g.add(bloque(0.08, 0.6, 0.06, std(0xc0c4ca, 0.3, 0.8), 7.6 + i * 0.5, 3.2, -4.94));
  const cR = cargadorPared(), cP = cargadorPared();
  cR.position.set(-3.4, 2.4, -4.93);
  cP.position.set(3.0, 2.4, -4.93);
  g.add(cR, cP);
  const sop = soporte();
  sop.position.set(4.6, 2.2, -5.02);
  g.add(sop);
  // fuera, la noche (por la puerta abierta)
  g.add(pieza(new THREE.PlaneGeometry(60, 30), brilla(0x0d1530, 1), 0, 10, 26, false).rotateY(Math.PI));
  return { g, cargR: cR, cargP: cP, sop };
}

// ---------------------------------------------------------------- ep12
export function supermercado() {
  const g = new THREE.Group();
  const asf = grano('#5c616c', 22, 1, (x) => {
    x.fillStyle = 'rgba(245,245,245,.92)';
    for (let i = 0; i < 6; i++) x.fillRect(16 + i * 85, 0, 6, 200);
    for (let i = 0; i < 6; i++) x.fillRect(16 + i * 85, 312, 6, 200);
  });
  asf.repeat.set(1, 1);
  const s = suelo(46, 46, asf, 0.6, { metalness: 0.05 });
  g.add(s);
  // edificio
  g.add(bloque(36, 7, 6, std(0xe8e3d6, 0.9), 0, 3.5, -20));
  g.add(pieza(new THREE.PlaneGeometry(22, 4), brilla(0xcfe7ff, 0.9), 0, 2.2, -16.98, false));
  const rot = cartel('SÚPER', 9, 2.0, '#1f8f4a', '#ffffff', 300);
  rot.position.set(0, 6.0, -16.9);
  g.add(rot);
  // guirnalda navideña
  const bombillas = [];
  for (let i = 0; i < 46; i++) {
    const x = -17 + i * 0.75, y = 4.6 - 0.35 * Math.abs(Math.sin(i * 0.42));
    const b = pieza(new THREE.SphereGeometry(0.11, 10, 8), brilla([0xff4040, 0xffd040, 0x40c0ff, 0x60ff70][i % 4], 1.8), x, y, -16.85, false);
    g.add(b);
    bombillas.push(b);
  }
  // carritos y farolas
  for (let i = 0; i < 4; i++) g.add(carrito(-12 + i * 0.9, -13.5, 0.2));
  for (const x of [-13, 13]) {
    g.add(cil(0.1, 0.12, 7, std(0x30343c, 0.5, 0.6), x, 3.5, -8, 10));
    g.add(bloque(1.2, 0.2, 0.5, std(0x30343c, 0.5, 0.6), x, 7, -8));
  }
  for (const [c, x, z] of [[0x9aa3ad, -11, -6], [0x404752, 11.5, -6], [0xe0ddd5, -11, 9]]) {
    const k = cocheGenerico(c);
    k.position.set(x, 0, z);
    g.add(k);
  }
  for (let i = 0; i < 7; i++) g.add(pino(-30 + i * 10, -28, 2, 0));
  g.pinta = (t) => bombillas.forEach((b, i) => b.material.color.setHex([0xff4040, 0xffd040, 0x40c0ff, 0x60ff70][(i + Math.floor(t * 3)) % 4]).multiplyScalar(1.8));
  return g;
}

export function carrito(x = 0, z = 0, ry = 0) {
  const g = new THREE.Group();
  const metal = std(0xc8ccd2, 0.3, 0.9);
  const cesta = new THREE.Mesh(new THREE.BoxGeometry(1.2, 0.8, 1.6), new THREE.MeshStandardMaterial({ color: 0xc8ccd2, metalness: 0.9, roughness: 0.3, wireframe: true }));
  cesta.position.y = 1.4;
  g.add(cesta, bloque(1.2, 0.05, 1.6, metal, 0, 1.0, 0), bloque(1.3, 0.08, 0.08, std(0xd4262c, 0.5), 0, 2.0, -0.95));
  for (const [a, b] of [[-0.5, -0.65], [0.5, -0.65], [-0.5, 0.65], [0.5, 0.65]]) g.add(cil(0.1, 0.1, 0.07, std(0x222222), a, 0.1, b, 12).rotateZ(Math.PI / 2));
  g.position.set(x, 0, z);
  g.rotation.y = ry;
  return g;
}

// Botella de cava (verde con cápsula dorada) o de vino
export function botella(color = 0x1f4d2b, capsula = 0xd8b04a) {
  const perfil = [[0, 0], [0.13, 0], [0.14, 0.03], [0.14, 0.42], [0.12, 0.5], [0.06, 0.6], [0.05, 0.74], [0.055, 0.76], [0, 0.76]].map(([r, y]) => new THREE.Vector2(r, y));
  const g = new THREE.Group();
  g.add(pieza(new THREE.LatheGeometry(perfil, 24), new THREE.MeshPhysicalMaterial({ color, roughness: 0.08, metalness: 0.1, clearcoat: 1, envMapIntensity: 1.4 })));
  g.add(cil(0.058, 0.064, 0.17, std(capsula, 0.3, 0.8), 0, 0.68, 0, 16));
  g.add(cil(0.141, 0.141, 0.15, std(0xf4ecd8, 0.8), 0, 0.28, 0, 24));
  return g;
}
export function cajaDulce(color = 0xc8352e, texto = 'POLVORONES') {
  const g = new THREE.Group();
  g.add(bloque(0.62, 0.22, 0.42, std(color, 0.6), 0, 0.11, 0, 0.03));
  const e = cartel(texto, 0.56, 0.12, '#f5e6c8', '#7a2a1a', 150);
  e.rotation.x = -Math.PI / 2;
  e.position.y = 0.222;
  g.add(e);
  return g;
}
export function turron() {
  const g = new THREE.Group();
  g.add(bloque(0.5, 0.12, 0.2, std(0xe8d7a6, 0.6), 0, 0.06, 0, 0.02));
  return g;
}
export function calcetin(color = 0xc62f3a) {
  const g = new THREE.Group();
  const m = std(color, 1);
  g.add(cil(0.08, 0.08, 0.34, m, 0, 0.17, 0, 12), cil(0.081, 0.081, 0.06, std(0xffffff, 1), 0, 0.3, 0, 12));
  const pie = cil(0.08, 0.08, 0.2, m, 0, 0.02, 0.08, 12);
  pie.rotation.x = Math.PI / 2;
  g.add(pie, bola(0.08, m, 0, 0.02, 0.18));
  return g;
}
export function corcho() {
  const g = new THREE.Group();
  g.add(cil(0.05, 0.055, 0.1, std(0xc9a26b, 0.9), 0, 0, 0, 12), cil(0.065, 0.065, 0.03, std(0xd8b04a, 0.3, 0.8), 0, 0.065, 0, 12));
  return g;
}
// espuma: bolitas blancas que salen disparadas desde un punto. e.pon(f 0..1)
export function espuma(n = 140) {
  const g = new THREE.Group();
  const mat = std(0xe2e0d8, 0.6);
  const geo = new THREE.SphereGeometry(1, 10, 8);
  const bolas = [];
  for (let i = 0; i < n; i++) {
    const b = new THREE.Mesh(geo, mat);
    const a = azar() * Math.PI * 2, v = 0.6 + azar() * 1.6;
    bolas.push({ b, vx: Math.cos(a) * v * 0.7, vz: Math.sin(a) * v * 0.7, vy: 1.6 + azar() * 2.2, s: 0.05 + azar() * 0.09 });
    g.add(b);
  }
  g.pon = (f) => {
    g.visible = f > 0;
    for (const { b, vx, vy, vz, s } of bolas) {
      const t = f * 1.4;
      b.position.set(vx * t, Math.max(0, vy * t - 2.4 * t * t), vz * t);
      b.scale.setScalar(s * (0.4 + Math.min(1, f * 3)));
    }
  };
  g.pon(0);
  return g;
}
// Divisor de frunk (panel rígido negro con ranuras) de ancho w
export function divisor(w, h = 0.42) {
  const g = new THREE.Group();
  g.add(bloque(w, h, 0.05, std(0x2a2c31, 0.55), 0, h / 2, 0, 0.02));
  for (let i = 0; i < 3; i++) g.add(bloque(0.16, 0.06, 0.055, std(0x111216, 0.8), -w * 0.3 + i * w * 0.3, h * 0.78, 0, 0.02));
  return g;
}

// ---------------------------------------------------------------- ep13
export function entradaCasa() {
  const g = new THREE.Group();
  const pav = grano('#a39c94', 18, 10, (x) => {
    x.strokeStyle = 'rgba(70,60,55,.35)';
    x.lineWidth = 3;
    for (let i = 0; i <= 512; i += 64) { x.beginPath(); x.moveTo(i, 0); x.lineTo(i, 512); x.stroke(); x.beginPath(); x.moveTo(0, i); x.lineTo(512, i); x.stroke(); }
  });
  g.add(suelo(60, 60, pav, 0.85));
  const fachada = std(0xf0e6d4, 0.95);
  g.add(bloque(26, 8, 1, fachada, 0, 4, -9, 0.03));
  g.add(bloque(26.4, 0.4, 1.4, std(0x8a4a3a, 0.8), 0, 8.1, -9, 0.03));
  // puerta con corona
  g.add(bloque(2.4, 4.0, 0.2, std(0x7a2f2a, 0.5), 0, 2.2, -8.45, 0.05));
  g.add(bloque(3.2, 0.3, 1.6, std(0xbdb7ad, 0.9), 0, 0.15, -7.9));
  const corona = pieza(new THREE.TorusGeometry(0.5, 0.15, 12, 30), std(0x2d6b3a, 0.8), 0, 3.0, -8.25);
  g.add(corona);
  for (let i = 0; i < 8; i++) g.add(pieza(new THREE.SphereGeometry(0.06, 8, 6), brilla(0xff3b3b, 1.4), Math.cos(i) * 0.5, 3.0 + Math.sin(i) * 0.5, -8.1, false));
  const ventana = brilla(0xffc778, 1.25);
  for (const x of [-8, -4.5, 4.5, 8]) for (const y of [2.6, 6.0]) {
    g.add(bloque(2.0, 1.7, 0.12, std(0xffffff), x, y, -8.46, 0.02));
    g.add(pieza(new THREE.PlaneGeometry(1.75, 1.45), ventana, x, y, -8.38, false));
  }
  for (const x of [-11.5, -2.5, 2.5, 11.5]) {
    const s = bola(0.9, std(0x2f6b3c, 0.9), x, 0.6, -7.7);
    s.scale.y = 0.7;
    g.add(s);
  }
  // luces de Navidad en el alero
  const luces = [];
  for (let i = 0; i < 52; i++) {
    const b = pieza(new THREE.SphereGeometry(0.1, 8, 6), brilla(0xffd27a, 1.8), -12.8 + i * 0.5, 7.7 - 0.2 * Math.abs(Math.sin(i * 0.6)), -8.35, false);
    luces.push(b);
    g.add(b);
  }
  for (let i = 0; i < 6; i++) g.add(pino(-28 + i * 11, -20, 2.2, 0xeef4fb));
  g.pinta = (t) => luces.forEach((b, i) => b.material.color.setHex(0xffd27a).multiplyScalar(1.2 + 0.8 * Math.abs(Math.sin(t * 3 + i))));
  return g;
}

// Maleta con ruedecitas (frente hacia +z)
export function maleta(color = 0x2f7fd1) {
  const g = new THREE.Group();
  const cuerpo = bloque(0.95, 1.35, 0.5, new THREE.MeshPhysicalMaterial({ color, roughness: 0.35, clearcoat: 0.6 }), 0, 0.78, 0, 0.1);
  g.add(cuerpo);
  for (const x of [-0.25, 0, 0.25]) g.add(bloque(0.06, 1.25, 0.03, std(0x1c3f6b, 0.6), x, 0.78, 0.26, 0.02));
  g.add(bloque(0.4, 0.06, 0.06, std(0x222222), 0, 1.55, 0, 0.03), bloque(0.05, 0.12, 0.05, std(0x222222), -0.17, 1.49, 0), bloque(0.05, 0.12, 0.05, std(0x222222), 0.17, 1.49, 0));
  const pegatina = cartel('NAVIDAD', 0.5, 0.25, '#ffe14d', '#c62f3a', 200);
  pegatina.position.set(0.12, 0.6, 0.262);
  pegatina.rotation.z = 0.2;
  g.add(pegatina);
  g.ruedas = [];
  for (const x of [-0.38, 0.38]) for (const z of [-0.18, 0.18]) {
    const r = cil(0.07, 0.07, 0.05, std(0x151515, 0.8), x, 0.07, z, 14);
    r.rotation.z = Math.PI / 2;
    g.add(r);
    g.ruedas.push(r);
  }
  g.esquina = new THREE.Vector3(0, 0.05, 0.26);
  return g;
}

// Raya en la pintura con forma de cara de Ramón (bigote incluido). Plano para pegar en la chapa.
export function rayaCara(w = 1.6, h = 0.55) {
  const c = document.createElement('canvas');
  c.width = 1024;
  c.height = 352;
  const x = c.getContext('2d');
  x.strokeStyle = 'rgba(235,240,248,.95)';
  x.lineCap = 'round';
  x.lineWidth = 18;
  const linea = (pts) => { x.beginPath(); pts.forEach(([a, b], i) => (i ? x.lineTo(a, b) : x.moveTo(a, b))); x.stroke(); };
  // contorno de cara redonda
  x.beginPath();
  x.ellipse(512, 176, 150, 140, 0, 0, Math.PI * 2);
  x.stroke();
  linea([[440, 140], [460, 150]]);
  linea([[560, 150], [585, 140]]);
  // bigote
  x.beginPath();
  x.moveTo(512, 220);
  x.quadraticCurveTo(450, 190, 420, 235);
  x.moveTo(512, 220);
  x.quadraticCurveTo(575, 190, 605, 235);
  x.stroke();
  // ruedecita (la de la maleta)
  x.beginPath();
  x.arc(820, 180, 55, 0, Math.PI * 2);
  x.stroke();
  linea([[790, 180], [850, 180]]);
  // arrastre
  x.lineWidth = 7;
  for (let i = 0; i < 6; i++) linea([[30, 150 + i * 12], [340, 165 + i * 8]]);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: t, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4 }));
  return m;
}

// Protector de umbral (tira negra con relieve que tapa el borde del maletero), ancho w
export function protectorUmbral(w = 2.0) {
  const g = new THREE.Group();
  const c = document.createElement('canvas');
  c.width = 512;
  c.height = 64;
  const x = c.getContext('2d');
  x.fillStyle = '#16171b';
  x.fillRect(0, 0, 512, 64);
  x.fillStyle = '#2b2d33';
  for (let i = 0; i < 512; i += 16) x.fillRect(i, 8, 8, 48);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  const mat = new THREE.MeshStandardMaterial({ map: t, roughness: 0.7 });
  g.add(bloque(w, 0.04, 0.34, mat, 0, 0.02, 0, 0.015));
  const labio = bloque(w, 0.22, 0.04, mat, 0, -0.09, -0.17, 0.015);
  g.add(labio);
  return g;
}

// Chispas cómicas 2D (en el lienzo) alrededor de un punto de pantalla
export function chispas(cx, x, y, t, fuerza = 1) {
  cx.save();
  cx.translate(x, y);
  cx.strokeStyle = '#ffe14d';
  cx.lineCap = 'round';
  for (let i = 0; i < 9; i++) {
    const a = i * 0.7 + t * 13, r0 = 20 + ((t * 9 + i) % 1) * 30, r1 = r0 + 40 * fuerza;
    cx.lineWidth = 8;
    cx.beginPath();
    cx.moveTo(Math.cos(a) * r0, Math.sin(a) * r0);
    cx.lineTo(Math.cos(a) * r1, Math.sin(a) * r1);
    cx.stroke();
  }
  cx.restore();
}
