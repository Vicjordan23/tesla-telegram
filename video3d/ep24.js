// Episodio 24 «La maleta y el maletero» (fondos DIBUJADOS en código): protector de umbral del maletero Spigen B0FBHD7RVT (39,99 €).
// Uso: node render.js <build>/ep24 --escena ep24.js [--fotos planos | --salida video.mp4]
import { L, cx, pj, texto, cartel, rayas, foco, tinte, palabra, salta, ease, fondo, arranca } from './motor_dib.js';
import { en, mano, brillos, sudor, trapo, maleta, umbral, raya } from './dib_props.js';

const p = (id, w, d = 0.1) => palabra(id, w) - d;
const golpes = [[L.grito.t0, 18], [p('gancho', 'otra', 0), 14], [p('fallo', 'raya', 0), 16], [L.producto.t0, 8]];
const sube = (t, id, w) => salta((t - p(id, w, 0)) / 0.3);

arranca({
  golpes,
  ficha: {
    nombre: ['Protector de umbral del maletero', 'Spigen para Model Y Juniper'],
    precio: '39,99 €',
    fecha: '04/12',
    modelos: ['Model Y Juniper Premium y Performance', 'No vale para el Standard · según el vendedor'],
    dibujo: () => { umbral(540, 690, 1.05, -0.05, 1); },
  },
  planos: [
    // 1. gancho: Ramón arrastra la maleta por el borde
    [0, (t, k) => {
      fondo('maletero', k, { z: 1.25, x: 0.5, y: 0.78 });
      const v = Math.sin(t * 6) * 0.05;
      maleta(660, 1180 - 40 * Math.abs(Math.sin(t * 5)), 1.45, v);
      pj('ramon', t, 300, 1900, 330, { cara: 'sorpresa', mira: 0.6, izq: [-0.9, -0.6, 'abierta'], der: [0.9, -0.5, 'abierta'] });
    }],
    // 2. «otra vez»: el borde con una raya
    [p('gancho', 'otra', 0.6), (t, k) => {
      fondo('maletero', k, { z: 1.9, x: 0.5, y: 0.88 });
      raya(260, 1760, 360); raya(620, 1720, 300);
      cartel(t, p('gancho', 'otra', 0.5), '¡OTRA VEZ!', 540, 540, 92, '#ffe2e2', '#5a0f0f', -0.04);
    }],
    // 3. grito
    ['grito', (t, k) => {
      fondo('maletero', k, { z: 1.7, x: 0.5, y: 0.8 });
      rayas(t, 540, 1000, 0.8);
      pj('ramon', t, 540, 2080, 430, { cara: 'enfado', izq: [-0.95, -1.05, 'abierta'], der: [0.95, -1.05, 'abierta'], bote: 0.08 });
    }],
    // 4. contexto: tela del borde y cosas de Navidad
    ['contexto', (t, k) => {
      fondo('maletero', k, { z: 1.7, x: 0.5, y: 0.86 });
      tinte('#0a0a14', 0.25);
      umbral(540, 1350, 1.4 * sube(t, 'contexto', 'borde'), 0, 0);
      cartel(t, p('contexto', 'tela', 0.05), 'BORDE DE TELA', 540, 560, 62, '#e8f4ff', '#14243a', -0.03);
      const a = sube(t, 'contexto', 'maleta'); maleta(330, 1560, 0.9 * a, -0.2);
      const b = sube(t, 'contexto', 'caja');
      if (b > 0) { cx.save(); cx.translate(700, 1560); cx.scale(b, b); cx.fillStyle = '#c99a5b'; cx.strokeStyle = '#0b0b10'; cx.lineWidth = 9; cx.fillRect(-90, -70, 180, 140); cx.strokeRect(-90, -70, 180, 140); cx.restore(); }
      texto('🎁', 880, 1560, 150 * sube(t, 'contexto', 'bolsa') / 1.2, '#fff', 1);
    }],
    // 5. arañazos y roces
    [p('contexto', 'arañazos', 0.2), (t, k) => {
      fondo('maletero', k, { z: 2.1, x: 0.5, y: 0.9 });
      const a = (w) => ease((t - p('contexto', w, 0)) / 0.25);
      raya(200, 1760, 320 * a('arañazos')); raya(560, 1720, 360 * a('arañazos')); raya(380, 1810, 300 * a('roces'));
      cartel(t, p('contexto', 'arañazos', 0.1), 'ARAÑAZOS', 380, 560, 72, '#ffe2e2', '#5a0f0f', -0.04);
      cartel(t, p('contexto', 'roces', 0.1), 'ROCES', 760, 700, 72, '#fff7d6', '#14141a', 0.05);
    }],
    // 6. plan: la toalla
    ['plan', (t, k) => {
      fondo('garaje', k, { z: 1.3, x: 0.45, y: 0.62 });
      pj('ramon', t, 520, 1880, 340, { cara: 'chulo', mira: 0.4, der: [0.9, -1.0, 'puno'] });
      const [mx, my] = mano(520, 1880, 340, [0.9, -1.0]);
      trapo(mx + 30, my - 40, 0.5, 0.2 * Math.sin(t * 3));
      cartel(t, L.plan.t0 + 0.1, '«FÁCIL»', 540, 540, 80, '#fff7d6', '#14141a', 0.03);
    }],
    // 7. fallo: la toalla resbala y queda la raya
    ['fallo', (t, k) => {
      fondo('maletero', k, { z: 1.9, x: 0.5, y: 0.88 });
      const r = ease((t - p('fallo', 'resbaló', 0)) / 0.8);
      trapo(540 + r * 380, 1720 + r * 80, 0.85, 0.15 * r);
      maleta(360 + r * 100, 1500, 0.9, -0.3 * r);
      const rr = ease((t - p('fallo', 'raya', 0)) / 0.3);
      raya(220, 1780, 560 * rr);
      cartel(t, p('fallo', 'raya', 0.05), 'RAYA NUEVA', 540, 520, 80, '#ffe2e2', '#5a0f0f', -0.03);
    }],
    // 8. producto: Paco con el protector
    ['producto', (t, k) => {
      fondo('garaje', k, { z: 1.6, x: 0.55, y: 0.6 });
      brillos(t, 700, 900, 250, 7);
      pj('paco', t, 400, 1840, 310, { cara: 'chulo', mira: 0.7, der: [0.95, -1.1, 'puno'] });
      const [mx, my] = mano(400, 1840, 310, [0.95, -1.1]);
      umbral(mx + 150, my - 70, 0.5, 0.1 * Math.sin(t * 3), 1);
    }],
    // 9. «cubre el borde de lado a lado»
    [p('producto', 'tpe', 0.3), (t, k) => {
      fondo('maletero', k, { z: 1.9, x: 0.5, y: 0.88 });
      const v = ease((t - p('producto', 'tpe', 0)) / 0.7);
      umbral(540, 1740 - (1 - v) * 700, 1.5, 0, v > 0.95 ? 1 : 0);
      brillos(t, 540, 1700, 320, 6);
      cartel(t, p('producto', 'tpe', 0.1), 'TPE RESISTENTE', 540, 520, 70, '#e8f4ff', '#14243a', -0.03);
    }],
    // 10. velcro y sello
    [p('producto', 'velcro', 0.3), (t, k) => {
      fondo('maletero', k, { z: 2.1, x: 0.5, y: 0.9 });
      tinte('#0a0a14', 0.25);
      umbral(540, 1740, 1.7, 0, 1);
      cartel(t, p('producto', 'velcro', 0.2), 'CON VELCRO', 540, 520, 66, '#fff7d6', '#14141a', 0.03);
      cartel(t, p('producto', 'herramientas', 0.4), 'SIN HERRAMIENTAS', 540, 700, 62, '#e8ffe9', '#0f3a17', -0.03);
    }],
    // 11. modelo
    ['modelo', (t, k) => {
      fondo('calle', k, { z: 1.3, x: 0.55, y: 0.6 });
      pj('paco', t, 230, 1900, 255, { cara: 'feliz', mira: 0.8, der: [0.8, -1.25, 'indice'] });
      cartel(t, L.modelo.t0 + 0.05, 'MODEL Y JUNIPER', 640, 520, 62, '#ffe14d', '#14141a', -0.02);
      cartel(t, p('modelo', 'premium', 0.1), 'PREMIUM Y PERFORMANCE', 640, 660, 48, '#e8ffe9', '#0f3a17', 0.03);
      cartel(t, p('modelo', 'standard', 0.1), '✖ STANDARD', 640, 800, 56, '#ffe2e2', '#5a0f0f', -0.03);
    }],
    // 12. remate: el maletero de Paco intacto
    ['remate', (t, k) => {
      fondo('maletero', k, { z: 1.4, x: 0.5, y: 0.8 });
      brillos(t, 740, 1200, 230, 6);
      pj('paco', t, 760, 1850, 230, { cara: 'chulo', mira: -0.3, der: [0.9, -1.0, 'puno'] });
      pj('ramon', t, 300, 1850, 230, { cara: 'duda', mira: 0.6 });
      cartel(t, L.remate.t0 + 0.1, '✔ COMO NUEVO', 760, 600, 58, '#e8ffe9', '#0f3a17', 0.04);
    }],
    // 13. «lleva su firma»
    [p('remate', 'firma', 0.3), (t, k) => {
      fondo('maletero', k, { z: 2.0, x: 0.5, y: 0.9 });
      raya(180, 1730, 700); raya(260, 1810, 500);
      sudor(t, 540, 1500, 300);
      cartel(t, p('remate', 'firma', 0.2), 'LA FIRMA DE RAMÓN', 540, 520, 64, '#ffe9b8', '#4a2a10', -0.03);
    }],
    // 14. enlace
    ['enlace', (t, k) => {
      fondo('garaje', k, { z: 1.8, x: 0.35, y: 0.6 });
      pj('ramon', t, 540, 2010, 410, { cara: t > L.enlace.t1 ? 'feliz' : 'duda', ladea: -0.06, izq: [-0.2, -0.4, 'puno'], der: [0.2, -0.4, 'puno'] });
    }],
  ],
});
