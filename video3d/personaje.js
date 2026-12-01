// Muñeco 3D estilo cómic: cabeza blanca redonda, extremidades finas y cara expresiva.
import * as THREE from 'three';

const rampa = (() => {
  const d = new Uint8Array([110, 110, 110, 255, 185, 185, 185, 255, 255, 255, 255, 255]);
  const t = new THREE.DataTexture(d, 3, 1);
  t.minFilter = t.magFilter = THREE.NearestFilter;
  t.needsUpdate = true;
  return t;
})();

export const toon = (color, extra = {}) => new THREE.MeshToonMaterial({ color, gradientMap: rampa, ...extra });
const NEGRO = new THREE.MeshBasicMaterial({ color: 0x0b0b10 });
const BORDE = new THREE.MeshBasicMaterial({ color: 0x0b0b10, side: THREE.BackSide });

export function malla(geo, mat, x = 0, y = 0, z = 0, sombra = true) {
  const m = new THREE.Mesh(geo, mat);
  m.position.set(x, y, z);
  m.castShadow = sombra;
  m.receiveShadow = true;
  return m;
}

function conBorde(m, s = 1.07) {
  const b = new THREE.Mesh(m.geometry, BORDE);
  b.scale.setScalar(s);
  m.add(b);
  return m;
}

const ARRIBA = new THREE.Vector3(0, 1, 0);
function tramo(mesh, a, b) {
  const d = new THREE.Vector3().subVectors(b, a);
  const l = d.length();
  mesh.position.copy(a).addScaledVector(d, 0.5);
  mesh.quaternion.setFromUnitVectors(ARRIBA, d.normalize());
  mesh.scale.set(1, l, 1);
}

// Logo de Tesla (la «T») en la parte delantera de la camiseta. Desde el episodio 5, solo Paco (decisión de Vic).
function logoTesla(radio) {
  const c = document.createElement('canvas');
  c.width = c.height = 512;
  const x = c.getContext('2d');
  x.fillStyle = '#ffffff';
  // arco superior
  x.beginPath();
  x.moveTo(52, 108);
  x.quadraticCurveTo(256, 18, 460, 108);
  x.lineTo(436, 150);
  x.quadraticCurveTo(256, 80, 76, 150);
  x.closePath();
  x.fill();
  // travesaño y palo de la T
  x.beginPath();
  x.moveTo(96, 178);
  x.quadraticCurveTo(170, 140, 236, 138);
  x.lineTo(256, 176);
  x.lineTo(276, 138);
  x.quadraticCurveTo(342, 140, 416, 178);
  x.quadraticCurveTo(404, 214, 376, 224);
  x.quadraticCurveTo(342, 196, 304, 194);
  x.lineTo(256, 470);
  x.lineTo(208, 194);
  x.quadraticCurveTo(170, 196, 136, 224);
  x.quadraticCurveTo(108, 214, 96, 178);
  x.closePath();
  x.fill();
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 8;
  const m = new THREE.Mesh(new THREE.CylinderGeometry(radio, radio, 0.46, 32, 1, true, -0.72, 1.44), toon(0xffffff, { map: t, transparent: true, alphaTest: 0.4 }));
  m.position.y = 1.42;
  return m;
}

export class Muneco {
  constructor({ cuerpo, gorro, bigote = false, ancho = 1, logo = false }) {
    this.g = new THREE.Group();
    this.tronco = new THREE.Group();
    this.g.add(this.tronco);
    const torso = conBorde(malla(new THREE.CapsuleGeometry(0.34 * ancho, 0.42, 8, 20), toon(cuerpo), 0, 1.38, 0));
    this.tronco.add(torso);
    if (logo) this.tronco.add(logoTesla(0.352 * ancho));
    this.tronco.add(malla(new THREE.TorusGeometry(0.33 * ancho, 0.045, 8, 28).rotateX(Math.PI / 2), toon(0x222233), 0, 1.13, 0));

    this.cabeza = new THREE.Group();
    this.cabeza.position.set(0, 2.22, 0);
    this.tronco.add(this.cabeza);
    const craneo = conBorde(malla(new THREE.SphereGeometry(0.52, 40, 30), toon(0xfbf6ee, { emissive: 0x2a241c })), 1.045);
    craneo.receiveShadow = false;
    this.cabeza.add(craneo);

    const enCara = (x, y, s = 1.005) => new THREE.Vector3(x, y, Math.sqrt(Math.max(0.01, 0.27 - x * x - y * y)) * s);
    this.ojos = [-1, 1].map((k) => {
      const o = new THREE.Group();
      o.position.copy(enCara(0.17 * k, 0.07));
      o.lookAt(o.position.clone().multiplyScalar(2));
      const pupila = malla(new THREE.SphereGeometry(0.07, 18, 12), NEGRO, 0, 0, 0, false);
      pupila.scale.set(1, 1.3, 0.35);
      const brillo = malla(new THREE.SphereGeometry(0.022, 8, 8), new THREE.MeshBasicMaterial({ color: 0xffffff }), 0.022, 0.035, 0.028, false);
      pupila.add(brillo);
      brillo.scale.set(1, 0.77, 2.8);
      const equis = new THREE.Group();
      for (const a of [0.78, -0.78]) {
        const p = malla(new THREE.BoxGeometry(0.19, 0.035, 0.03), NEGRO, 0, 0, 0.02, false);
        p.rotation.z = a;
        equis.add(p);
      }
      o.add(pupila, equis);
      this.cabeza.add(o);
      return { o, pupila, equis };
    });
    this.cejas = [-1, 1].map((k) => {
      const c = malla(new THREE.CapsuleGeometry(0.022, 0.14, 4, 8).rotateZ(Math.PI / 2), NEGRO, 0, 0, 0, false);
      c.position.copy(enCara(0.18 * k, 0.23, 1.04));
      this.cabeza.add(c);
      return { c, k };
    });
    const boca = (geo, y) => {
      const m = malla(geo, NEGRO, 0, 0, 0, false);
      m.position.copy(enCara(0, y, 1.02));
      m.rotation.x = -Math.asin(y / 0.52);
      this.cabeza.add(m);
      return m;
    };
    this.bocas = {
      sonrisa: boca(new THREE.TorusGeometry(0.13, 0.026, 8, 20, Math.PI).rotateZ(Math.PI), -0.11),
      triste: boca(new THREE.TorusGeometry(0.10, 0.026, 8, 20, Math.PI), -0.24),
      abierta: boca(new THREE.CircleGeometry(0.15, 28, Math.PI, Math.PI), -0.12),
      o: boca(new THREE.CircleGeometry(0.075, 24), -0.18),
      plana: boca(new THREE.BoxGeometry(0.2, 0.032, 0.02), -0.17),
    };
    this.lengua = malla(new THREE.CircleGeometry(0.07, 20), new THREE.MeshBasicMaterial({ color: 0xe0485a }), 0, -0.085, 0.004, false);
    this.bocas.abierta.add(this.lengua);

    if (bigote) {
      for (const k of [-1, 1]) {
        const b = malla(new THREE.SphereGeometry(0.1, 16, 10), toon(0x3b2416), 0.085 * k, -0.065, 0.525);
        b.scale.set(1.25, 0.45, 0.35);
        b.rotation.z = -0.28 * k;
        this.cabeza.add(b);
      }
    }
    const gm = toon(gorro);
    const casco = conBorde(malla(new THREE.SphereGeometry(0.535, 36, 18, 0, Math.PI * 2, 0, Math.PI * 0.30), gm, 0, 0.025, 0), 1.035);
    const visera = malla(new THREE.CylinderGeometry(0.28, 0.28, 0.045, 24, 1, false, -Math.PI / 2, Math.PI), gm, 0, 0.35, 0.35);
    visera.rotation.x = 0.12;
    this.cabeza.add(casco, visera, malla(new THREE.SphereGeometry(0.05, 12, 8), gm, 0, 0.57, 0));

    const miembro = (r) => malla(new THREE.CylinderGeometry(r, r, 1, 10), NEGRO);
    const bola = (r, mat) => conBorde(malla(new THREE.SphereGeometry(r, 16, 12), mat), 1.15);
    this.brazos = [-1, 1].map((k) => {
      const a = miembro(0.045), b = miembro(0.042), mano = bola(0.095, toon(0xfbf6ee));
      this.tronco.add(a, b, mano);
      return { k, a, b, mano, hombro: new THREE.Vector3(0.31 * k * ancho, 1.58, 0) };
    });
    this.piernas = [-1, 1].map((k) => {
      const a = miembro(0.055), b = miembro(0.05), pie = bola(0.13, toon(0x222233));
      pie.scale.set(1, 0.65, 1.5);
      this.g.add(a, b, pie);
      return { k, a, b, pie };
    });
    this.pose({});
    this.cara('feliz');
  }

  // izq/der: posición de la mano respecto al muñeco. agacha: 0..1. inclina: rad hacia delante.
  pose({ izq = [-0.55, 0.95, 0.05], der = [0.55, 0.95, 0.05], inclina = 0, agacha = 0, paso = 0, ladea = 0 }) {
    this.tronco.rotation.set(inclina, 0, ladea);
    const baja = agacha * 0.4;
    this.tronco.position.set(0, -baja + (1 - Math.cos(inclina)) * 1.0, -Math.sin(inclina) * 1.0);
    const manos = [izq, der];
    this.brazos.forEach((br, i) => {
      const m = new THREE.Vector3(...manos[i]);
      const codo = br.hombro.clone().lerp(m, 0.5).add(new THREE.Vector3(br.k * 0.16, -0.1, -0.06));
      tramo(br.a, br.hombro, codo);
      tramo(br.b, codo, m);
      br.mano.position.copy(m);
    });
    this.piernas.forEach((p) => {
      const cad = new THREE.Vector3(0.16 * p.k, 1.05 - baja, -Math.sin(inclina) * 0.05);
      const sw = Math.sin(paso + (p.k > 0 ? Math.PI : 0));
      const pie = new THREE.Vector3(0.24 * p.k, 0.09 + Math.max(0, sw) * (paso ? 0.18 : 0), (paso ? sw * 0.3 : 0));
      const rod = cad.clone().lerp(pie, 0.5).add(new THREE.Vector3(p.k * 0.05, 0, 0.08 + agacha * 0.35));
      tramo(p.a, cad, rod);
      tramo(p.b, rod, pie);
      p.pie.position.copy(pie).add(new THREE.Vector3(0, 0, 0.07));
    });
  }

  cara(nombre, habla = 0) {
    const C = {
      feliz: ['sonrisa', 1, 0.0, 0],
      risa: ['abierta', 0.12, -0.15, 0.03],
      sorpresa: ['o', 1.35, -0.1, 0.07],
      chulo: ['sonrisa', 0.6, 0.35, -0.01],
      enfado: ['triste', 0.8, 0.45, -0.03],
      triste: ['triste', 0.85, -0.38, 0.0],
      cegado: ['o', 0, -0.35, 0.03],
      duda: ['plana', 0.9, -0.2, 0.02],
    }[nombre];
    let [b, ojo, ceja, alto] = C;
    if (habla > 0.5 && b !== 'abierta') b = habla > 0.78 ? 'abierta' : 'o';
    for (const [k, m] of Object.entries(this.bocas)) m.visible = k === b;
    this.bocas.abierta.scale.y = nombre === 'risa' ? 1 + habla * 0.5 : 0.75;
    for (const o of this.ojos) {
      o.equis.visible = nombre === 'cegado';
      o.pupila.visible = nombre !== 'cegado';
      o.pupila.scale.y = 1.3 * ojo;
    }
    for (const { c, k } of this.cejas) {
      c.rotation.z = ceja * k;
      c.position.y = 0.23 + alto + (nombre === 'chulo' && k > 0 ? 0.06 : 0);
    }
  }
}
