// Episodio 5 (encerrado en el Tesla): aparcamiento de noche, lateral del coche y primeros planos de las puertas.
// Los primeros planos son esquemas orientativos: la forma exacta cambia según modelo y año.
import * as THREE from 'three';
import { toon, malla } from './personaje.js';
import { caja, azar } from './decorado.js';

const luz = (r, g, b, extra = {}) => new THREE.MeshBasicMaterial({ color: new THREE.Color(r, g, b), ...extra });
const cil = (r1, r2, h, color, x = 0, y = 0, z = 0, s = 28) =>
  malla(new THREE.CylinderGeometry(r1, r2, h, s), toon(color), x, y, z);

export function aparcamiento() {
  const g = new THREE.Group();
  const suelo = malla(new THREE.CircleGeometry(70, 48), toon(0x353b4d), 0, 0, 0);
  suelo.rotation.x = -Math.PI / 2;
  g.add(suelo);
  for (let x = -12; x <= 12; x += 3.4) g.add(caja(0.12, 0.02, 5.5, 0xd8dde8, x, 0.012, -4.5, 0.005));
  g.add(caja(34, 0.5, 0.4, 0x6a7186, 0, 0.25, -9.5, 0.08));
  for (const x of [-5.2, 5.4]) {
    g.add(cil(0.09, 0.12, 6.4, 0x59607a, x, 3.2, -8.4, 12), caja(1.1, 0.18, 0.4, 0x59607a, x - Math.sign(x) * 0.45, 6.35, -8.4));
    g.add(malla(new THREE.SphereGeometry(0.24, 16, 10), luz(2.6, 2.1, 1.2), x - Math.sign(x) * 0.85, 6.15, -8.4, false));
  }
  for (let i = 0; i < 22; i++) {
    const w = 1.6 + azar() * 1.6, h = 2 + azar() * 4.5;
    const x = -17 + i * 1.6, z = -15 - (i % 3) * 2;
    g.add(caja(w, h, 1, [0x262d4a, 0x2e2850, 0x1f3348][i % 3], x, h / 2, z, 0.05));
    for (let k = 0; k < 4; k++) if (azar() < 0.55) g.add(malla(new THREE.PlaneGeometry(0.22, 0.28), luz(1.1, 0.8, 0.35), x - w / 4 + azar() * w / 2, 0.8 + azar() * (h - 1.2), z + 0.52, false));
  }
  return g;
}

// Lateral del coche con dos puertas y cristales. g.abre(delantera 0..1, trasera 0..1)
export function lateral(color = 0xd6303f) {
  const g = new THREE.Group();
  const cristal = () => new THREE.MeshBasicMaterial({ color: 0xaad8ff, transparent: true, opacity: 0.06, depthWrite: false });
  const puerta = (x0) => {
    // bisagra en el borde delantero (izquierdo) de cada puerta
    const p = new THREE.Group();
    p.position.set(x0, 0, 0);
    const c = 1.23;
    p.add(caja(2.42, 1.15, 0.18, color, c, 1.0, 0, 0.06));
    p.add(caja(2.42, 0.16, 0.18, color, c, 3.28, 0, 0.06));
    p.add(caja(0.14, 1.75, 0.18, color, c - 1.14, 2.42, 0, 0.06), caja(0.14, 1.75, 0.18, color, c + 1.14, 2.42, 0, 0.06));
    const v = new THREE.Mesh(new THREE.PlaneGeometry(2.16, 1.66), cristal());
    v.position.set(c, 2.4, 0.02);
    p.add(v, caja(0.42, 0.07, 0.06, 0xc9ced8, c + 0.72, 1.42, 0.12, 0.03));
    g.add(p);
    return p;
  };
  const delantera = puerta(-2.5), trasera = puerta(0.04);
  // morro, maletero y ruedas
  g.add(caja(1.5, 0.95, 0.9, color, -3.35, 0.95, -0.4, 0.2), caja(1.4, 1.1, 0.9, color, 3.2, 1.0, -0.4, 0.2));
  g.add(caja(5.1, 0.18, 0.9, 0x1c1f29, 0, 0.42, -0.45, 0.05));
  for (const x of [-3.15, 3.05]) {
    const rueda = cil(0.62, 0.62, 0.35, 0x14161d, x, 0.62, 0.12);
    const llanta = cil(0.34, 0.34, 0.37, 0xc9ced8, x, 0.62, 0.13);
    rueda.rotation.x = llanta.rotation.x = Math.PI / 2;
    g.add(rueda, llanta);
  }
  // interior oscuro detrás de los cristales
  g.add(caja(5.0, 3.0, 0.1, 0x161a26, 0, 1.9, -1.55, 0.02), caja(5.0, 0.12, 1.5, 0x20242f, 0, 3.42, -0.75, 0.04));
  g.abre = (d = 0, t = 0) => {
    delantera.rotation.y = -1.25 * d;
    trasera.rotation.y = -1.25 * t;
  };
  return g;
}

// Panel interior de la puerta delantera: botón de apertura, botones de las ventanillas y palanca manual.
export function panelDelantero() {
  const g = new THREE.Group();
  g.add(caja(7, 6.4, 0.3, 0x4a5267, 0, 2.0, -0.35, 0.2));
  g.add(caja(6.2, 0.1, 0.1, 0x565d70, 0, 3.55, -0.14, 0.04));
  // reposabrazos
  g.add(caja(4.9, 1.15, 0.65, 0x242834, 0, 1.55, 0.05, 0.3));
  const boton = cil(0.27, 0.27, 0.14, 0x8f98ad, 1.15, 2.85, -0.12);
  boton.rotation.x = Math.PI / 2;
  g.add(boton, malla(new THREE.TorusGeometry(0.34, 0.04, 10, 32), toon(0x565d70), 1.15, 2.85, -0.14));
  for (let i = 0; i < 4; i++) {
    const par = Math.floor(i / 2);
    g.add(caja(0.38, 0.22, 0.34, 0xf1f4fb, 0.3 + (i % 2) * 0.48 + par * 1.1, 2.2, 0.22, 0.07));
  }
  // palanca manual, delante (a la izquierda) de los botones; gira por su extremo izquierdo
  const eje = new THREE.Group();
  eje.position.set(-1.35, 2.14, 0.22);
  eje.add(caja(0.9, 0.14, 0.34, 0xff9d2e, 0.45, 0.03, 0, 0.06));
  g.add(eje, caja(1.05, 0.05, 0.42, 0x0d0f15, -0.9, 2.1, 0.22, 0.02));
  g.tira = (k) => { eje.rotation.z = 0.62 * k; };
  g.pulsa = (k) => { boton.position.z = -0.12 - 0.07 * k; };
  g.puntos = { boton: [1.15, 2.85, 0], ventanillas: [1.3, 2.22, 0.35], palanca: [-0.9, 2.2, 0.4] };
  return g;
}

// Bolsillo inferior de la puerta trasera: tapa y cable de desbloqueo.
export function panelTrasero() {
  const g = new THREE.Group();
  g.add(caja(7, 6.4, 0.3, 0x4a5267, 0, 2.0, -0.75, 0.2));
  g.add(caja(4.4, 0.18, 1.1, 0x2c3141, 0, 1.2, -0.05, 0.07));
  g.add(caja(4.4, 0.16, 0.12, 0x8b96b0, 0, 1.27, 0.52, 0.05));
  g.add(caja(0.14, 0.8, 1.1, 0x69738c, -2.2, 1.6, -0.05, 0.05), caja(0.14, 0.8, 1.1, 0x69738c, 2.2, 1.6, -0.05, 0.05));
  g.add(caja(1.25, 0.04, 0.62, 0x07080c, 0.25, 1.31, -0.05, 0.01));
  const tapa = caja(1.3, 0.1, 0.66, 0xb9c2d6, 0.25, 1.36, -0.05, 0.04);
  const cable = new THREE.Group();
  const lazo = malla(new THREE.TorusGeometry(0.22, 0.055, 10, 28), toon(0xff9d2e), 0, 0, 0);
  const hilo = cil(0.04, 0.04, 0.6, 0xc9ced8, 0.45, 0, 0, 10);
  hilo.rotation.z = Math.PI / 2;
  cable.add(lazo, hilo);
  // tramo que une el lazo con el fondo del hueco
  const union = cil(0.035, 0.035, 1, 0x9aa3b8, 0, 0, 0, 8);
  const pie = new THREE.Vector3(0.55, 1.3, -0.05), punta = new THREE.Vector3(), eje = new THREE.Vector3(0, 1, 0);
  g.add(tapa, cable, union);
  g.pon = (quita, tira) => {
    tapa.position.set(0.25 + 1.0 * quita, 1.36 + 1.6 * Math.sin(Math.min(1, quita) * Math.PI * 0.5), -0.05);
    tapa.rotation.z = -0.9 * quita;
    cable.visible = quita > 0.15;
    cable.position.set(0.15 - 1.15 * tira, 1.42 + 0.75 * Math.min(1, quita), 0.15);
    union.visible = cable.visible;
    punta.copy(cable.position).add(new THREE.Vector3(0.74, 0, 0));
    const d = punta.clone().sub(pie);
    union.position.copy(pie).addScaledVector(d, 0.5);
    union.scale.set(1, d.length(), 1);
    union.quaternion.setFromUnitVectors(eje, d.normalize());
  };
  g.pon(0, 0);
  g.puntos = { tapa: [0.25, 1.45, 0.1], cable: [-0.35, 2.2, 0.2] };
  return g;
}
