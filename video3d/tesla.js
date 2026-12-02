// Coches de la serie desde el episodio 10 (pedido de Vic, 02/12/2026): parecidos a un Model 3 (Paco) y un
// Model Y (Ramón). Morro liso sin parrilla, faros finos, techo de cristal negro, llantas aero. SIN logos ni nombres.
// Pieza nueva: no la usan los episodios 1-9 (decorado.js sigue igual).
// Carrocería «loft»: secciones superelípticas a lo largo del coche (chapa lisa, pasos de rueda tallados).
// Ejes: z+ = morro, x = ancho, y = arriba. 1 m ≈ 1,6 unidades (los muñecos miden ~2,8).
import * as THREE from 'three';

const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const suave = (a, b, v) => { const t = clamp((v - a) / (b - a)); return t * t * (3 - 2 * t); };
const mix = (a, b, k) => a + (b - a) * k;
const sp = (v, e) => Math.sign(v) * Math.abs(v) ** e;

export const pintura = (color) => new THREE.MeshPhysicalMaterial({
  color, metalness: 0.4, roughness: 0.32, clearcoat: 1, clearcoatRoughness: 0.05, envMapIntensity: 1.1, vertexColors: true,
});
const CRISTAL = new THREE.MeshPhysicalMaterial({ color: 0x080a0f, metalness: 0.2, roughness: 0.05, clearcoat: 1, clearcoatRoughness: 0.02, envMapIntensity: 1.5 });
const NEGRO = new THREE.MeshStandardMaterial({ color: 0x0c0d11, roughness: 0.5, metalness: 0.2 });
const GOMA = new THREE.MeshStandardMaterial({ color: 0x17181c, roughness: 0.88 });
export const FORRO = new THREE.MeshStandardMaterial({ color: 0x2b2e35, roughness: 0.85 });
const luz = (r, g, b) => new THREE.MeshBasicMaterial({ color: new THREE.Color(r, g, b) });

// Curva por puntos (z, valor) con interpolación suave (Catmull-Rom monótona en z)
function curva(pts) {
  const p = [...pts].sort((a, b) => a[0] - b[0]);
  return (z) => {
    if (z <= p[0][0]) return p[0][1];
    if (z >= p[p.length - 1][0]) return p[p.length - 1][1];
    let i = 0;
    while (z > p[i + 1][0]) i++;
    const [z0, y0] = p[i], [z1, y1] = p[i + 1];
    const ym = p[i - 1] ? p[i - 1][1] : y0, yp = p[i + 2] ? p[i + 2][1] : y1;
    const zm = p[i - 1] ? p[i - 1][0] : z0 - 1, zp = p[i + 2] ? p[i + 2][0] : z1 + 1;
    const m0 = ((y1 - ym) / (z1 - zm)) * (z1 - z0), m1 = ((yp - y0) / (zp - z0)) * (z1 - z0);
    const t = (z - z0) / (z1 - z0), t2 = t * t, t3 = t2 * t;
    return (2 * t3 - 3 * t2 + 1) * y0 + (t3 - 2 * t2 + t) * m0 + (-2 * t3 + 3 * t2) * y1 + (t3 - t2) * m1;
  };
}

const MODELOS = {
  m3: {
    largo: 3.92, ruedaR: 0.6, ejeD: 2.32, ejeT: -2.3, faro: 'finos',
    arriba: curva([[3.95, 0.98], [3.8, 1.1], [3.5, 1.2], [3.0, 1.3], [2.0, 1.38], [1.3, 1.42], [0, 1.45], [-2.4, 1.5], [-3.3, 1.56], [-3.75, 1.5], [-3.95, 1.24]]),
    abajo: curva([[3.95, 0.62], [3.75, 0.4], [3.4, 0.33], [-3.4, 0.35], [-3.8, 0.46], [-3.95, 0.7]]),
    ancho: curva([[3.95, 0.98], [3.75, 1.26], [3.3, 1.43], [2.4, 1.5], [-2.4, 1.5], [-3.4, 1.42], [-3.8, 1.26], [-3.95, 1.05]]),
    cabina: { z0: 1.36, z1: -3.18, techo: curva([[1.36, 1.4], [0.9, 1.72], [0.3, 2.08], [-0.4, 2.27], [-1.2, 2.24], [-2.1, 1.98], [-2.8, 1.66], [-3.18, 1.48]]) },
  },
  my: {
    largo: 3.92, ruedaR: 0.64, ejeD: 2.3, ejeT: -2.32, faro: 'barra',
    arriba: curva([[3.95, 1.0], [3.8, 1.16], [3.5, 1.3], [3.0, 1.43], [2.0, 1.53], [1.3, 1.58], [0, 1.62], [-2.2, 1.66], [-3.2, 1.7], [-3.7, 1.64], [-3.95, 1.36]]),
    abajo: curva([[3.95, 0.66], [3.75, 0.45], [3.4, 0.38], [-3.4, 0.4], [-3.8, 0.52], [-3.95, 0.78]]),
    ancho: curva([[3.95, 1.0], [3.75, 1.3], [3.3, 1.47], [2.4, 1.55], [-2.4, 1.55], [-3.4, 1.47], [-3.8, 1.3], [-3.95, 1.08]]),
    cabina: { z0: 1.42, z1: -3.55, techo: curva([[1.42, 1.56], [0.95, 1.9], [0.35, 2.32], [-0.4, 2.6], [-1.4, 2.66], [-2.4, 2.56], [-3.05, 2.3], [-3.4, 1.92], [-3.55, 1.68]]) },
  },
};

const NT = 2.3, NB = 4.5; // exponentes de la sección (hombro redondo, bajos planos)
const M = 72; // puntos por sección

// Sección de la carrocería en z: lista de [x, y, oscuro]
function seccionCuerpo(D, z, op) {
  const a = D.ancho(z), yt = D.arriba(z), yb = D.abajo(z), yc = mix(yb, yt, 0.5);
  const sale = [];
  for (let i = 0; i < M; i++) {
    const th = -Math.PI / 2 + (i / M) * Math.PI * 2;
    const c = Math.cos(th), s = Math.sin(th);
    const n = s > 0 ? NT : NB;
    let x = a * sp(c, 2 / n);
    let y = yc + (s > 0 ? yt - yc : yc - yb) * sp(s, 2 / n);
    let osc = 0;
    // pasos de rueda: la parte baja exterior sube hasta el arco
    for (const zw of [D.ejeD, D.ejeT]) {
      const R = D.ruedaR + 0.26, dz = z - zw;
      if (Math.abs(dz) < R && s < 0.35 && Math.abs(x) > a - 0.7) {
        const arco = D.ruedaR - 0.02 + Math.sqrt(R * R - dz * dz);
        if (y < arco) { y = arco; osc = 1; }
      }
    }
    // frunk: hueco con paredes casi verticales
    if (op.frunk && s > 0) {
      const { z0, z1, prof, ai } = op.frunk;
      const dz = suave(z0, z0 + 0.06, z) * suave(z1, z1 - 0.06, z);
      const dx = suave(ai, ai - 0.05, Math.abs(x));
      if (dz * dx > 0.001) { y -= prof * dz * dx; if (dz * dx > 0.5) osc = 1; }
    }
    // maletero trasero: por detrás de zc la chapa se corta a la altura del umbral (el resto va en el portón)
    if (op.umbral && z < op.umbral.zc && y > op.umbral.y) {
      y = op.umbral.y;
      if (Math.abs(x) < a - 0.25) osc = 1;
    }
    sale.push([x, y, osc]);
  }
  return sale;
}

// Sección del habitáculo de cristal
function seccionCabina(D, z, recorte) {
  const a0 = D.ancho(z) * 0.87, a1 = D.ancho(z) * 0.5;
  const base = D.arriba(z) - 0.1;
  const h = Math.max(0.001, D.cabina.techo(z) - base);
  const sale = [];
  for (let i = 0; i < M; i++) {
    const th = -Math.PI / 2 + (i / M) * Math.PI * 2;
    const c = Math.cos(th), s = Math.sin(th);
    const v = s > 0 ? sp(s, 2 / 3.0) : 0;
    let y = s > 0 ? base + h * v : base - 0.05;
    const x = sp(c, 2 / 3.0) * mix(a0, a1, v);
    if (recorte && y < recorte) y = recorte;
    sale.push([x, y, 0]);
  }
  return sale;
}

// Une secciones en una malla cerrada con tapas
function loft(zs, seccion, mat, colorOscuro = 0.13) {
  const pos = [], col = [], idx = [];
  zs.forEach((z) => {
    for (const [x, y, o] of seccion(z)) {
      pos.push(x, y, z);
      const k = o ? colorOscuro : 1;
      col.push(k, k, k);
    }
  });
  const S = zs.length;
  for (let j = 0; j < S - 1; j++) {
    for (let i = 0; i < M; i++) {
      const a = j * M + i, b = j * M + ((i + 1) % M), c = (j + 1) * M + i, d = (j + 1) * M + ((i + 1) % M);
      if (zs[j + 1] < zs[j]) idx.push(a, b, c, b, d, c);
      else idx.push(a, c, b, b, c, d);
    }
  }
  // tapas: centro de cada extremo
  for (const [j, sentido] of [[0, 1], [S - 1, -1]]) {
    let cxs = 0, cys = 0;
    for (let i = 0; i < M; i++) { cxs += pos[(j * M + i) * 3]; cys += pos[(j * M + i) * 3 + 1]; }
    const ci = pos.length / 3;
    pos.push(cxs / M, cys / M, zs[j]);
    col.push(1, 1, 1);
    const haciaAtras = zs[S - 1] < zs[0];
    for (let i = 0; i < M; i++) {
      const a = j * M + i, b = j * M + ((i + 1) % M);
      const fuera = (sentido > 0) === haciaAtras; // la tapa mira hacia fuera del coche
      if (fuera) idx.push(ci, b, a); else idx.push(ci, a, b);
    }
  }
  for (let i = 0; i < idx.length; i += 3) { const t = idx[i + 1]; idx[i + 1] = idx[i + 2]; idx[i + 2] = t; } // caras hacia fuera
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  geo.setAttribute('color', new THREE.Float32BufferAttribute(col, 3));
  geo.setIndex(idx);
  geo.computeVertexNormals();
  const m = new THREE.Mesh(geo, mat);
  m.castShadow = m.receiveShadow = true;
  return m;
}

const pasos = (z0, z1, n) => Array.from({ length: n }, (_, i) => mix(z0, z1, i / (n - 1)));

// Llanta aero (disco con radios suaves pintados)
let texAero = null;
function aero() {
  if (texAero) return texAero;
  const c = document.createElement('canvas');
  c.width = c.height = 512;
  const x = c.getContext('2d');
  const g = x.createRadialGradient(256, 256, 30, 256, 256, 256);
  g.addColorStop(0, '#dfe3e8');
  g.addColorStop(0.7, '#b4bac2');
  g.addColorStop(1, '#858b94');
  x.fillStyle = g;
  x.fillRect(0, 0, 512, 512);
  x.translate(256, 256);
  for (let i = 0; i < 5; i++) {
    x.rotate((Math.PI * 2) / 5);
    x.fillStyle = 'rgba(28,31,38,.6)';
    x.beginPath();
    x.moveTo(60, -16);
    x.quadraticCurveTo(170, -70, 238, -40);
    x.lineTo(238, 30);
    x.quadraticCurveTo(170, 0, 60, 16);
    x.closePath();
    x.fill();
  }
  x.fillStyle = '#5b616b';
  x.beginPath();
  x.arc(0, 0, 48, 0, Math.PI * 2);
  x.fill();
  x.strokeStyle = 'rgba(20,22,28,.85)';
  x.lineWidth = 12;
  x.beginPath();
  x.arc(0, 0, 246, 0, Math.PI * 2);
  x.stroke();
  texAero = new THREE.CanvasTexture(c);
  texAero.colorSpace = THREE.SRGBColorSpace;
  texAero.anisotropy = 8;
  return texAero;
}

function rueda(r, ancho, lado) {
  const g = new THREE.Group();
  const giro = new THREE.Group();
  g.add(giro);
  const perfil = [];
  for (let i = 0; i <= 14; i++) {
    const a = -Math.PI / 2 + (i / 14) * Math.PI;
    perfil.push(new THREE.Vector2(r * 0.72 + Math.cos(a) * r * 0.28, Math.sin(a) * ancho * 0.5));
  }
  giro.add(new THREE.Mesh(new THREE.LatheGeometry(perfil, 48).rotateZ(Math.PI / 2), GOMA));
  const disco = new THREE.Mesh(new THREE.CircleGeometry(r * 0.74, 48), new THREE.MeshPhysicalMaterial({
    map: aero(), metalness: 0.55, roughness: 0.32, clearcoat: 0.6, envMapIntensity: 1.2,
  }));
  disco.rotation.y = (lado * Math.PI) / 2;
  disco.position.x = lado * ancho * 0.4;
  const interior = new THREE.Mesh(new THREE.CircleGeometry(r * 0.74, 32), GOMA);
  interior.rotation.y = (-lado * Math.PI) / 2;
  interior.position.x = -lado * ancho * 0.3;
  giro.add(disco, interior);
  g.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
  g.gira = (a) => (giro.rotation.x = a);
  g.desinfla = (k) => { // 0 = bien, 1 = muy baja
    giro.scale.set(1, 1 - 0.22 * k, 1 + 0.12 * k);
    giro.position.y = -r * 0.22 * k;
  };
  return g;
}

// Opciones: frunk (maletero delantero que se abre, con hueco), porton (Model Y: portón con hueco de carga)
export function tesla(tipo = 'm3', color = 0xc81e28, { frunk = false, porton = false } = {}) {
  const D = MODELOS[tipo];
  const g = new THREE.Group();
  const mat = pintura(color);
  const partes = {};
  const op = {};
  if (frunk) op.frunk = { z0: 1.55, z1: 3.45, prof: 0.62, ai: 1.02 };
  const zUmbral = -2.75, yUmbral = 1.08;
  if (porton) op.umbral = { zc: zUmbral, y: yUmbral };
  const L = D.largo;
  const zs = [...pasos(L, 3.6, 10), ...pasos(3.55, -3.55, 150).slice(0), ...pasos(-3.6, -L, 10)];
  const cuerpo = loft(zs, (z) => seccionCuerpo(D, z, op), mat);
  g.add(cuerpo);
  partes.cuerpo = cuerpo;

  // habitáculo de cristal (con portón, la parte trasera va en el portón)
  const C = D.cabina;
  const finCab = porton ? zUmbral + 0.02 : C.z1;
  g.add(loft(pasos(C.z0, finCab, 80), (z) => seccionCabina(D, z), CRISTAL));

  // tapa del frunk: la chapa original encima del hueco
  if (frunk) {
    const { z0, z1, ai } = op.frunk;
    const filas = pasos(z0 - 0.02, z1 + 0.02, 40), cols = 24;
    const pos = [], idx = [];
    for (const z of filas) {
      const a = D.ancho(z), yt = D.arriba(z), yb = D.abajo(z), yc = mix(yb, yt, 0.5);
      for (let i = 0; i <= cols; i++) {
        const x = mix(-ai - 0.08, ai + 0.08, i / cols);
        const u = Math.min(0.999, Math.abs(x) / a);
        pos.push(x, yc + (yt - yc) * (1 - u ** NT) ** (1 / NT) + 0.012, z);
      }
    }
    for (let j = 0; j < filas.length - 1; j++) {
      for (let i = 0; i < cols; i++) {
        const a = j * (cols + 1) + i, b = a + 1, c = a + cols + 1, d = c + 1;
        idx.push(a, c, b, b, c, d);
      }
    }
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
    geo.setAttribute('color', new THREE.Float32BufferAttribute(new Array(pos.length).fill(1), 3));
    geo.setIndex(idx);
    geo.computeVertexNormals();
    const tapa = new THREE.Mesh(geo, mat.clone());
    tapa.material.side = THREE.DoubleSide;
    tapa.castShadow = tapa.receiveShadow = true;
    const bis = new THREE.Group();
    const yb = D.arriba(z0) + 0.02;
    bis.position.set(0, yb, z0);
    tapa.position.set(0, -yb, -z0);
    bis.add(tapa);
    g.add(bis);
    partes.tapa = bis;
    partes.frunk = { centro: new THREE.Vector3(0, D.arriba((z0 + z1) / 2) - op.frunk.prof, (z0 + z1) / 2), ancho: ai * 2, largo: z1 - z0 };
  }

  // portón: chapa por encima del umbral + cristal trasero, con bisagra en el techo
  if (porton) {
    const zb = zUmbral, yb = C.techo(zb) - 0.02;
    const bis = new THREE.Group();
    bis.position.set(0, yb, zb);
    const chapa = loft([...pasos(zUmbral, -3.6, 40), ...pasos(-3.65, -L, 8)], (z) => seccionCuerpo(D, z, {}).map(([x, y]) => [x, Math.max(y, yUmbral + 0.005), 0]), mat);
    const cris = loft(pasos(zUmbral - 0.02, C.z1, 30), (z) => seccionCabina(D, z, yUmbral + 0.3), CRISTAL);
    for (const p of [chapa, cris]) { p.position.set(0, -yb, -zb); bis.add(p); }
    const pil = new THREE.Mesh(new THREE.BoxGeometry(2.0, 0.045, 0.04), luz(2.4, 0.15, 0.12));
    pil.position.set(0, D.arriba(-3.9) + 0.02 - yb, -3.93 - zb);
    bis.add(pil);
    g.add(bis);
    partes.porton = bis;
    partes.umbral = new THREE.Vector3(0, yUmbral, -3.72);
    // fondo oscuro del hueco de carga (se ve al abrir)
    const fondo = new THREE.Mesh(new THREE.PlaneGeometry(2.3, 1.3), new THREE.MeshBasicMaterial({ color: 0x07080b }));
    fondo.position.set(0, yUmbral + 0.66, zUmbral + 0.04);
    fondo.rotation.y = Math.PI;
    fondo.visible = false;
    g.add(fondo);
    partes.fondo = fondo;
  }

  // luces: faros finos y pilotos; el Y nuevo lleva barra de luz delantera
  const zF = 3.68;
  for (const k of [-1, 1]) {
    const faro = new THREE.Mesh(new THREE.CapsuleGeometry(0.05, 0.7, 4, 12).rotateZ(Math.PI / 2), luz(2.6, 2.8, 3.0));
    const xF = D.ancho(zF) * 0.66;
    faro.position.set(k * xF, D.arriba(zF) - 0.1, zF + 0.1);
    faro.rotation.set(0, -k * 0.62, k * 0.1);
    g.add(faro);
    const zP = -3.78;
    const pil = new THREE.Mesh(new THREE.CapsuleGeometry(0.055, 0.45, 4, 10).rotateZ(Math.PI / 2), luz(2.3, 0.12, 0.1));
    pil.position.set(k * D.ancho(zP) * 0.7, D.arriba(zP) - 0.12, zP - 0.06);
    pil.rotation.y = k * 0.6;
    g.add(pil);
  }
  if (D.faro === 'barra') {
    const barra = new THREE.Mesh(new THREE.BoxGeometry(1.45, 0.022, 0.03), luz(2.2, 2.4, 2.6));
    barra.position.set(0, D.arriba(3.9) + 0.0, 3.92);
    g.add(barra);
  }
  // morro liso, sin parrilla: solo una toma baja muy discreta; difusor trasero oscuro
  const toma = new THREE.Mesh(new THREE.BoxGeometry(1.2, 0.08, 0.05), NEGRO);
  toma.position.set(0, D.abajo(3.9) + 0.1, 3.94);
  const difusor = new THREE.Mesh(new THREE.BoxGeometry(1.9, 0.14, 0.06), NEGRO);
  difusor.position.set(0, D.abajo(-3.9) + 0.12, -3.95);
  g.add(toma, difusor);
  // retrovisores, juntas de puertas y manetas enrasadas
  const yC = D.arriba(0.9);
  for (const k of [-1, 1]) {
    const r = new THREE.Mesh(new THREE.SphereGeometry(0.17, 16, 10), NEGRO);
    r.scale.set(0.65, 0.5, 1);
    r.position.set(k * (D.ancho(1.05) * 0.86 + 0.1), yC + 0.1, 1.05);
    g.add(r);
    for (const z of [1.2, -0.6, -2.15]) {
      const l = new THREE.Mesh(new THREE.BoxGeometry(0.016, (D.arriba(z) - 0.72) * 0.82, 0.016), NEGRO);
      l.position.set(k * D.ancho(z) * 0.995, (D.arriba(z) + 0.62) / 2 + 0.05, z);
      g.add(l);
    }
    for (const z of [0.45, -1.15]) {
      const m = new THREE.Mesh(new THREE.BoxGeometry(0.03, 0.045, 0.3), NEGRO);
      m.position.set(k * D.ancho(z) * 0.97, D.arriba(z) - 0.25, z);
      g.add(m);
    }
  }
  g.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });

  // ruedas (la cara exterior a ras de la chapa)
  const ruedas = [];
  for (const z of [D.ejeD, D.ejeT]) {
    for (const k of [-1, 1]) {
      const r = rueda(D.ruedaR, 0.46, k);
      r.position.set(k * (D.ancho(z) - 0.3), D.ruedaR, z);
      g.add(r);
      ruedas.push(r);
    }
  }
  // sombra de contacto suave
  const c = document.createElement('canvas');
  c.width = c.height = 128;
  const x = c.getContext('2d');
  const gr = x.createRadialGradient(64, 64, 8, 64, 64, 64);
  gr.addColorStop(0, 'rgba(0,0,0,.55)');
  gr.addColorStop(1, 'rgba(0,0,0,0)');
  x.fillStyle = gr;
  x.fillRect(0, 0, 128, 128);
  const ao = new THREE.Mesh(new THREE.PlaneGeometry(4.0, 9.0).rotateX(-Math.PI / 2),
    new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(c), transparent: true, depthWrite: false }));
  ao.position.y = 0.015;
  ao.renderOrder = -1;
  g.add(ao);

  return {
    g, ruedas, partes, D, mat,
    puntos: {
      carga: new THREE.Vector3(-D.ancho(-3.3) * 0.97, D.arriba(-3.3) - 0.14, -3.3), // tapa de carga: trasera izquierda
      morro: new THREE.Vector3(0, 1.0, L),
      techo: new THREE.Vector3(0, C.techo(-0.8), -0.8),
    },
    alto: (z) => D.arriba(z),
    gira(a) { for (const r of ruedas) r.gira(a); },
    abreFrunk(a) {
      if (!partes.tapa) return;
      partes.tapa.rotation.x = -a * 1.2;
    },
    abrePorton(a) {
      if (!partes.porton) return;
      partes.porton.rotation.x = a * 1.25;
      partes.fondo.visible = a > 0.02;
    },
  };
}
