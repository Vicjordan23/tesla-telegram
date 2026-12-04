// Atrezo 2D compartido de los episodios 22-23 (estilo Ricks Clips 3): contornos gruesos y colores planos.
import { cx, texto } from './motor_dib.js';
import { forma } from './objetos2d.js';

export const en = (x, y, s, g, fn) => { cx.save(); cx.translate(x, y); cx.rotate(g); cx.scale(s, s); fn(); cx.restore(); };
export const mano = (x, y, s, [hx, hy]) => [x + hx * s, y - 0.95 * s + hy * s];

export function taza(x, y, s = 1, g = 0, llena = 1) {
  en(x, y, s, g, () => {
    forma(cx, () => { cx.moveTo(-70, -80); cx.lineTo(70, -80); cx.lineTo(55, 80); cx.quadraticCurveTo(0, 100, -55, 80); cx.closePath(); }, '#f4f1ea', 9);
    forma(cx, () => cx.arc(82, -5, 34, -1.3, 1.3), 'rgba(0,0,0,0)', 14);
    if (llena) forma(cx, () => cx.ellipse(0, -80, 70, 14, 0, 0, 7), '#5b3416', 7);
    cx.fillStyle = '#c4452e'; cx.fillRect(-62, -20, 124, 26);
  });
}
export function mancha(x, y, r, color = '#4a2a10', t = 0) {
  cx.save(); cx.fillStyle = color; cx.strokeStyle = '#1a0d04'; cx.lineWidth = 6;
  cx.beginPath();
  for (let i = 0; i <= 40; i++) {
    const a = (i / 40) * Math.PI * 2, rr = r * (0.82 + 0.18 * Math.sin(a * 5 + 1.3) + 0.04 * Math.sin(t * 3 + a * 3));
    cx[i ? 'lineTo' : 'moveTo'](x + Math.cos(a) * rr * 1.25, y + Math.sin(a) * rr * 0.8);
  }
  cx.closePath(); cx.fill(); cx.stroke(); cx.restore();
}
export function pad(x, y, s = 1, g = 0, sucio = 0, t = 0) {
  en(x, y, s, g, () => {
    forma(cx, () => cx.roundRect(-190, -120, 380, 240, 34), '#26282f', 10);
    forma(cx, () => cx.roundRect(-160, -95, 320, 190, 24), '#34373f', 6);
    forma(cx, () => cx.arc(0, 0, 58, 0, 7), '#1b1c22', 6);
    cx.strokeStyle = '#5a5f6e'; cx.lineWidth = 5; cx.beginPath(); cx.arc(0, 0, 36, 0, 7); cx.stroke();
    if (sucio > 0) {
      mancha(-30, 8, 95 * sucio, '#4a2a10', t);
      mancha(70, -20, 45 * sucio, '#5b3416', t + 1);
      cx.fillStyle = '#d6b779';
      for (let i = 0; i < 9 * sucio; i++) { cx.beginPath(); cx.arc(-120 + ((i * 53) % 240), -70 + ((i * 37) % 150), 6 + (i % 3) * 2, 0, 7); cx.fill(); }
    }
  });
}
export function cubierta(x, y, s = 1, g = 0) {
  en(x, y, s, g, () => {
    forma(cx, () => cx.roundRect(-195, -125, 390, 250, 36), '#3fb6d9', 10);
    forma(cx, () => cx.roundRect(-170, -102, 340, 204, 26), '#5fd0ee', 5);
    cx.strokeStyle = '#2b8aa8'; cx.lineWidth = 5;
    for (let i = -140; i < 160; i += 30) { cx.beginPath(); cx.moveTo(i, -95); cx.lineTo(i + 30, 95); cx.stroke(); }
    cx.fillStyle = '#e8fbff'; cx.beginPath(); cx.ellipse(-110, -70, 40, 14, -0.4, 0, 7); cx.fill();
  });
}
export function movil(x, y, s = 1, g = 0, carga = 0, t = 0) {
  en(x, y, s, g, () => {
    forma(cx, () => cx.roundRect(-75, -140, 150, 280, 24), '#15161b', 9);
    forma(cx, () => cx.roundRect(-62, -122, 124, 244, 14), '#3d6fe0', 4);
    if (carga) { texto('⚡', 0, 0 + 6 * Math.sin(t * 8), 96, '#ffe14d', 1); }
  });
}
export function brillos(t, x, y, r, n = 6) {
  cx.save(); cx.fillStyle = '#fffbe0'; cx.strokeStyle = '#0b0b10'; cx.lineWidth = 4;
  for (let i = 0; i < n; i++) {
    const a = i * 2.39, d = r * (0.4 + 0.6 * ((i * 0.37) % 1)), s = 26 * Math.max(0, Math.sin(t * 5 + i * 1.3));
    if (s < 3) continue;
    const px = x + Math.cos(a) * d, py = y + Math.sin(a) * d * 0.6;
    cx.beginPath();
    for (let j = 0; j < 8; j++) { const b = (j / 8) * Math.PI * 2, rr = j % 2 ? s * 0.28 : s; cx[j ? 'lineTo' : 'moveTo'](px + Math.cos(b) * rr, py + Math.sin(b) * rr); }
    cx.closePath(); cx.fill(); cx.stroke();
  }
  cx.restore();
}
export function sudor(t, x, y, s) {
  for (const [a, b, f] of [[-0.75, -2.2, 0], [0.8, -2.35, 0.5]]) {
    const v = (t * 1.4 + f) % 1;
    forma(cx, () => { const px = x + a * s, py = y + b * s + v * s * 0.4; cx.moveTo(px, py - 30); cx.quadraticCurveTo(px + 18, py, px, py + 12); cx.quadraticCurveTo(px - 18, py, px, py - 30); }, '#7fd3ff', 5);
  }
}
export const interrog = (t, x, y, s = 1) => texto('?', x, y + 10 * Math.sin(t * 8), 190 * s, '#ffe14d', 1);
export function moneda(x, y, s = 1, g = 0) {
  en(x, y, s, g, () => { forma(cx, () => cx.arc(0, 0, 46, 0, 7), '#f0b429', 8); cx.strokeStyle = '#a97a10'; cx.lineWidth = 6; cx.beginPath(); cx.arc(0, 0, 28, 0, 7); cx.stroke(); texto('€', 0, 4, 44, '#a97a10', 1, 40); });
}
export function llave(x, y, s = 1, g = 0) {
  en(x, y, s, g, () => {
    forma(cx, () => cx.arc(-70, 0, 46, 0, 7), '#c9cdd6', 8);
    forma(cx, () => cx.arc(-70, 0, 16, 0, 7), '#3d414d', 5);
    forma(cx, () => cx.roundRect(-30, -14, 150, 28, 6), '#c9cdd6', 8);
    forma(cx, () => cx.roundRect(70, 10, 20, 34, 4), '#c9cdd6', 6); forma(cx, () => cx.roundRect(100, 10, 20, 24, 4), '#c9cdd6', 6);
  });
}
export function boli(x, y, s = 1, g = 0, color = '#2f62c9') {
  en(x, y, s, g, () => {
    forma(cx, () => cx.roundRect(-130, -16, 230, 32, 14), color, 8);
    forma(cx, () => { cx.moveTo(100, -16); cx.lineTo(150, 0); cx.lineTo(100, 16); cx.closePath(); }, '#f1d8b0', 6);
    cx.fillStyle = '#fff'; cx.fillRect(-120, -6, 60, 8);
  });
}
export function cable(x, y, s = 1, g = 0, t = 0, enredo = 0) {
  en(x, y, s, g, () => {
    cx.save(); cx.lineCap = 'round'; cx.lineJoin = 'round';
    for (const [w, c] of [[30, '#0b0b10'], [18, '#e9ecf2']]) {
      cx.lineWidth = w; cx.strokeStyle = c; cx.beginPath(); cx.moveTo(-200, 0);
      for (let i = 1; i <= 24; i++) { const u = i / 24; cx.lineTo(-200 + u * 400, Math.sin(u * 9 + t * 2) * 50 * (0.3 + enredo) + Math.cos(u * 17) * 30 * enredo); }
      cx.stroke();
    }
    forma(cx, () => cx.roundRect(190, -22, 50, 44, 8), '#2b2d36', 7);
    cx.restore();
  });
}
export function trapo(x, y, s = 1, g = 0) {
  en(x, y, s, g, () => {
    forma(cx, () => { cx.moveTo(-170, -90); cx.quadraticCurveTo(0, -130, 170, -90); cx.lineTo(190, 60); cx.quadraticCurveTo(0, 110, -190, 60); cx.closePath(); }, '#c4452e', 9);
    cx.strokeStyle = '#8f2d1d'; cx.lineWidth = 6;
    for (let i = -120; i < 140; i += 60) { cx.beginPath(); cx.moveTo(i, -90); cx.lineTo(i, 80); cx.stroke(); }
    for (let i = -50; i < 70; i += 50) { cx.beginPath(); cx.moveTo(-180, i); cx.lineTo(180, i); cx.stroke(); }
  });
}
export function bandeja(x, y, s = 1, g = 0, llena = 0) {
  en(x, y, s, g, () => {
    forma(cx, () => cx.roundRect(-210, -150, 420, 300, 40), '#2b2d36', 10);
    forma(cx, () => cx.roundRect(-186, -126, 372, 252, 28), '#3fb6d9', 6);
    forma(cx, () => cx.roundRect(-170, -110, 150, 110, 14), '#2b8aa8', 5);
    forma(cx, () => cx.roundRect(-10, -110, 170, 110, 14), '#2b8aa8', 5);
    forma(cx, () => cx.roundRect(-170, 20, 330, 90, 14), '#2b8aa8', 5);
    forma(cx, () => cx.arc(-190, 10, 18, 0, 7), '#15161b', 5);
    forma(cx, () => cx.arc(190, 10, 18, 0, 7), '#15161b', 5);
    if (llena) { moneda(-95, -55, 0.55); llave(70, -50, 0.45, 0.2); boli(0, 65, 0.7, 0); }
  });
}
export function gotas(t, x, y, n = 8, r = 90) {
  cx.save(); cx.fillStyle = 'rgba(127,211,255,.85)'; cx.strokeStyle = '#0b0b10'; cx.lineWidth = 4;
  for (let i = 0; i < n; i++) {
    const f = (t * 0.9 + i * 0.131) % 1, px = x + Math.sin(i * 4.3) * r, py = y + f * 260 - 80;
    cx.beginPath(); cx.moveTo(px, py - 26); cx.quadraticCurveTo(px + 16, py + 2, px, py + 14); cx.quadraticCurveTo(px - 16, py + 2, px, py - 26); cx.fill(); cx.stroke();
  }
  cx.restore();
}

// ---------------------------------------------------------------- atrezo nuevo (ep24-25)
export function maleta(x, y, s = 1, g = 0) {
  en(x, y, s, g, () => {
    forma(cx, () => cx.roundRect(-30, -230, 60, 40, 10), '#2b2d36', 8); // asa
    forma(cx, () => cx.roundRect(-130, -190, 260, 330, 34), '#d6303f', 10);
    for (const dx of [-70, 0, 70]) { cx.strokeStyle = '#8f1d28'; cx.lineWidth = 8; cx.beginPath(); cx.moveTo(dx, -170); cx.lineTo(dx, 120); cx.stroke(); }
    forma(cx, () => cx.arc(-70, 175, 22, 0, 7), '#15161b', 7); forma(cx, () => cx.arc(70, 175, 22, 0, 7), '#15161b', 7);
  });
}
export function umbral(x, y, s = 1, g = 0, tira = 1) {
  en(x, y, s, g, () => {
    forma(cx, () => cx.roundRect(-300, -46, 600, 92, 24), '#2b2d36', 10);
    forma(cx, () => cx.roundRect(-282, -30, 564, 60, 16), '#3fb6d9', 6);
    cx.strokeStyle = '#2b8aa8'; cx.lineWidth = 6;
    for (let i = -240; i <= 240; i += 60) { cx.beginPath(); cx.moveTo(i, -26); cx.lineTo(i + 24, 26); cx.stroke(); }
    if (tira) { forma(cx, () => cx.roundRect(-270, 34, 90, 26, 6), '#c9cdd6', 6); forma(cx, () => cx.roundRect(180, 34, 90, 26, 6), '#c9cdd6', 6); }
  });
}
export function raya(x, y, largo, color = '#e9ecf2') {
  cx.save(); cx.lineCap = 'round'; cx.strokeStyle = TINTA_; cx.lineWidth = 20; cx.beginPath(); cx.moveTo(x, y); cx.lineTo(x + largo, y - largo * 0.18); cx.stroke();
  cx.strokeStyle = color; cx.lineWidth = 9; cx.stroke(); cx.restore();
}
const TINTA_ = '#0b0b10';
export function alfombrilla(x, y, s = 1, g = 0, sucia = 0) {
  en(x, y, s, g, () => {
    forma(cx, () => { cx.moveTo(-250, -170); cx.lineTo(250, -170); cx.lineTo(290, 170); cx.lineTo(-290, 170); cx.closePath(); }, '#2b2d36', 10);
    forma(cx, () => { cx.moveTo(-222, -144); cx.lineTo(222, -144); cx.lineTo(258, 144); cx.lineTo(-258, 144); cx.closePath(); }, '#3a3d4e', 6);
    cx.strokeStyle = '#22242e'; cx.lineWidth = 6;
    for (let i = -190; i <= 190; i += 38) { cx.beginPath(); cx.moveTo(i * 0.85, -130); cx.lineTo(i, 130); cx.stroke(); }
    forma(cx, () => cx.roundRect(-100, -20, 200, 50, 10), '#15161b', 6);
    if (sucia) {
      for (const [dx, dy, r] of [[-120, -60, 46], [90, 40, 58], [-30, 90, 40]]) { cx.beginPath(); cx.ellipse(dx, dy, r * 1.2 * sucia, r * 0.8 * sucia, 0.3, 0, 7); cx.fillStyle = '#5b3416'; cx.fill(); }
    }
  });
}
export function periodico(x, y, s = 1, g = 0, mojado = 0) {
  en(x, y, s, g, () => {
    forma(cx, () => cx.roundRect(-150, -110, 300, 220, 8), mojado ? '#a9a48c' : '#f4f1e6', 9);
    cx.fillStyle = mojado ? '#6f6b58' : '#8a8670';
    for (let i = 0; i < 6; i++) cx.fillRect(-120, -80 + i * 28, 240 - (i % 3) * 40, 10);
    if (mojado) { cx.beginPath(); cx.ellipse(40, 20, 90 * mojado, 60 * mojado, 0, 0, 7); cx.fillStyle = 'rgba(90,70,40,.55)'; cx.fill(); }
  });
}
export function agujas(t, x, y, n = 14, r = 260) {
  cx.save(); cx.strokeStyle = '#2f7d44'; cx.lineWidth = 8; cx.lineCap = 'round';
  for (let i = 0; i < n; i++) {
    const f = (t * 0.7 + i * 0.173) % 1, px = x + Math.sin(i * 5.1) * r, py = y + f * 340, a = i * 1.7 + t * 2;
    cx.beginPath(); cx.moveTo(px - Math.cos(a) * 22, py - Math.sin(a) * 22); cx.lineTo(px + Math.cos(a) * 22, py + Math.sin(a) * 22); cx.stroke();
  }
  cx.restore();
}
export { abeto } from './objetos2d.js';

// --- ep26: foto REAL del producto + flechas dibujadas, y la paloma ---
const FOTO = await new Promise((r) => { const i = new Image(); i.onload = () => r(i); i.onerror = () => r(null); i.src = '/fondos/producto.jpg'; });
export function fotoProd(x, y, w = 760, g = 0, pop = 1) {
  if (!FOTO || pop <= 0) return;
  en(x, y, pop, g, () => {
    cx.save(); cx.shadowColor = 'rgba(0,0,0,.45)'; cx.shadowBlur = 40; cx.shadowOffsetY = 18;
    forma(cx, () => cx.roundRect(-w / 2 - 22, -w / 2 - 22, w + 44, w + 44, 46), '#ffffff', 12);
    cx.restore();
    cx.save(); cx.beginPath(); cx.roundRect(-w / 2, -w / 2, w, w, 30); cx.clip();
    cx.drawImage(FOTO, -w / 2, -w / 2, w, w); cx.restore();
  });
}
export function flecha(x1, y1, x2, y2, color = '#ffe14d', t = 0) {
  const a = Math.atan2(y2 - y1, x2 - x1), p = 1 + 0.06 * Math.sin(t * 9);
  cx.save(); cx.lineCap = 'round'; cx.lineJoin = 'round';
  for (const [c, w] of [['#0b0b10', 26], [color, 14]]) {
    cx.strokeStyle = c; cx.fillStyle = c; cx.lineWidth = w;
    cx.beginPath(); cx.moveTo(x1, y1); cx.lineTo(x2, y2); cx.stroke();
    cx.beginPath(); cx.moveTo(x2, y2);
    cx.lineTo(x2 - Math.cos(a - 0.5) * 62 * p, y2 - Math.sin(a - 0.5) * 62 * p);
    cx.moveTo(x2, y2); cx.lineTo(x2 - Math.cos(a + 0.5) * 62 * p, y2 - Math.sin(a + 0.5) * 62 * p); cx.stroke();
  }
  cx.restore();
}
export function paloma(x, y, s = 1, g = 0, t = 0, caca = 0) {
  en(x, y, s, g, () => {
    forma(cx, () => cx.ellipse(0, 0, 130, 90, 0, 0, 7), '#b9bfcc', 9);
    forma(cx, () => cx.arc(105, -70, 52, 0, 7), '#aab1c1', 9);
    forma(cx, () => { cx.moveTo(150, -72); cx.lineTo(205, -58); cx.lineTo(150, -46); cx.closePath(); }, '#f2a83a', 7);
    forma(cx, () => cx.arc(120, -82, 11, 0, 7), '#0b0b10', 3);
    forma(cx, () => { cx.moveTo(-120, 10); cx.lineTo(-215, 55 + 8 * Math.sin(t * 6)); cx.lineTo(-110, 60); cx.closePath(); }, '#9aa1b3', 8);
    forma(cx, () => cx.ellipse(-10, -5, 80, 44, -0.3 + 0.25 * Math.sin(t * 8), 0, 7), '#8f97aa', 8);
    if (caca > 0) { forma(cx, () => cx.ellipse(-80, 110 + 90 * caca, 14, 22, 0, 0, 7), '#ffffff', 5); }
  });
}
