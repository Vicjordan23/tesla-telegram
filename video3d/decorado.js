// Coches, objetos y escenarios. Todo generado con código (sin modelos ni logotipos).
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { toon, malla } from './personaje.js';

export const caja = (w, h, d, color, x = 0, y = 0, z = 0, r = 0.08) =>
  malla(new RoundedBoxGeometry(w, h, d, 3, Math.min(r, w / 2.1, h / 2.1, d / 2.1)), toon(color), x, y, z);

let semilla = 7;
export const azar = () => ((semilla = (semilla * 16807) % 2147483647) / 2147483647);

function rectRedondo(p, w, h, r, cx = 0, cy = 0) {
  const x = cx - w / 2, y = cy - h / 2;
  p.moveTo(x + r, y);
  p.lineTo(x + w - r, y);
  p.quadraticCurveTo(x + w, y, x + w, y + r);
  p.lineTo(x + w, y + h - r);
  p.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
  p.lineTo(x + r, y + h);
  p.quadraticCurveTo(x, y + h, x, y + h - r);
  p.lineTo(x, y + r);
  p.quadraticCurveTo(x, y, x + r, y);
  return p;
}

// Recorrido del borde del hueco delantero (donde van la goma y la tira).
export function curvaHueco(w, d, r, y) {
  const s = rectRedondo(new THREE.Shape(), w, d, r);
  const pts = s.getSpacedPoints(160).map((p) => new THREE.Vector3(p.x, y, p.y));
  pts.pop();
  return new THREE.CatmullRomCurve3(pts, true);
}

export function coche(color) {
  const g = new THREE.Group();
  const pintura = toon(color);
  // cubierta delantera con hueco (z+ es el morro)
  const forma = rectRedondo(new THREE.Shape(), 3.7, 2.7, 0.75);
  forma.holes.push(rectRedondo(new THREE.Path(), 2.45, 1.7, 0.55));
  const deck = malla(new THREE.ExtrudeGeometry(forma, { depth: 0.62, bevelEnabled: true, bevelSize: 0.09, bevelThickness: 0.09, bevelSegments: 4, curveSegments: 24 }), pintura);
  deck.rotation.x = Math.PI / 2;
  deck.position.y = 1.1;
  g.add(deck);
  // interior del hueco
  const pared = rectRedondo(new THREE.Shape(), 2.5, 1.75, 0.57);
  pared.holes.push(rectRedondo(new THREE.Path(), 2.3, 1.55, 0.48));
  const forro = malla(new THREE.ExtrudeGeometry(pared, { depth: 0.62, bevelEnabled: false, curveSegments: 24 }), toon(0x6c7280));
  forro.rotation.x = Math.PI / 2;
  forro.position.y = 1.04;
  g.add(forro, caja(2.7, 0.1, 1.95, 0x585e6b, 0, 0.42, 0));
  for (let i = -5; i <= 5; i++) g.add(caja(0.05, 0.03, 1.35, 0x4a505c, i * 0.2, 0.485, 0, 0.01));
  g.add(caja(3.55, 0.28, 2.55, color, 0, 0.23, 0, 0.12));
  // faros, parrilla inferior
  for (const k of [-1, 1]) {
    const faro = malla(new THREE.CapsuleGeometry(0.05, 0.55, 4, 10).rotateZ(Math.PI / 2), new THREE.MeshBasicMaterial({ color: 0xdff4ff }), 1.15 * k, 0.86, 1.43, false);
    faro.rotation.z = 0.14 * k;
    g.add(faro);
  }
  g.add(caja(1.7, 0.22, 0.1, 0x14161c, 0, 0.35, 1.34, 0.05));
  // habitáculo
  g.add(caja(3.6, 0.85, 3.4, color, 0, 0.68, -3.0, 0.35));
  const perfil = new THREE.Shape();
  perfil.moveTo(1.45, 1.05);
  perfil.quadraticCurveTo(2.3, 2.45, 3.35, 2.42);
  perfil.quadraticCurveTo(4.5, 2.35, 4.75, 1.05);
  perfil.lineTo(1.45, 1.05);
  const cris = malla(new THREE.ExtrudeGeometry(perfil, { depth: 3.0, bevelEnabled: true, bevelSize: 0.08, bevelThickness: 0.12, bevelSegments: 3, curveSegments: 24 }), toon(0x1d2a3f));
  cris.rotation.y = Math.PI / 2;
  cris.position.x = -1.5;
  g.add(cris);
  for (const k of [-1, 1]) {
    g.add(caja(0.34, 0.2, 0.42, color, 1.93 * k, 1.35, -1.75, 0.1));
    for (const z of [-0.35, -3.9]) {
      const rueda = malla(new THREE.CylinderGeometry(0.55, 0.55, 0.42, 32).rotateZ(Math.PI / 2), toon(0x17181d), 1.74 * k, 0.55, z);
      const llanta = malla(new THREE.CylinderGeometry(0.33, 0.33, 0.44, 8).rotateZ(Math.PI / 2), toon(0xc9ced8), 0, 0, 0);
      rueda.add(llanta);
      g.add(rueda);
    }
  }
  // capó con bisagra atrás
  const capo = new THREE.Group();
  capo.position.set(0, 1.2, -1.12);
  const hoja = caja(2.9, 0.13, 2.25, color, 0, 0.03, 1.15, 0.065);
  const forroCapo = caja(2.5, 0.05, 1.9, 0x2b2f38, 0, -0.045, 1.15, 0.02);
  capo.add(hoja, forroCapo);
  g.add(capo);
  // goma del borde
  const curva = curvaHueco(2.4, 1.65, 0.53, 1.19);
  const goma = malla(new THREE.TubeGeometry(curva, 200, 0.055, 10, true), toon(0x14151a));
  g.add(goma);
  return { g, capo, goma, abre: (a) => (capo.rotation.x = -a * 1.15) };
}

export function tira() {
  const curva = curvaHueco(2.27, 1.52, 0.47, 1.045);
  const mat = new THREE.MeshBasicMaterial({ color: 0xffffff });
  const geo = new THREE.TubeGeometry(curva, 300, 0.036, 8, true);
  const m = new THREE.Mesh(geo, mat);
  const total = geo.index.count;
  return {
    m, curva,
    pon(frac, brillo = 1) {
      m.visible = frac > 0.001;
      geo.setDrawRange(0, Math.floor((total * Math.min(1, frac)) / 48) * 48);
      mat.color.setRGB(2.6 * brillo, 2.35 * brillo, 1.9 * brillo);
    },
  };
}

export function llaves() {
  const g = new THREE.Group();
  const oro = toon(0xffc93c, { emissive: 0x3a2800 });
  g.add(malla(new THREE.TorusGeometry(0.13, 0.035, 10, 28).rotateX(Math.PI / 2), oro));
  for (const [a, l] of [[0.3, 0.34], [-0.45, 0.28]]) {
    const k = new THREE.Group();
    k.rotation.y = a;
    k.add(caja(0.065, 0.04, l, 0xd9dde6, 0, 0, 0.13 + l / 2, 0.015), caja(0.1, 0.04, 0.07, 0xd9dde6, 0.05, 0, 0.1 + l, 0.01));
    g.add(k);
  }
  g.add(caja(0.22, 0.09, 0.3, 0xd62839, -0.2, 0.02, -0.12, 0.05));
  return g;
}

export function bolsa(w, h, d, color) {
  const g = new THREE.Group();
  g.add(caja(w, h, d, color, 0, h / 2, 0, 0.07));
  for (const z of [-d * 0.28, d * 0.28]) {
    g.add(malla(new THREE.TorusGeometry(w * 0.22, 0.022, 8, 20, Math.PI), toon(0x6b4a2b), 0, h - 0.01, z));
  }
  return g;
}

export function linterna() {
  const g = new THREE.Group();
  const cuerpo = malla(new THREE.CylinderGeometry(0.17, 0.17, 0.62, 24).rotateX(Math.PI / 2), toon(0x2a2d35), 0, 0, -0.18);
  const boca = malla(new THREE.CylinderGeometry(0.34, 0.2, 0.34, 28).rotateX(Math.PI / 2), toon(0xf2b705), 0, 0, 0.3);
  const lente = new THREE.Mesh(new THREE.CircleGeometry(0.3, 32), new THREE.MeshBasicMaterial({ color: 0x777766 }));
  lente.position.z = 0.475;
  const asa = malla(new THREE.TorusGeometry(0.2, 0.04, 8, 24, Math.PI).rotateY(Math.PI / 2), toon(0x14151a), 0, 0.14, -0.12);
  const haz = new THREE.Mesh(
    new THREE.CylinderGeometry(1.15, 0.28, 3.0, 40, 1, true).rotateX(Math.PI / 2),
    new THREE.MeshBasicMaterial({ color: 0xfff2c0, transparent: true, opacity: 0.1, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide }),
  );
  haz.position.z = 2.0;
  g.add(cuerpo, boca, lente, asa, haz);
  return {
    g,
    enciende(v, conHaz = true) {
      lente.material.color.setRGB(0.45 + 3 * v, 0.45 + 2.8 * v, 0.4 + 2.2 * v);
      haz.visible = conHaz && v > 0.05;
    },
  };
}

function arbol(x, z, s) {
  const g = new THREE.Group();
  g.add(malla(new THREE.CylinderGeometry(0.14, 0.2, 1.1, 8), toon(0x6d4426), 0, 0.55, 0));
  for (let i = 0; i < 3; i++) g.add(malla(new THREE.ConeGeometry(1.1 - i * 0.28, 1.3, 9), toon(i % 2 ? 0x2f8f5b : 0x27764d), 0, 1.45 + i * 0.7, 0));
  g.position.set(x, 0, z);
  g.scale.setScalar(s);
  return g;
}

export function calle() {
  const g = new THREE.Group();
  const cesped = malla(new THREE.CircleGeometry(90, 60).rotateX(-Math.PI / 2), toon(0x5cab52), 0, -0.02, 0, false);
  const asfalto = malla(new THREE.PlaneGeometry(26, 17).rotateX(-Math.PI / 2), toon(0x666b78), -4, 0, 0, false);
  g.add(cesped, asfalto);
  for (let x = -14.4; x <= 6.4; x += 5.2) g.add(caja(0.09, 0.012, 6.5, 0xe9e9ef, x + 0.0, 0.006, -1.5, 0.004));
  for (let i = 0; i < 46; i++) {
    const x = -45 + azar() * 80, z = -13 - azar() * 24;
    g.add(arbol(x, z, 0.8 + azar() * 1.1));
  }
  for (let i = 0; i < 9; i++) {
    const m = malla(new THREE.SphereGeometry(9 + azar() * 9, 24, 14), toon(i % 2 ? 0x3f8c62 : 0x4f9c58), -60 + i * 14, -5, -48 - azar() * 12, false);
    m.scale.y = 0.65;
    g.add(m);
  }
  const ventanas = [];
  for (const [x, z, c] of [[8.6, -10, 0xf3d9b1], [-12.5, -11, 0xd98c7a], [-3, -17, 0xa9c4e0]]) {
    const casa = new THREE.Group();
    casa.add(caja(4.4, 3.2, 3.2, c, 0, 1.6, 0, 0.1));
    const techo = malla(new THREE.ConeGeometry(3.6, 1.9, 4), toon(0x8c3b32), 0, 4.1, 0);
    techo.rotation.y = Math.PI / 4;
    casa.add(techo, caja(0.9, 1.7, 0.1, 0x6d4426, 0, 0.85, 1.62));
    for (const k of [-1.35, 1.35]) {
      const v = new THREE.Mesh(new THREE.PlaneGeometry(0.95, 0.95), new THREE.MeshBasicMaterial({ color: 0x35506b }));
      v.position.set(k, 1.9, 1.62);
      casa.add(v);
      ventanas.push(v);
    }
    casa.position.set(x, 0, z);
    g.add(casa);
  }
  const nubes = new THREE.Group();
  for (let i = 0; i < 11; i++) {
    const n = new THREE.Group();
    for (let j = 0; j < 4; j++) {
      const b = malla(new THREE.SphereGeometry(0.7 + azar() * 0.8, 16, 10), new THREE.MeshBasicMaterial({ color: 0xffffff }), j * 1.1, azar() * 0.4, 0, false);
      n.add(b);
    }
    n.scale.set(1, 0.6, 0.6);
    n.position.set(-45 + i * 8 + azar() * 4, 9 + azar() * 10, -40 - azar() * 8);
    nubes.add(n);
  }
  g.add(nubes);
  return { g, ventanas, nubes };
}

export function cartel(texto, w, h, fondo, color, tam = 150) {
  const c = document.createElement('canvas');
  c.width = 1024;
  c.height = Math.round((1024 * h) / w);
  const x = c.getContext('2d');
  x.fillStyle = fondo;
  x.fillRect(0, 0, c.width, c.height);
  x.fillStyle = color;
  x.font = `900 ${tam}px "Arial Black", Arial`;
  x.textAlign = 'center';
  x.textBaseline = 'middle';
  const filas = texto.split('\n');
  filas.forEach((f, i) => x.fillText(f, 512, c.height / 2 + (i - (filas.length - 1) / 2) * tam * 1.15, 980));
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  return new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: t }));
}

export function ferreteria() {
  const g = new THREE.Group();
  g.add(malla(new THREE.PlaneGeometry(40, 30).rotateX(-Math.PI / 2), toon(0xc9b79c), 0, 0, 0, false));
  g.add(malla(new THREE.PlaneGeometry(40, 18), toon(0x2f6f8f), 0, 9, -5, false));
  const colores = [0xe63946, 0xf4a261, 0x2a9d8f, 0xe9c46a, 0x6a4c93, 0xf1faee];
  for (let n = 0; n < 5; n++) {
    g.add(caja(14, 0.14, 1.0, 0x8a5a34, 0, 0.7 + n * 1.25, -4.4));
    for (let x = -6.4; x < 6.6; x += 0.75) {
      const h = 0.45 + azar() * 0.55, c = colores[Math.floor(azar() * colores.length)];
      g.add(azar() > 0.5 ? caja(0.55, h, 0.55, c, x, 0.77 + n * 1.25 + h / 2, -4.4)
        : malla(new THREE.CylinderGeometry(0.26, 0.26, h, 18), toon(c), x, 0.77 + n * 1.25 + h / 2, -4.4));
    }
  }
  const r = cartel('FERRETERÍA', 5.2, 1.0, '#f2b705', '#14151a', 140);
  r.position.set(0, 6.95, -3.8);
  g.add(r);
  return g;
}

export function restaurante() {
  const g = new THREE.Group();
  g.add(malla(new THREE.PlaneGeometry(40, 30).rotateX(-Math.PI / 2), toon(0x6b3f2a), 0, 0, 0, false));
  g.add(malla(new THREE.PlaneGeometry(40, 18), toon(0x7a2338), 0, 9, -5, false));
  for (let x = -6; x <= 6; x += 3) {
    g.add(caja(1.7, 2.4, 0.12, 0xe9c46a, x, 4.2, -4.9), caja(1.45, 2.15, 0.14, 0x1c2a4a, x, 4.2, -4.88));
    const lampara = new THREE.Mesh(new THREE.SphereGeometry(0.16, 16, 10), new THREE.MeshBasicMaterial({ color: new THREE.Color(2.4, 1.6, 0.6) }));
    lampara.position.set(x + 1.5, 4.9, -4.7);
    g.add(lampara);
  }
  g.add(malla(new THREE.CylinderGeometry(1.35, 1.35, 0.12, 40), toon(0xf7f3ea), 0, 1.15, 0.35));
  g.add(malla(new THREE.CylinderGeometry(0.12, 0.35, 1.1, 16), toon(0x3b2416), 0, 0.55, 0.35));
  for (const x of [-0.75, 0.75]) g.add(malla(new THREE.CylinderGeometry(0.36, 0.3, 0.05, 30), toon(0xffffff), x, 1.24, 0.65));
  const tarta = new THREE.Group();
  tarta.add(malla(new THREE.CylinderGeometry(0.22, 0.22, 0.22, 24), toon(0x7b3f00), 0, 0.11, 0),
    malla(new THREE.SphereGeometry(0.07, 14, 10), toon(0xd62839), 0, 0.28, 0));
  tarta.position.set(-0.75, 1.26, 0.65);
  g.add(tarta, malla(new THREE.CylinderGeometry(0.05, 0.05, 0.4, 10), toon(0xf1faee), 0, 1.41, 0.2));
  const llama = new THREE.Mesh(new THREE.SphereGeometry(0.07, 12, 10), new THREE.MeshBasicMaterial({ color: new THREE.Color(3, 1.7, 0.4) }));
  llama.position.set(0, 1.7, 0.2);
  llama.scale.y = 1.7;
  g.add(llama);
  const cuenta = cartel('LA CUENTA\n· · · · · · ·\n· · · · · · ·\n· · · · · · ·\nTOTAL: ¡AY!', 0.8, 1.35, '#ffffff', '#14151a', 120);
  g.add(cuenta);
  return { g, tarta, llama, cuenta };
}

export function laboratorio() {
  const g = new THREE.Group();
  g.add(malla(new THREE.PlaneGeometry(40, 40).rotateX(-Math.PI / 2), toon(0x9aa6c4), 0, 0, 0, false));
  const cubo = bolsa(0.9, 1.25, 0.7, 0xc98a4b);
  g.add(cubo);
  const aro = new THREE.Group();
  const bombillas = [];
  for (let i = 0; i < 8; i++) {
    const a = (i / 8) * Math.PI * 2 + Math.PI / 8;
    const b = new THREE.Mesh(new THREE.SphereGeometry(0.13, 18, 12), new THREE.MeshBasicMaterial({ color: new THREE.Color(1.7, 1.5, 1.0) }));
    b.position.set(Math.cos(a) * 2.1, 2.9, Math.sin(a) * 2.1);
    aro.add(b);
    bombillas.push(b);
  }
  const hilo = malla(new THREE.TorusGeometry(2.1, 0.025, 8, 80).rotateX(Math.PI / 2), toon(0x333a4d), 0, 2.9, 0, false);
  aro.add(hilo);
  const una = new THREE.Mesh(new THREE.SphereGeometry(0.3, 24, 16), new THREE.MeshBasicMaterial({ color: new THREE.Color(2.0, 1.75, 1.1) }));
  una.position.set(-2.1, 2.9, 0.4);
  g.add(aro, una);
  return { g, cubo, aro, bombillas, hilo, una };
}
