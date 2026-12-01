// Objetos dibujados en 2D (canvas), con el mismo trazo grueso que los personajes. Coordenadas en píxeles.
const TINTA = '#0b0b10';

export function forma(c, trazo, color, borde = 10) {
  c.beginPath(); trazo(); c.fillStyle = color; c.fill();
  if (borde) { c.lineWidth = borde; c.strokeStyle = TINTA; c.lineJoin = 'round'; c.stroke(); }
}
const caja = (c, x, y, w, h, r, color, borde = 10) => forma(c, () => c.roundRect(x, y, w, h, r), color, borde);
const circulo = (c, x, y, r, color, borde = 10) => forma(c, () => c.arc(x, y, Math.max(1, r), 0, Math.PI * 2), color, borde);
const poli = (c, p, color, borde = 10) => forma(c, () => { p.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y))); c.closePath(); }, color, borde);
export function trazo(c, puntos, ancho, color = TINTA) {
  c.save(); c.lineCap = 'round'; c.lineJoin = 'round';
  c.beginPath(); c.moveTo(...puntos[0]);
  if (puntos.length === 4) c.bezierCurveTo(...puntos[1], ...puntos[2], ...puntos[3]);
  else for (const p of puntos.slice(1)) c.lineTo(...p);
  c.lineWidth = ancho; c.strokeStyle = color; c.stroke(); c.restore();
}
export const cable = (c, puntos, color = '#2a2f45', ancho = 22) => { trazo(c, puntos, ancho + 12); trazo(c, puntos, ancho, color); };

function en(c, x, y, g, s, fn) { c.save(); c.translate(x, y); c.rotate(g); c.scale(s, s); fn(); c.restore(); }

export function naranja(c, x, y, r, giro = 0) {
  en(c, x, y, giro, r / 100, () => {
    circulo(c, 0, 0, 100, '#ff9a1f', 12);
    circulo(c, -32, -34, 22, '#ffc56b', 0);
    for (const [a, b] of [[30, 20], [52, -14], [8, 52], [-30, 28]]) circulo(c, a, b, 5, '#dd7600', 0);
    poli(c, [[0, -92], [46, -128], [26, -84]], '#3f9a45', 9);
  });
}

// bolsa de papel; (x,y) = centro de la base. llena: asoman naranjas
export function bolsa(c, x, y, s = 1, giro = 0, llena = true) {
  en(c, x, y, giro, s, () => {
    trazo(c, [[-55, -285], [-60, -400], [60, -400], [55, -285]], 18);
    if (llena) for (const [a, b] of [[-62, -292], [5, -315], [68, -290]]) naranja(c, a, b, 46, a / 90);
    poli(c, [[-135, -290], [135, -290], [115, 0], [-115, 0]], '#c89563');
    poli(c, [[55, -290], [135, -290], [115, 0], [70, 0]], '#ac7c4f', 0);
    trazo(c, [[-135, -245], [135, -245]], 8);
  });
}

// asiento visto por detrás con dos ganchos; (x,y) = centro. gancho 0..1 aparece
export function asiento(c, x, y, s = 1, gancho = 1) {
  en(c, x, y, 0, s, () => {
    caja(c, -150, -560, 300, 260, 110, '#e9e6df', 12);
    for (const k of [-62, 62]) caja(c, k - 14, -320, 28, 90, 8, '#9aa0ad', 8);
    forma(c, () => { c.moveTo(-260, 420); c.bezierCurveTo(-330, -80, -270, -260, -120, -265); c.lineTo(120, -265); c.bezierCurveTo(270, -260, 330, -80, 260, 420); c.closePath(); }, '#2c3040', 12);
    forma(c, () => { c.moveTo(-190, 420); c.bezierCurveTo(-225, 40, -190, -170, -90, -190); c.lineTo(90, -190); c.bezierCurveTo(190, -170, 225, 40, 190, 420); c.closePath(); }, '#3b4056', 6);
    if (gancho > 0) for (const k of [-62, 62]) en(c, k, -255, 0, gancho, () => {
      caja(c, -30, -20, 60, 120, 20, '#14161f', 9);
      trazo(c, [[0, 60], [0, 130], [34, 132], [38, 100]], 24);
      trazo(c, [[0, 60], [0, 130], [34, 132], [38, 100]], 8, '#565d78');
    });
  });
}

// barra cargadora de consola con dos cables retráctiles; sale 0..1
export function cargador(c, x, y, s = 1, sale = 0) {
  en(c, x, y, 0, s, () => {
    for (const k of [-1, 1]) {
      const px = k * (150 + 90 * sale), py = 70 + 330 * sale;
      if (sale > 0.02) cable(c, [[k * 150, 55], [k * 150, 150 * sale + 60], [px, py - 90 * sale], [px, py]], '#8d95ab', 16);
      en(c, px, py + 20, 0, 1, () => { caja(c, -34, -20, 68, 64, 14, '#c8cdda', 8); caja(c, -14, 40, 28, 34, 10, '#f1f3f8', 7); });
    }
    caja(c, -360, -95, 720, 70, 34, '#262a38', 11);
    caja(c, -370, -50, 740, 120, 30, '#b9bfce', 11);
    caja(c, -330, -22, 660, 62, 18, '#1a1d28', 8);
    for (const k of [-150, 150]) caja(c, k - 55, -8, 110, 34, 10, '#4b516a', 6);
    for (const k of [-32, 32]) caja(c, k - 22, 0, 44, 18, 9, '#05060a', 0);
  });
}

export function movil(c, x, y, s = 1, carga = 1, giro = 0) {
  en(c, x, y, giro, s, () => {
    caja(c, -105, -200, 210, 400, 38, '#171a26', 11);
    caja(c, -86, -178, 172, 356, 22, '#0d2a2a', 0);
    caja(c, -52, -42, 104, 66, 12, '#05110f', 8);
    caja(c, 52, -24, 14, 30, 4, '#05110f', 5);
    caja(c, -44, -34, 88 * Math.max(0.08, carga), 50, 7, carga > 0.3 ? '#5dff8d' : '#ff4d4d', 0);
    c.fillStyle = '#fff'; c.font = '900 52px Arial'; c.textAlign = 'center'; c.fillText(Math.round(carga * 100) + ' %', 0, 100);
  });
}

export function regleta(c, x, y, s = 1) {
  en(c, x, y, -0.12, s, () => {
    caja(c, -300, -60, 600, 120, 36, '#f3f1ea');
    for (let i = 0; i < 4; i++) { const px = -210 + i * 140; circulo(c, px, 0, 44, '#d9d5ca', 7); circulo(c, px - 15, 0, 8, TINTA, 0); circulo(c, px + 15, 0, 8, TINTA, 0); }
  });
}

// maraña de cables alrededor de un punto
export function marana(c, x, y, rx, ry, t, n = 7) {
  const colores = ['#2a2f45', '#e8e8ee', '#d6303f', '#2f62c9', '#222222', '#ffc43d', '#7a4cc9'];
  for (let i = 0; i < n; i++) {
    const a = i * 2.4 + Math.sin(t * 3 + i) * 0.12, b = a + 2.6 + (i % 3) * 0.5;
    const p = [x + Math.cos(a) * rx, y + Math.sin(a * 1.3) * ry];
    const q = [x + Math.cos(b) * rx, y + Math.sin(b * 1.7) * ry];
    cable(c, [p, [x + Math.cos(a + 1) * rx * 1.5, p[1] + 190], [x + Math.cos(b - 1) * rx * 1.5, q[1] - 170], q], colores[i % colores.length], 14);
    caja(c, q[0] - 22, q[1] - 17, 44, 34, 8, '#c8cdda', 6);
  }
}

export function abeto(c, x, y, s = 1, giro = 0) {
  en(c, x, y, giro, s, () => {
    caja(c, -38, -70, 76, 110, 12, '#7a4b28');
    [[290, -60, -330], [230, -230, -480], [165, -390, -610]].forEach(([w, base, punta]) => poli(c, [[-w, base], [0, punta], [w, base]], '#2c7a3c', 11));
    [['#ffd23f', -120, -140], ['#ff4d4d', 100, -170], ['#4db8ff', -40, -300], ['#ffd23f', 80, -350], ['#ff4d4d', -55, -450], ['#4db8ff', 30, -190]].forEach(([k, a, b]) => circulo(c, a, b, 22, k, 6));
    poli(c, [[0, -680], [18, -628], [70, -628], [28, -598], [44, -548], [0, -578], [-44, -548], [-28, -598], [-70, -628], [-18, -628]], '#ffe14d', 7);
  });
}

export function manchas(c, puntos, color = '#7a4f2a') {
  for (const [x, y, r] of puntos) {
    if (r <= 1) continue;
    forma(c, () => { for (let i = 0; i <= 40; i++) { const a = (i / 40) * Math.PI * 2, k = r * (1 + 0.18 * Math.sin(a * 5 + r) + 0.1 * Math.sin(a * 3)); c[i ? 'lineTo' : 'moveTo'](x + Math.cos(a) * k, y + Math.sin(a) * k * 0.75); } c.closePath(); }, color, 6);
    circulo(c, x + r * 1.4, y + r * 0.5, r * 0.18, color, 0);
  }
}

// maletero abierto visto desde atrás: respaldos de la 2.ª fila; funda 0..1 = paneles puestos
export function maletero(c, x, y, s = 1, funda = 0) {
  en(c, x, y, 0, s, () => {
    forma(c, () => { c.moveTo(-480, 330); c.bezierCurveTo(-500, -300, -330, -430, 0, -430); c.bezierCurveTo(330, -430, 500, -300, 480, 330); c.closePath(); }, '#d3d7e0', 14);
    forma(c, () => { c.moveTo(-420, 270); c.bezierCurveTo(-430, -240, -300, -360, 0, -360); c.bezierCurveTo(300, -360, 430, -240, 420, 270); c.closePath(); }, '#20232f', 10);
    for (const [a, w] of [[-370, 280], [-80, 160], [90, 280]]) {
      caja(c, a, -230, w, 400, 46, '#ece8df', 9);
      caja(c, a + w * 0.22, -285, w * 0.56, 75, 30, '#ece8df', 8);
    }
    caja(c, -420, 175, 840, 95, 20, '#4a5064', 9);
    if (funda > 0) {
      c.save(); c.globalAlpha = Math.min(1, funda * 1.6);
      const baja = (1 - Math.min(1, funda)) * -240;
      for (const [a, w] of [[-376, 292], [-76, 152], [84, 292]]) {
        caja(c, a, -238 + baja, w, 416, 40, '#2e3242', 10);
        caja(c, a + 22, -212 + baja, w - 44, 364, 28, '#3a3f52', 5);
        caja(c, a + w / 2 - 17, -50 + baja, 34, 86, 17, '#ece8df', 6);
      }
      c.restore();
    }
  });
}

export function sabana(c, x, y, s = 1, caida = 0) {
  en(c, x, y + caida * 420, caida * 0.5, s, () => {
    forma(c, () => { c.moveTo(-390, -250); c.quadraticCurveTo(0, -300, 390, -240); c.quadraticCurveTo(340, 0, 400, 190); c.quadraticCurveTo(200, 130, 80, 210); c.quadraticCurveTo(-100, 120, -240, 200); c.quadraticCurveTo(-330, 130, -400, 180); c.quadraticCurveTo(-340, -30, -390, -250); c.closePath(); }, '#cfe3ff', 10);
    for (let i = -3; i <= 3; i += 2) trazo(c, [[i * 100, -250], [i * 108, 160]], 22, '#9fc0ee');
  });
}

export function paloma(c, x, y, s = 1, aleteo = 0, volteo = 1) {
  c.save(); c.translate(x, y); c.scale(s * volteo, s);
  const a = Math.sin(aleteo) * 70;
  poli(c, [[-20, -20], [-130, -90 - a], [-50, 20]], '#7c869c');
  poli(c, [[-90, 0], [-175, -25], [-165, 40]], '#6a7388');
  forma(c, () => c.ellipse(0, 0, 112, 72, -0.15, 0, Math.PI * 2), '#98a2b8');
  circulo(c, 92, -62, 54, '#98a2b8');
  forma(c, () => c.ellipse(70, -20, 34, 22, -0.6, 0, Math.PI * 2), '#5fbf9a', 0);
  circulo(c, 106, -74, 18, '#fff', 6); circulo(c, 111, -72, 8, TINTA, 0);
  trazo(c, [[82, -104], [128, -90]], 10);
  poli(c, [[138, -66], [188, -48], [136, -38]], '#ffb02e', 8);
  poli(c, [[10, -10], [-90, 60 + a], [60, 15]], '#b3bcd0');
  c.restore();
}

// coche de perfil; funda 0..1 baja por encima; sucio: manchas blancas
export function coche(c, x, y, s = 1, funda = 0, sucio = 0, color = '#d6303f') {
  en(c, x, y, 0, s, () => {
    forma(c, () => { c.moveTo(-440, -70); c.bezierCurveTo(-445, -170, -350, -190, -280, -200); c.bezierCurveTo(-160, -330, 90, -350, 220, -240); c.bezierCurveTo(340, -190, 450, -180, 445, -80); c.lineTo(440, -55); c.lineTo(-435, -55); c.closePath(); }, color, 12);
    forma(c, () => { c.moveTo(-225, -205); c.bezierCurveTo(-130, -305, 70, -320, 180, -225); c.closePath(); }, '#1d2a3f', 8);
    trazo(c, [[-20, -292], [-20, -210]], 12);
    for (const k of [-270, 270]) { circulo(c, k, -60, 82, '#17181d'); circulo(c, k, -60, 40, '#c9ced8', 7); }
    if (sucio > 0) manchas(c, [[-150, -270, 34 * sucio], [130, -255, 22 * sucio], [300, -150, 28 * sucio]], '#f4f4ee');
    if (funda > 0) {
      c.save();
      c.beginPath(); c.rect(-520, -480, 1040, 480 * funda); c.clip();
      const silueta = () => { c.moveTo(-475, -45); c.bezierCurveTo(-480, -200, -380, -215, -295, -225); c.bezierCurveTo(-170, -370, 100, -385, 240, -262); c.bezierCurveTo(370, -215, 485, -200, 478, -45); c.lineTo(350, -35); c.quadraticCurveTo(270, -150, 190, -35); c.lineTo(-190, -35); c.quadraticCurveTo(-270, -150, -350, -35); c.closePath(); };
      forma(c, silueta, '#232733', 12);
      c.save(); c.beginPath(); silueta(); c.clip(); c.fillStyle = '#cfd5e2'; c.fillRect(-520, -480, 1040, 270); c.restore();
      c.beginPath(); silueta(); c.lineWidth = 12; c.strokeStyle = TINTA; c.stroke();
      trazo(c, [[-300, -190], [-210, -192]], 14, '#ffe14d'); trazo(c, [[220, -192], [310, -188]], 14, '#ffe14d');
      c.restore();
    }
  });
}

export function paraguas(c, x, y, s = 1, giro = 0) {
  en(c, x, y, giro, s, () => {
    trazo(c, [[0, -40], [0, 300], [-45, 320], [-60, 285]], 20);
    forma(c, () => { c.moveTo(-250, 0); c.bezierCurveTo(-220, -230, 220, -230, 250, 0); for (let i = 3; i >= -2; i--) c.quadraticCurveTo(i * 100 - 50, -50, (i - 1) * 100 + (i === -2 ? 50 : 0), 0); c.closePath(); }, '#7a4cc9', 11);
    circulo(c, 0, -175, 14, TINTA, 0);
  });
}

export function zumo(c, x, y, s = 1, giro = 0) {
  en(c, x, y, giro, s, () => {
    trazo(c, [[25, -150], [60, -240], [100, -250]], 18, '#ffffff');
    caja(c, -75, -170, 150, 220, 18, '#fff3d6');
    caja(c, -75, -100, 150, 100, 0, '#ff9a1f', 8);
    naranja(c, 0, -48, 34);
  });
}

export function pie(c, x, y, s = 1, giro = 0) {
  en(c, x, y, giro, s, () => {
    trazo(c, [[-330, -210], [-150, -90], [0, -20]], 70);
    forma(c, () => c.ellipse(40, 0, 130, 66, 0.25, 0, Math.PI * 2), '#262a3d');
  });
}
