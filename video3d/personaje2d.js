// Paco y Ramón dibujados en 2D (canvas) para ponerlos sobre un fondo 3D.
// Mismos rasgos que en personaje.js: cabeza blanca redonda, gorra, extremidades negras; Ramón con bigote y más ancho.
// Unidades: los pies en (0,0), hacia arriba negativo; el muñeco mide unas 3 unidades.

export const PERSONAJES = {
  paco: { cuerpo: '#1fb6a6', sombra: '#14897d', gorro: '#ffc43d', gorroSombra: '#dd9d16', ancho: 1, logo: true },
  ramon: { cuerpo: '#f47b20', sombra: '#c65c0c', gorro: '#33384a', gorroSombra: '#20242f', ancho: 1.28, bigote: true },
};
const TINTA = '#0b0b10';
const PIEL = '#fbf6ee';
const PIEL_SOMBRA = '#e2d6c6';
const GROSOR = 0.055;

// forma con volumen plano: relleno, media luna de sombra (recortada) y borde grueso
function forma(c, trazo, color, sombra, dx = 0.16, dy = -0.1) {
  c.beginPath(); trazo(); c.fillStyle = sombra || color; c.fill();
  if (sombra) {
    c.save();
    c.beginPath(); trazo(); c.clip();
    c.translate(-dx, dy);
    c.beginPath(); trazo(); c.fillStyle = color; c.fill();
    c.restore();
  }
  c.beginPath(); trazo(); c.strokeStyle = TINTA; c.lineWidth = GROSOR; c.stroke();
}
const elipse = (c, x, y, rx, ry, g = 0) => c.ellipse(x, y, Math.max(0.001, rx), Math.max(0.001, ry), g, 0, Math.PI * 2);
function linea(c, puntos, ancho, color = TINTA) {
  c.beginPath();
  c.moveTo(...puntos[0]);
  if (puntos.length === 3) c.quadraticCurveTo(...puntos[1], ...puntos[2]);
  else c.lineTo(...puntos[1]);
  c.strokeStyle = color; c.lineWidth = ancho; c.stroke();
}

function logoTesla(c, x, y, s, color = '#fff') {
  c.save();
  c.translate(x - s / 2, y - s / 2);
  c.scale(s / 512, s / 512);
  c.fillStyle = color;
  c.beginPath();
  c.moveTo(52, 108); c.quadraticCurveTo(256, 18, 460, 108); c.lineTo(436, 150); c.quadraticCurveTo(256, 80, 76, 150); c.closePath();
  c.moveTo(96, 178); c.quadraticCurveTo(170, 140, 236, 138); c.lineTo(256, 176); c.lineTo(276, 138);
  c.quadraticCurveTo(342, 140, 416, 178); c.quadraticCurveTo(404, 214, 376, 224); c.quadraticCurveTo(342, 196, 304, 194);
  c.lineTo(256, 470); c.lineTo(208, 194); c.quadraticCurveTo(170, 196, 136, 224); c.quadraticCurveTo(108, 214, 96, 178); c.closePath();
  c.fill();
  c.restore();
}

function mano(c, x, y, g, gesto) {
  c.save();
  c.translate(x, y);
  c.rotate(g);
  if (gesto === 'indice') forma(c, () => c.roundRect(-0.045, -0.27, 0.09, 0.22, 0.045), PIEL);
  if (gesto === 'abierta') for (const a of [-0.55, 0, 0.55]) {
    c.save(); c.rotate(a); forma(c, () => c.roundRect(-0.04, -0.23, 0.08, 0.18, 0.04), PIEL); c.restore();
  }
  forma(c, () => elipse(c, 0, 0, 0.125, 0.12), PIEL, PIEL_SOMBRA, 0.05, -0.03);
  c.restore();
}

const CARAS = {
  // boca, apertura de ojos, inclinación de cejas, altura de cejas
  feliz: ['sonrisa', 1, 0.0, 0],
  risa: ['risa', 0.15, -0.15, 0.04],
  sorpresa: ['o', 1.4, -0.12, 0.1],
  panico: ['grito', 1.55, -0.45, 0.08],
  chulo: ['ladeada', 0.55, 0.32, -0.01],
  enfado: ['dientes', 0.85, 0.48, -0.05],
  triste: ['triste', 0.85, -0.4, 0.0],
  duda: ['plana', 0.9, -0.22, 0.03],
};

function cara(c, nombre, habla, mira, parpadea, bigote) {
  const [bocaBase, ojo, ceja, alto] = CARAS[nombre];
  for (const k of [-1, 1]) {
    const x = 0.215 * k + mira * 0.05, y = -0.04;
    const a = parpadea ? 0.06 : ojo;
    if (a < 0.3) {
      linea(c, [[x - 0.1, y], [x, y - (nombre === 'risa' ? 0.1 : -0.02)], [x + 0.1, y]], 0.045);
    } else {
      if (a > 1.2) forma(c, () => elipse(c, x, y, 0.135, 0.125 * a), '#fff');
      const r = a > 1.2 ? 0.062 : 0.085;
      c.beginPath(); elipse(c, x + mira * 0.03, y, r, r * 1.3 * Math.min(a, 1.15)); c.fillStyle = TINTA; c.fill();
      c.beginPath(); elipse(c, x + mira * 0.03 + 0.028, y - 0.04, 0.027, 0.027); c.fillStyle = '#fff'; c.fill();
    }
    const cy = -0.27 - alto - (nombre === 'chulo' && k > 0 ? 0.07 : 0);
    const dy = Math.sin(ceja) * 0.1 * k;
    linea(c, [[x - 0.12, cy + dy], [x, cy - 0.035], [x + 0.12, cy - dy]], bigote ? 0.065 : 0.048);
  }
  let boca = bocaBase;
  if (habla > 0.25 && boca !== 'risa' && boca !== 'grito') boca = habla > 0.7 ? 'habla2' : 'habla1';
  const bx = mira * 0.06, by = bigote ? 0.27 : 0.22;
  const abierta = (w, h) => {
    const labio = () => { c.moveTo(bx - w, by - h * 0.35); c.quadraticCurveTo(bx, by - h * 0.55, bx + w, by - h * 0.35); c.bezierCurveTo(bx + w * 0.8, by + h, bx - w * 0.8, by + h, bx - w, by - h * 0.35); c.closePath(); };
    forma(c, labio, '#5a1520');
    c.save(); c.beginPath(); labio(); c.clip();
    c.beginPath(); elipse(c, bx, by + h * 0.62, w * 0.6, h * 0.38); c.fillStyle = '#e8596a'; c.fill(); c.restore();
  };
  if (boca === 'sonrisa') linea(c, [[bx - 0.15, by - 0.03], [bx, by + 0.14], [bx + 0.15, by - 0.03]], 0.05);
  else if (boca === 'ladeada') linea(c, [[bx - 0.13, by + 0.04], [bx + 0.03, by + 0.11], [bx + 0.17, by - 0.07]], 0.05);
  else if (boca === 'triste') linea(c, [[bx - 0.12, by + 0.09], [bx, by - 0.05], [bx + 0.12, by + 0.09]], 0.05);
  else if (boca === 'plana') linea(c, [[bx - 0.11, by + 0.05], [bx + 0.11, by + 0.02]], 0.05);
  else if (boca === 'o') forma(c, () => elipse(c, bx, by + 0.04, 0.075, 0.09), '#5a1520');
  else if (boca === 'dientes') {
    forma(c, () => c.roundRect(bx - 0.15, by - 0.04, 0.3, 0.13, 0.05), '#fff');
    linea(c, [[bx - 0.15, by + 0.025], [bx + 0.15, by + 0.025]], 0.025);
  } else if (boca === 'risa') abierta(0.2, 0.17 + 0.05 * habla);
  else if (boca === 'grito') abierta(0.17, 0.2 + 0.07 * habla);
  else if (boca === 'habla2') abierta(0.15, 0.15);
  else abierta(0.11, 0.08);
  if (bigote) {
    forma(c, () => {
      c.moveTo(bx, 0.1);
      c.bezierCurveTo(bx + 0.13, 0.03, bx + 0.25, 0.09, bx + 0.34, 0.24);
      c.bezierCurveTo(bx + 0.22, 0.2, bx + 0.1, 0.23, bx, 0.17);
      c.bezierCurveTo(bx - 0.1, 0.23, bx - 0.22, 0.2, bx - 0.34, 0.24);
      c.bezierCurveTo(bx - 0.25, 0.09, bx - 0.13, 0.03, bx, 0.1);
      c.closePath();
    }, '#4a2d19');
  }
}

function gorra(c, p, mira) {
  forma(c, () => {
    c.moveTo(-0.6, -0.31);
    c.bezierCurveTo(-0.63, -0.98, 0.63, -0.98, 0.6, -0.31);
    c.quadraticCurveTo(0, -0.52, -0.6, -0.31);
    c.closePath();
  }, p.gorro, p.gorroSombra);
  forma(c, () => {
    const x = mira * 0.14;
    c.moveTo(x - 0.46, -0.38);
    c.quadraticCurveTo(x, -0.55, x + 0.46, -0.38);
    c.quadraticCurveTo(x, -0.24, x - 0.46, -0.38);
    c.closePath();
  }, p.gorro, p.gorroSombra, 0.05, -0.05);
  forma(c, () => elipse(c, 0, -0.84, 0.07, 0.05), p.gorro);
}

/**
 * Dibuja un personaje. x,y: posición de los pies en píxeles; s: píxeles por unidad.
 * izq/der: [x, y, gesto] de cada mano en unidades, respecto a la cadera (y negativa hacia arriba).
 * habla 0..1, mira -1..1, ladea (radianes), estira (squash & stretch, 1 = normal).
 * ropa: cambia colores solo en esa llamada (p. ej. Paco con camiseta roja y logo negro en la tanda Ricks Clips).
 */
export function dibuja2d(c, quien, { x, y, s, t = 0, cara: nombre = 'feliz', habla = 0, mira = 0, ladea = 0, estira = 1, izq, der, ropa }) {
  const p = { ...PERSONAJES[quien], ...(ropa || {}) };
  const a = p.ancho;
  c.save();
  c.translate(x, y);
  c.scale(s, s);
  c.lineCap = 'round';
  c.lineJoin = 'round';
  // sombra de contacto
  c.beginPath(); elipse(c, 0, 0.01, 0.75 * a, 0.13); c.fillStyle = 'rgba(10,14,30,.34)'; c.fill();
  const respira = Math.sin(t * 2.6 + (quien === 'ramon' ? 1.7 : 0)) * 0.012;
  const e = estira + respira;
  // piernas y zapatillas
  for (const k of [-1, 1]) {
    linea(c, [[0.17 * k * a, -0.95 * e], [0.27 * k, -0.52], [0.3 * k, -0.12]], 0.12);
    forma(c, () => elipse(c, 0.35 * k, -0.09, 0.22, 0.11), '#262a3d', '#161826', 0.07, -0.04);
  }
  c.translate(0, -0.95 * e);
  c.rotate(ladea);
  c.scale(2 - e, e);
  const hombro = -0.55;
  const manos = [izq || [-0.72 * a, 0.08, 'puno'], der || [0.72 * a, 0.08, 'puno']];
  const brazo = (i) => {
    const k = i ? 1 : -1, [mx, my, gesto] = manos[i];
    const h = [0.3 * k * a, hombro];
    const codo = [(h[0] + mx) / 2 + k * 0.28, (h[1] + my) / 2 + 0.14];
    linea(c, [h, codo, [mx, my]], 0.105);
    mano(c, mx, my, Math.atan2(my - codo[1], mx - codo[0]) + Math.PI / 2, gesto);
  };
  // torso
  forma(c, () => {
    const w = 0.4 * a;
    c.moveTo(-w * 0.82, -0.72);
    c.bezierCurveTo(-w * 0.3, -0.88, w * 0.3, -0.88, w * 0.82, -0.72);
    c.bezierCurveTo(w * 1.2, -0.45, w * (p.bigote ? 1.4 : 1.1), 0.02, w * 0.7, 0.07);
    c.bezierCurveTo(w * 0.3, 0.16, -w * 0.3, 0.16, -w * 0.7, 0.07);
    c.bezierCurveTo(-w * (p.bigote ? 1.4 : 1.1), 0.02, -w * 1.2, -0.45, -w * 0.82, -0.72);
    c.closePath();
  }, p.cuerpo, p.sombra);
  linea(c, [[-0.36 * a, -0.03], [0, 0.06], [0.36 * a, -0.03]], 0.085, '#222233');
  if (p.logo) logoTesla(c, 0, -0.36, 0.38, p.logoColor);
  // cabeza (las manos van después para que puedan ponerse delante de la cara)
  c.save();
  c.translate(mira * 0.05, -1.42 - habla * 0.035);
  c.rotate(-ladea * 0.5 + Math.sin(t * 7) * habla * 0.035);
  forma(c, () => elipse(c, 0, 0, 0.66, 0.64), PIEL, PIEL_SOMBRA, 0.14, -0.1);
  const ciclo = (t + (quien === 'ramon' ? 1.3 : 0)) % 3.1;
  cara(c, nombre, habla, mira, ciclo < 0.11 && nombre !== 'sorpresa' && nombre !== 'panico', p.bigote);
  gorra(c, p, mira);
  c.restore();
  brazo(0);
  brazo(1);
  c.restore();
}
