// Motor «Ricks Clips 3» (episodios 22-23): igual que motor_rc.js pero SIN three.js. Los fondos son imágenes nítidas
// (Nano Banana, AI Studio) de <build>/fondos/<nombre>.jpg 1404x2496; Paco y Ramón siguen siendo 2D encima.
// Misma API que motor_rc.js: fondo(nombre,k,{z,x,y,pan}), pj, texto, cartel, rayas, foco, tinte, palabra, arranca…
import { dibuja2d } from './personaje2d.js';
import { marca } from './marca.js';
export const W = 1080, H = 1920;
export const datos = await (await fetch('timeline.json')).json();
export const L = Object.fromEntries(datos.lineas.map((l) => [l.id, l]));

export const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
export const ease = (v) => { v = clamp(v); return v * v * (3 - 2 * v); };
export const salta = (v) => { v = clamp(v); const c = 1.9; return v <= 0 ? 0 : 1 + (c + 1) * (v - 1) ** 3 + c * (v - 1) ** 2; };
export const mix = (a, b, k) => a + (b - a) * k;
const limpia = (w) => w.toLowerCase().replace(/[¿?¡!.,:;…]/g, '');
export const palabra = (id, trozo, n = 0) => {
  const c = L[id].palabras.filter((p) => limpia(p.w) === trozo);
  return (c[n] || c[0] || L[id].palabras[0]).t;
};

// ---------------------------------------------------------------- 2D
export const salida = document.getElementById('salida');
export const cx = salida.getContext('2d');

// ---------------------------------------------------------------- fondos de imagen
const NOMBRES = ['calle', 'interior', 'consola', 'garaje', 'cafe'];
const imgs = {};
await Promise.all(NOMBRES.map((n) => new Promise((ok, ko) => { const i = new Image(); i.onload = () => { imgs[n] = i; ok(); }; i.onerror = () => ko(new Error('falta fondo ' + n)); i.src = '/fondos/' + n + '.jpg'; })));
const IW = 1404, IH = 2496, UT = 0.925; // zona útil: sin la estrella de la esquina inferior derecha
export function fondo(nombre, k = 0, o = {}) {
  const img = imgs[nombre];
  const uw = IW * UT, uh = IH * UT, z = o.z ?? 1;
  const sw = uw / z, sh = uh / z, p = o.pan || [0, 0];
  const cxr = clamp(((o.x ?? 0.5) + p[0] * ease(k)) * uw, sw / 2, uw - sw / 2);
  const cyr = clamp(((o.y ?? 0.5) + p[1] * ease(k)) * uh, sh / 2, uh - sh / 2);
  cx.save();
  cx.filter = `blur(${o.desenfoque ?? 0}px) saturate(1.12) contrast(1.04)`;
  cx.drawImage(img, cxr - sw / 2, cyr - sh / 2, sw, sh, -10, -10, W + 20, H + 20);
  cx.restore();
}

export function tinte(color, a) { if (a > 0) { cx.save(); cx.globalAlpha = a; cx.fillStyle = color; cx.fillRect(-80, -80, W + 160, H + 160); cx.restore(); } }

function habla(quien, t) {
  const p = datos.lineas.filter((l) => l.voz === quien).flatMap((l) => l.palabras).find((x) => t >= x.t && t <= x.t + x.d);
  return p ? 0.35 + 0.65 * Math.abs(Math.sin((t - p.t) * 19)) : 0;
}
// Paco de la serie desde el ep10: camiseta ROJA con el símbolo de Tesla en NEGRO
const ROPA = { paco: { cuerpo: '#d3222c', sombra: '#a3141c', logoColor: '#0d0d10' } };
// muñeco: pies en (x, y), s píxeles por unidad (mide ~3 unidades). bote: saltito suave en unidades.
export function pj(quien, t, x, y, s, o = {}) {
  const h = habla(quien, t);
  const bote = (o.bote ?? 0.04) * Math.abs(Math.sin(t * 4.2 + (quien === 'ramon' ? 1 : 0)));
  dibuja2d(cx, quien, { x, y: y - ((o.salto || 0) + (h ? bote : 0)) * s, s, t, habla: h, estira: 1 + h * 0.03, ropa: ROPA[quien], ...o });
}

export const FUENTE = '"Arial Black", "Segoe UI Black", Arial';
export function texto(txt, x, y, tam, color = '#fff', escala = 1, ancho = 960) {
  if (escala <= 0) return;
  cx.save();
  cx.translate(x, y);
  cx.scale(escala, escala);
  cx.font = `900 ${tam}px ${FUENTE}`;
  cx.textAlign = 'center';
  cx.textBaseline = 'middle';
  cx.lineJoin = 'round';
  cx.lineWidth = tam * 0.26;
  cx.strokeStyle = '#08080c';
  cx.strokeText(txt, 0, 0, ancho);
  cx.fillStyle = color;
  cx.fillText(txt, 0, 0, ancho);
  cx.restore();
}
// cartel de atrezo (rótulo con fondo, legible): aparece con rebote desde «desde»
export function cartel(t, desde, txt, x, y, tam = 64, fondoColor = '#fff7d6', color = '#14141a', giro = 0) {
  const e = salta((t - desde) / 0.3);
  if (e <= 0) return;
  cx.save();
  cx.translate(x, y);
  cx.rotate(giro);
  cx.scale(e, e);
  cx.font = `900 ${tam}px ${FUENTE}`;
  const w = cx.measureText(txt).width + tam * 0.9, h = tam * 1.5;
  cx.fillStyle = fondoColor;
  cx.strokeStyle = '#0b0b10';
  cx.lineWidth = 10;
  cx.beginPath(); cx.roundRect(-w / 2, -h / 2, w, h, tam * 0.3); cx.fill(); cx.stroke();
  cx.fillStyle = color;
  cx.textAlign = 'center';
  cx.textBaseline = 'middle';
  cx.fillText(txt, 0, 4);
  cx.restore();
}
export function rayas(t, x, y, fuerza = 1) {
  cx.save();
  cx.translate(x, y);
  cx.fillStyle = `rgba(255,255,255,${0.65 * fuerza})`;
  for (let i = 0; i < 38; i++) {
    const a = (i / 38) * Math.PI * 2 + Math.sin(i * 12.9) * 0.07;
    const r = 640 + ((i * 137 + Math.floor(t * 12) * 53) % 260);
    cx.beginPath();
    cx.moveTo(Math.cos(a) * r, Math.sin(a) * r);
    cx.lineTo(Math.cos(a - 0.022) * 1900, Math.sin(a - 0.022) * 1900);
    cx.lineTo(Math.cos(a + 0.022) * 1900, Math.sin(a + 0.022) * 1900);
    cx.fill();
  }
  cx.restore();
}
export function foco(x, y, r) {
  cx.save();
  cx.beginPath(); cx.arc(x, y, r, 0, Math.PI * 2);
  const g = cx.createRadialGradient(x, y, r * 0.2, x, y, r);
  g.addColorStop(0, '#ffffff'); g.addColorStop(1, '#ffe2b8');
  cx.fillStyle = g; cx.fill();
  cx.lineWidth = 16; cx.strokeStyle = '#08080c'; cx.stroke();
  cx.restore();
}
// nube de mal olor (verde) o de vapor: (x, y) centro, r radio
export function nube(t, x, y, r, color = 'rgba(132,170,60,.78)', lineas = true) {
  cx.save();
  cx.fillStyle = color;
  cx.strokeStyle = 'rgba(40,60,20,.9)';
  cx.lineWidth = 7;
  cx.beginPath();
  for (let i = 0; i < 7; i++) {
    const a = (i / 7) * Math.PI * 2 + t * 0.4;
    const rr = r * (0.5 + 0.12 * Math.sin(t * 2.3 + i * 1.7));
    cx.moveTo(x + Math.cos(a) * r * 0.55 + rr, y + Math.sin(a) * r * 0.4);
    cx.arc(x + Math.cos(a) * r * 0.55, y + Math.sin(a) * r * 0.4, rr, 0, Math.PI * 2);
  }
  cx.fill();
  if (lineas) for (let i = -1; i <= 1; i++) {
    const bx = x + i * r * 0.45;
    cx.beginPath();
    for (let j = 0; j <= 12; j++) {
      const yy = y - r * 0.9 - j * r * 0.06 - ((t * 60) % 30);
      const xx = bx + Math.sin(j * 0.9 + t * 5 + i) * r * 0.08;
      j ? cx.lineTo(xx, yy) : cx.moveTo(xx, yy);
    }
    cx.stroke();
  }
  cx.restore();
}
// gotas que salen disparadas desde (x, y) en abanico hacia «ang» (radianes), color barro
export function salpica(t, x, y, ang, fuerza = 1, color = '#6b4423', n = 26, semilla = 1) {
  cx.save();
  cx.fillStyle = color;
  cx.strokeStyle = '#0b0b10';
  cx.lineWidth = 4;
  for (let i = 0; i < n; i++) {
    const f = ((t * 1.6 + i * 0.137 * semilla) % 1);
    const a = ang + (Math.sin(i * 7.3 * semilla) * 0.5);
    const d = f * 520 * fuerza;
    const r = (10 + (i % 5) * 5) * (1 - f * 0.5);
    const px = x + Math.cos(a) * d, py = y + Math.sin(a) * d + f * f * 260;
    cx.beginPath(); cx.ellipse(px, py, r * 1.3, r, a, 0, Math.PI * 2); cx.fill(); cx.stroke();
  }
  cx.restore();
}

// ---------------------------------------------------------------- subtítulos de 1-2 palabras
const trozos = [];
for (const l of datos.lineas) {
  let g = [];
  l.palabras.forEach((p, i) => {
    g.push(p);
    const sig = l.palabras[i + 1];
    const largo = g.map((x) => x.w).join(' ').length;
    if (!sig || /[.,:;?!…]$/.test(p.w) || g.length === 2 || largo + sig.w.length + 1 > 13 || p.w.length > 7) {
      trozos.push({ t: g[0].t, fin: l.t1 + 0.12, voz: l.voz, txt: g.map((x) => x.w).join(' ').replace(/(?<![.])[.,:;]$/, '').toUpperCase() });
      g = [];
    }
  });
}
trozos.forEach((c, i) => { if (trozos[i + 1]) c.fin = Math.min(c.fin, trozos[i + 1].t); });
export const SUB_Y = 1440;
function subtitulo(t) {
  const c = trozos.find((x) => t >= x.t - 0.03 && t < x.fin);
  if (c) texto(c.txt, W / 2, SUB_Y, 112, '#fff', 0.8 + 0.2 * salta((t - c.t + 0.03) / 0.12), 980);
}

// ---------------------------------------------------------------- tarjeta final
function tarjeta(t, f) {
  const s = (d) => salta((t - datos.final - d) / 0.32);
  cx.fillStyle = `rgba(16,10,6,${0.86 * clamp((t - datos.final) / 0.4)})`;
  cx.fillRect(0, 262, W, H - 262);
  f.nombre.forEach((n, i) => texto(n, W / 2, 330 + i * 78, 62, '#ffe14d', s(i * 0.05)));
  const e = s(0.1);
  if (e > 0) { cx.save(); cx.translate(W / 2, 680); cx.scale(e, e); cx.translate(-W / 2, -680); foco(W / 2, 680, 225); f.dibujo(); cx.restore(); }
  texto(f.precio, W / 2, 1000, 150, '#7dff9b', s(0.18) * (1 + 0.025 * Math.sin((t - datos.final) * 6)));
  texto('en Amazon · precio del ' + f.fecha, W / 2, 1105, 44, '#cfe0ff', s(0.22));
  f.modelos.forEach((m, i) => texto(m, W / 2, 1190 + i * 58, 42, '#fff', s(0.26)));
  texto('Enlace en la descripción', W / 2, 1345, 54, '#9ff3ff', s(0.32));
  texto('chollesla.es', W / 2, 1450, 108, '#ff5a5f', s(0.38) * (1 + 0.03 * Math.sin((t - datos.final) * 5)));
  texto('En calidad de Afiliado de Amazon, obtengo ingresos', W / 2, 1565, 30, '#e3e8f5', 1);
  texto('por las compras adscritas que cumplen los requisitos.', W / 2, 1608, 30, '#e3e8f5', 1);
}

/**
 * planos: [[idDeLinea | segundos, (t, k, u) => void]] (la cámara empuja lento dentro de cada plano y da un
 * pequeño golpe de zoom en cada corte). golpes: [[segundo, px]] sacuden la imagen.
 * ficha: { nombre:[..], precio, fecha, modelos:[..], dibujo() } para la tarjeta final.
 */
export function arranca({ planos, golpes = [], ficha }) {
  const lista = planos.map(([a, fn]) => ({ a: typeof a === 'string' ? Math.max(0, L[a].t0 - 0.08) : a, fn })).sort((x, y) => x.a - y.a);
  window.PLANOS = lista.map((p) => p.a);
  window.DURACION = datos.dur;
  window.FPS = datos.fps;
  window.fotograma = (n) => {
    const t = n / datos.fps;
    let i = lista.length - 1;
    while (i > 0 && Math.min(t, datos.final - 0.01) < lista[i].a) i--;
    const p = lista[i], fin = lista[i + 1] ? lista[i + 1].a : datos.final;
    const k = clamp((t - p.a) / (fin - p.a)), u = t - p.a;
    cx.save();
    let dx = 0, dy = 0;
    for (const [cuando, fuerza] of golpes) {
      const d = t - cuando;
      if (d > 0 && d < 0.4) { dx += Math.sin(t * 97) * fuerza * (1 - d / 0.4); dy += Math.cos(t * 83) * fuerza * (1 - d / 0.4); }
    }
    const z = 1.0 + 0.06 * k + (i > 0 ? 0.05 * (1 - ease(u / 0.2)) : 0);
    cx.translate(W / 2 + dx, H / 2 + dy); cx.scale(z, z); cx.translate(-W / 2, -H / 2);
    p.fn(t, k, u);
    cx.restore();
    if (t >= datos.final) tarjeta(t, ficha); else subtitulo(t);
    marca(cx, FUENTE);
  };
  window.foto = (n, calidad = 0.93) => {
    window.fotograma(n);
    return salida.toDataURL('image/jpeg', calidad).slice(23);
  };
  window.LISTO = true;
}
