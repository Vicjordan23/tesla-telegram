// Fondos DIBUJADOS en código (sin imágenes), mismo estilo que los muñecos: colores planos y contorno grueso negro.
// Cada escena se pinta una vez en un lienzo 1404x2496 (9:16); motor_dib.js recorta y hace zoom como con una imagen.
export const IW = 1404, IH = 2496;
const TINTA = '#0b0b10';
const mk = () => { const c = document.createElement('canvas'); c.width = IW; c.height = IH; return c; };
const rnd = (s) => () => { s = (s * 16807) % 2147483647; return s / 2147483647; };

function F(c, trazo, color, b = 10) {
  c.beginPath(); trazo(); c.fillStyle = color; c.fill();
  if (b) { c.lineWidth = b; c.strokeStyle = TINTA; c.lineJoin = 'round'; c.stroke(); }
}
const R = (c, x, y, w, h, color, b = 10, r = 0) => F(c, () => c.roundRect(x, y, w, h, r), color, b);
const O = (c, x, y, rx, ry, color, b = 10) => F(c, () => c.ellipse(x, y, rx, ry, 0, 0, 7), color, b);
const P = (c, pts, color, b = 10) => F(c, () => { pts.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y))); c.closePath(); }, color, b);
const linea = (c, pts, w = 8, color = TINTA) => { c.save(); c.lineCap = 'round'; c.lineJoin = 'round'; c.strokeStyle = color; c.lineWidth = w; c.beginPath(); pts.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y))); c.stroke(); c.restore(); };
const grad = (c, y0, y1, a, b) => { const g = c.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, a); g.addColorStop(1, b); return g; };

function nube(c, x, y, s) {
  const bolas = [[0, 0, 70], [90, 14, 58], [-90, 20, 52], [0, 40, 62]];
  for (const pass of [0, 1]) for (const [dx, dy, rr] of bolas) {
    c.beginPath(); c.arc(x + dx * s, y + dy * s, rr * s + (pass ? 0 : 5), 0, 7); c.fillStyle = pass ? '#fff' : TINTA; c.fill();
  }
}
function ventanas(c, x, y, w, h, filas, cols, luz) {
  const gw = w / cols, gh = h / filas;
  for (let i = 0; i < cols; i++) for (let j = 0; j < filas; j++) R(c, x + i * gw + gw * 0.2, y + j * gh + gh * 0.18, gw * 0.6, gh * 0.58, luz((i * 7 + j * 3) % 5 === 0), 6, 6);
}
function edificio(c, x, y, w, h, color, filas, cols, techo) {
  R(c, x, y, w, h, color, 10);
  if (techo) R(c, x - 14, y - 26, w + 28, 36, techo, 9, 6);
  ventanas(c, x + 20, y + 40, w - 40, h - 130, filas, cols, (on) => (on ? '#ffe9a6' : '#9fd8f0'));
  R(c, x + w / 2 - 36, y + h - 90, 72, 90, '#7a4f2a', 8, 6);
}
function arbol(c, x, y, s) {
  R(c, x - 16 * s, y - 130 * s, 32 * s, 130 * s, '#8a5a2b', 9);
  F(c, () => { c.arc(x, y - 200 * s, 100 * s, 0, 7); c.moveTo(x + 120 * s, y - 160 * s); c.arc(x + 70 * s, y - 160 * s, 70 * s, 0, 7); c.moveTo(x - 20 * s, y - 160 * s); c.arc(x - 70 * s, y - 160 * s, 70 * s, 0, 7); }, '#3fa357', 9);
}
function coche(c, x, y, s, color) {
  c.save(); c.translate(x, y); c.scale(s, s);
  P(c, [[-230, -10], [-215, -120], [-120, -135], [-60, -215], [90, -215], [175, -135], [235, -110], [245, -10]], color, 11);
  P(c, [[-70, -140], [-30, -195], [80, -195], [140, -140]], '#bfe6f5', 8);
  linea(c, [[40, -195], [40, -140]], 8);
  O(c, -140, 0, 55, 55, '#222', 10); O(c, -140, 0, 22, 22, '#aab', 6);
  O(c, 150, 0, 55, 55, '#222', 10); O(c, 150, 0, 22, 22, '#aab', 6);
  c.restore();
}

// ---------------------------------------------------------------- escenas
function calle() {
  const k = mk(), c = k.getContext('2d'), r = rnd(11);
  c.fillStyle = grad(c, 0, 1100, '#6ec6f2', '#d8f1fb'); c.fillRect(0, 0, IW, IH);
  c.beginPath(); c.arc(1130, 330, 120, 0, 7); c.fillStyle = '#ffe17a'; c.fill(); c.lineWidth = 9; c.strokeStyle = TINTA; c.stroke();
  nube(c, 250, 280, 1.2); nube(c, 760, 480, 1); nube(c, 1180, 700, 0.9);
  // casas del fondo
  const cols = ['#f2b266', '#e6788c', '#7db5e8', '#f4e08a', '#9bd18b'];
  for (let i = 0; i < 6; i++) edificio(c, -30 + i * 250, 900 + (i % 2) * 90 - (i % 3) * 40, 240, 700 - (i % 2) * 90 + (i % 3) * 40, cols[i % 5], 5, 3, i % 2 ? '#b8464a' : '#4f5a7a');
  // acera, calzada, bordillo
  R(c, -20, 1620, IW + 40, 240, '#c9ccd6', 10);
  for (let x = 0; x < IW; x += 160) linea(c, [[x, 1620], [x - 40, 1860]], 6, '#9fa3b2');
  R(c, -20, 1850, IW + 40, 70, '#9a9eae', 10);
  c.fillStyle = '#4d5062'; c.fillRect(-20, 1920, IW + 40, IH - 1920);
  linea(c, [[-20, 1920], [IW + 20, 1920]], 10);
  for (let x = 40; x < IW; x += 300) R(c, x, 2230, 190, 34, '#f4f4f4', 6, 6);
  linea(c, [[-20, 2490], [IW + 20, 2490]], 8);
  arbol(c, 150, 1650, 1.15); arbol(c, 1260, 1650, 1);
  R(c, 640, 1380, 22, 250, '#4d5062', 8); R(c, 590, 1350, 120, 56, '#ffd84a', 8, 8);
  coche(c, 900, 2060, 1.3, '#d6303f');
  return k;
}

function interior() {
  const k = mk(), c = k.getContext('2d');
  // parabrisas con calle
  c.fillStyle = grad(c, 0, 1100, '#78c8f2', '#dff3fb'); c.fillRect(0, 0, IW, IH);
  nube(c, 300, 260, 1.1); nube(c, 1000, 400, 0.9);
  const cols = ['#f2b266', '#e6788c', '#7db5e8', '#f4e08a'];
  for (let i = 0; i < 5; i++) edificio(c, -20 + i * 300, 640 + (i % 2) * 70, 280, 600, cols[i % 4], 4, 3, '#4f5a7a');
  c.fillStyle = '#4d5062'; c.fillRect(0, 1180, IW, 220);
  for (let x = 60; x < IW; x += 260) R(c, x, 1280, 150, 26, '#f4f4f4', 5, 5);
  // montantes y techo
  P(c, [[0, 0], [IW, 0], [IW, 150], [0, 150]], '#1b1d27', 10);
  P(c, [[0, 0], [150, 0], [60, 1300], [0, 1300]], '#23252f', 10);
  P(c, [[IW, 0], [IW - 150, 0], [IW - 60, 1300], [IW, 1300]], '#23252f', 10);
  R(c, IW / 2 - 130, 150, 260, 90, '#333646', 9, 20); // espejo
  // salpicadero
  P(c, [[-20, 1300], [IW + 20, 1300], [IW + 20, 1760], [-20, 1760]], '#2a2c38', 11);
  R(c, 120, 1330, 1164, 70, '#3a3d4e', 8, 30);
  // pantalla central
  R(c, 430, 1420, 560, 360, '#10121a', 12, 26);
  R(c, 450, 1440, 520, 320, '#1f5f9e', 6, 14);
  c.fillStyle = '#ffffff'; c.fillRect(480, 1480, 190, 22);
  c.fillStyle = '#9fe0ff'; c.fillRect(480, 1530, 420, 18); c.fillRect(480, 1570, 360, 18);
  O(c, 760, 1670, 70, 28, '#e8f4ff', 5);
  // volante
  O(c, 330, 1880, 270, 240, '#15161d', 14); O(c, 330, 1880, 170, 150, '#2a2c38', 10);
  R(c, 270, 1850, 120, 60, '#444858', 7, 14);
  // suelo/consola
  P(c, [[-20, 2100], [IW + 20, 2100], [IW + 20, IH + 20], [-20, IH + 20]], '#3a3d4e', 11);
  R(c, 860, 2000, 420, 220, '#1b1d27', 11, 40);
  return k;
}

function consola() {
  const k = mk(), c = k.getContext('2d');
  c.fillStyle = '#2b2d39'; c.fillRect(0, 0, IW, IH);
  // paneles laterales / asientos
  P(c, [[0, 0], [300, 0], [220, IH], [0, IH]], '#3f4256', 11);
  P(c, [[IW, 0], [IW - 300, 0], [IW - 220, IH], [IW, IH]], '#3f4256', 11);
  for (let i = 0; i < 6; i++) { linea(c, [[40, 220 + i * 380], [260, 220 + i * 380]], 6, '#2b2d39'); linea(c, [[IW - 40, 220 + i * 380], [IW - 260, 220 + i * 380]], 6, '#2b2d39'); }
  // consola central
  R(c, 330, 120, 744, 2300, '#1d1f29', 13, 120);
  R(c, 380, 170, 644, 2200, '#262836', 9, 100);
  // base de carga inalámbrica
  R(c, 440, 300, 524, 540, '#15161d', 11, 50);
  R(c, 480, 340, 444, 460, '#1d1f29', 7, 36);
  O(c, 702, 570, 120, 100, '#2b2d39', 8);
  c.fillStyle = '#e8f4ff'; c.font = 'bold 60px Arial'; c.textAlign = 'center'; c.fillText('⚡', 702, 595);
  // portavasos
  R(c, 440, 930, 524, 400, '#15161d', 11, 50);
  O(c, 580, 1130, 100, 110, '#0b0b10', 9); O(c, 826, 1130, 100, 110, '#0b0b10', 9);
  O(c, 580, 1130, 70, 80, '#2b2d39', 6); O(c, 826, 1130, 70, 80, '#2b2d39', 6);
  // hueco inferior
  R(c, 440, 1420, 524, 600, '#101117', 11, 40);
  R(c, 470, 1450, 464, 540, '#1d1f29', 6, 30);
  // reposabrazos
  R(c, 440, 2090, 524, 240, '#3a3d4e', 11, 60);
  linea(c, [[470, 2210], [934, 2210]], 6, '#262836');
  return k;
}

function garaje() {
  const k = mk(), c = k.getContext('2d');
  c.fillStyle = '#e9dcc3'; c.fillRect(0, 0, IW, IH);
  for (let y = 0; y < 1700; y += 150) linea(c, [[0, y], [IW, y]], 4, '#c9b99c');
  for (let x = 0; x < IW; x += 150) for (let y = 0; y < 1700; y += 300) linea(c, [[x + ((y / 150) % 2 ? 75 : 0), y], [x + ((y / 150) % 2 ? 75 : 0), y + 150]], 4, '#c9b99c');
  // puerta del garaje
  R(c, 120, 500, 760, 900, '#cfd3de', 12);
  for (let y = 600; y < 1400; y += 100) linea(c, [[120, y], [880, y]], 8);
  R(c, 480, 1330, 80, 40, '#6b6f80', 6, 8);
  // estantería
  R(c, 960, 380, 400, 40, '#8a5a2b', 10); R(c, 960, 780, 400, 40, '#8a5a2b', 10); R(c, 960, 1180, 400, 40, '#8a5a2b', 10);
  R(c, 980, 380, 30, 1300, '#6b4421', 9); R(c, 1320, 380, 30, 1300, '#6b4421', 9);
  R(c, 1010, 240, 170, 140, '#e6788c', 9, 10); R(c, 1190, 290, 140, 90, '#7db5e8', 9, 10);
  R(c, 1020, 640, 150, 140, '#f2b266', 9, 10); R(c, 1190, 590, 130, 190, '#9bd18b', 9, 10);
  R(c, 1030, 1040, 290, 140, '#d6303f', 9, 10);
  // herramientas
  for (let i = 0; i < 4; i++) { R(c, 160 + i * 60, 220, 24, 170, '#6b6f80', 7, 8); R(c, 148 + i * 60, 190, 48, 40, '#d6303f', 7, 8); }
  // suelo
  c.fillStyle = grad(c, 1700, IH, '#9ea3b4', '#7a7f92'); c.fillRect(0, 1700, IW, IH - 1700);
  linea(c, [[0, 1700], [IW, 1700]], 12);
  for (let i = 0; i < 6; i++) linea(c, [[i * 300 - 40, 2490], [i * 300 + 80, 1700]], 5, '#6b6f80');
  R(c, 80, 2040, 460, 36, '#ffd84a', 7, 6); R(c, 800, 2040, 460, 36, '#ffd84a', 7, 6);
  return k;
}

function cafe() {
  const k = mk(), c = k.getContext('2d');
  c.fillStyle = '#f3d9b1'; c.fillRect(0, 0, IW, IH);
  for (let x = 0; x < IW; x += 140) linea(c, [[x, 0], [x, 1500]], 4, '#e4c28f');
  R(c, 160, 250, 1084, 780, '#9fd8f0', 13, 30);
  linea(c, [[702, 250], [702, 1030]], 12); linea(c, [[160, 640], [1244, 640]], 12);
  coche(c, 520, 930, 0.9, '#7db5e8'); nube(c, 940, 450, 0.8);
  R(c, 140, 1260, 1124, 130, '#8a5a2b', 12, 30);
  R(c, 110, 1390, 1184, 1106, '#b98046', 12, 30);
  for (let x = 220; x < IW - 100; x += 240) linea(c, [[x, 1420], [x, 2490]], 6, '#8a5a2b');
  O(c, 400, 1230, 70, 20, '#f4f4f4', 8); R(c, 350, 1160, 100, 70, '#f4f4f4', 8, 14);
  R(c, 880, 1130, 220, 130, '#e6788c', 9, 20); R(c, 940, 1060, 100, 80, '#3fa357', 9, 30);
  return k;
}

function maletero() {
  const k = mk(), c = k.getContext('2d');
  // parking exterior al fondo
  c.fillStyle = grad(c, 0, 1000, '#7ec9f0', '#e2f4fb'); c.fillRect(0, 0, IW, IH);
  nube(c, 280, 240, 1.1); nube(c, 1060, 400, 0.9);
  const cols = ['#f2b266', '#e6788c', '#7db5e8', '#f4e08a'];
  for (let i = 0; i < 5; i++) edificio(c, -20 + i * 300, 760 + (i % 2) * 60, 280, 560, cols[i % 4], 4, 3, '#4f5a7a');
  c.fillStyle = '#4d5062'; c.fillRect(0, 1320, IW, IH - 1320);
  for (let x = 120; x < IW; x += 330) P(c, [[x, 1400], [x + 30, 1400], [x - 30, 1520], [x - 60, 1520]], '#f4f4f4', 6);
  // maletero abierto: marco
  P(c, [[60, 1380], [IW - 60, 1380], [IW - 20, IH], [20, IH]], '#1b1d27', 14);
  P(c, [[150, 1450], [IW - 150, 1450], [IW - 110, 2380], [110, 2380]], '#3b3f55', 10);
  // umbral / alfombrilla
  R(c, 120, 1900, IW - 240, 420, '#565b74', 12, 40);
  for (let i = 0; i < 10; i++) linea(c, [[170 + i * 118, 1940], [170 + i * 118, 2280]], 5, '#434861');
  R(c, 90, 2310, IW - 180, 120, '#8a8fa6', 12, 30);
  R(c, 220, 2330, IW - 440, 70, '#6c7188', 6, 20);
  // portón levantado
  P(c, [[0, 0], [IW, 0], [IW, 360], [0, 360]], '#d6303f', 14);
  R(c, 140, 70, 1124, 190, '#1b1d27', 10, 40);
  return k;
}

function carretera() {
  const k = mk(), c = k.getContext('2d');
  c.fillStyle = grad(c, 0, 1200, '#5fb8f0', '#d4efff'); c.fillRect(0, 0, IW, IH);
  c.beginPath(); c.arc(300, 360, 110, 0, 7); c.fillStyle = '#ffe17a'; c.fill(); c.lineWidth = 9; c.strokeStyle = TINTA; c.stroke();
  nube(c, 800, 300, 1.2); nube(c, 1180, 560, 1);
  // montañas
  P(c, [[-20, 1250], [250, 800], [520, 1250]], '#7a8fb5', 11); P(c, [[380, 1250], [760, 650], [1140, 1250]], '#6a7fa5', 11); P(c, [[900, 1250], [1200, 880], [1440, 1250]], '#8497bb', 11);
  c.fillStyle = '#78c36b'; c.fillRect(-20, 1250, IW + 40, 700); linea(c, [[-20, 1250], [IW + 20, 1250]], 10);
  // carretera en perspectiva
  P(c, [[560, 1250], [840, 1250], [1500, IH], [-100, IH]], '#4d5062', 12);
  P(c, [[690, 1250], [714, 1250], [760, IH], [640, IH]], '#ffd84a', 6);
  P(c, [[560, 1250], [575, 1250], [-100, IH], [-100, IH]], '#f4f4f4', 5);
  arbol(c, 220, 1500, 1.1); arbol(c, 1180, 1500, 1); arbol(c, 400, 1360, 0.7);
  R(c, 1050, 1600, 18, 220, '#6b6f80', 7); R(c, 990, 1550, 140, 80, '#2f62c9', 8, 10);
  return k;
}

const hacen = { calle, interior, consola, garaje, cafe, maletero, carretera };
export const lienzos = Object.fromEntries(Object.entries(hacen).map(([n, f]) => [n, f()]));
