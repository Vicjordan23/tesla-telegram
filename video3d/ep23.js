// Episodio 23 «La consola maraca» (Ricks Clips 3, fondos de imagen nítidos): bandeja organizadora para la consola central
// (Spigen B0CQZ616TV, 36,99 €). Uso: node render.js <build>/ep23 --escena ep23.js [--fotos planos | --salida video.mp4]
import { L, cx, pj, texto, cartel, rayas, foco, tinte, palabra, salta, ease, fondo, arranca } from './motor_ric.js';
import { en, mano, moneda, llave, boli, cable, trapo, bandeja, brillos, sudor, interrog, gotas } from './ric_props.js';

const p = (id, w, d = 0.1) => palabra(id, w) - d;
const golpes = [[L.grito.t0, 18], [L.gancho.t0 + 0.5, 12], [L.gancho.t0 + 1.4, 12], [p('fallo', 'monedas', 0), 16], [L.producto.t0, 8]];
// objetos que saltan sueltos por la consola (monedas, llaves, bolis)
const sueltos = (t, x, y, n = 5, fuerza = 1) => {
  for (let i = 0; i < n; i++) {
    const f = Math.abs(Math.sin(t * (5 + i) + i)) * fuerza, px = x + (i - (n - 1) / 2) * 120, py = y - f * 150 - (i % 2) * 40;
    [moneda, llave, boli, moneda, boli][i % 5](px, py, 0.6, Math.sin(t * 7 + i) * 0.6);
  }
};

arranca({
  golpes,
  ficha: {
    nombre: ['Bandeja organizadora', 'para la consola central Spigen'],
    precio: '36,99 €',
    fecha: '04/12',
    modelos: ['Model Y Juniper y Model 3 Highland', 'Acolchado de silicona · según el vendedor'],
    dibujo: () => { bandeja(540, 690, 0.85, -0.05, 1); },
  },
  planos: [
    // 1. gancho: monedas y llaves saltando
    [0, (t, k) => {
      fondo('interior', k, { z: 1.4, x: 0.52, y: 0.8 });
      sueltos(t, 700, 1000, 3, 1);
      pj('ramon', t, 330, 1860, 330, { cara: 'sorpresa', mira: 0.5, izq: [-0.9, -0.5, 'abierta'], der: [0.9, -0.5, 'abierta'] });
    }],
    // 2. «maraca»
    [p('gancho', 'maraca', 0.6), (t, k) => {
      fondo('consola', k, { z: 1.15, x: 0.5, y: 0.5 });
      tinte('#0a0a14', 0.3);
      sueltos(t, 540, 1000, 5, 1.2);
      cartel(t, p('gancho', 'maraca', 0.5), '¡CHACA-CHACA!', 540, 480, 84, '#fff7d6', '#14141a', -0.04);
    }],
    // 3. grito
    ['grito', (t, k) => {
      fondo('interior', k, { z: 1.7, x: 0.5, y: 0.7 });
      rayas(t, 540, 1000, 0.8);
      pj('ramon', t, 540, 2080, 430, { cara: 'enfado', izq: [-0.95, -1.05, 'abierta'], der: [0.95, -1.05, 'abierta'], bote: 0.08 });
    }],
    // 4. contexto: monedas, llaves, cable, bolígrafos
    ['contexto', (t, k) => {
      fondo('consola', k, { z: 1.25, x: 0.5, y: 0.55 });
      tinte('#0a0a14', 0.45);
      foco(540, 900, 400);
      const a = (w) => salta((t - p('contexto', w, 0)) / 0.3);
      moneda(380, 800, 1.2 * a('monedas'), 0.2); moneda(520, 920, 1.0 * a('monedas'), -0.3);
      llave(690, 820, 0.9 * a('llaves'), 0.3);
      cable(540, 1040, 0.9 * a('cable'), 0.1, t, 0.4);
      boli(540, 700, 1.0 * a('bolígrafos'), -0.4); boli(560, 1180, 0.9 * a('bolígrafos'), 0.3, '#c8202b');
      cartel(t, p('contexto', 'monedas', 0.05), 'MONEDAS', 280, 520, 60, '#fff7d6', '#14141a', -0.06);
      cartel(t, p('contexto', 'llaves', 0.05), 'LLAVES', 790, 580, 60, '#e8f4ff', '#14243a', 0.06);
      cartel(t, p('contexto', 'cable', 0.05), 'CABLE', 760, 1240, 60, '#e8ffe9', '#0f3a17', -0.04);
    }],
    // 5. «chocando en cada curva»
    [p('contexto', 'chocando', 0.3), (t, k) => {
      fondo('calle', k, { z: 1.3, x: 0.5, y: 0.65 });
      sueltos(t, 540, 1100, 5, 1.0);
      cartel(t, p('contexto', 'chocando', 0.2), 'CHOCAN EN CADA CURVA', 540, 520, 56, '#ffe2e2', '#5a0f0f', 0.03);
    }],
    // 6. plan: el trapo
    ['plan', (t, k) => {
      fondo('garaje', k, { z: 1.3, x: 0.45, y: 0.62 });
      pj('ramon', t, 520, 1880, 340, { cara: 'chulo', mira: 0.4, der: [0.9, -1.0, 'puno'] });
      const [mx, my] = mano(520, 1880, 340, [0.9, -1.0]);
      trapo(mx + 30, my - 40, 0.5, 0.2 * Math.sin(t * 3));
      cartel(t, L.plan.t0 + 0.1, '«FÁCIL»', 540, 540, 80, '#fff7d6', '#14141a', 0.03);
    }],
    // 7. «el trapo aguantó»
    ['fallo', (t, k) => {
      fondo('consola', k, { z: 1.2, x: 0.5, y: 0.5 });
      tinte('#0a0a14', 0.35);
      trapo(540, 980, 1.6, 0);
      cartel(t, L.fallo.t0 + 0.1, 'EL TRAPO AGUANTA…', 540, 520, 66, '#fff7d6', '#14141a', -0.03);
    }],
    // 8. «las monedas rodaron»
    [p('fallo', 'monedas', 0.2), (t, k) => {
      fondo('calle', k, { z: 1.3, x: 0.5, y: 0.7 });
      const f = ease((t - p('fallo', 'monedas', 0)) / 1.6);
      for (let i = 0; i < 6; i++) moneda(200 + i * 130 + f * 160, 1050 + f * 400 + (i % 3) * 60, 0.8, f * 6 + i);
      cartel(t, p('fallo', 'monedas', 0.1), '¡MONEDAS POR TODAS PARTES!', 540, 520, 52, '#ffe2e2', '#5a0f0f', -0.03);
    }],
    // 9. «el cable se enredó en la palanca»
    [p('fallo', 'cable', 0.3), (t, k) => {
      fondo('interior', k, { z: 1.7, x: 0.45, y: 0.78 });
      tinte('#140a04', 0.2);
      cable(540, 1000, 1.7, 0.1, t, 1.2);
      pj('ramon', t, 300, 2000, 340, { cara: 'triste', mira: 0.8, izq: [-0.8, -0.8, 'abierta'], der: [0.8, -0.8, 'abierta'] });
      cartel(t, p('fallo', 'cable', 0.2), 'CABLE ENREDADO', 640, 520, 62, '#ffe2e2', '#5a0f0f', 0.04);
    }],
    // 10. producto: Paco con la bandeja
    ['producto', (t, k) => {
      fondo('garaje', k, { z: 1.6, x: 0.55, y: 0.6 });
      brillos(t, 700, 900, 250, 7);
      pj('paco', t, 400, 1840, 310, { cara: 'chulo', mira: 0.7, der: [0.95, -1.1, 'puno'] });
      const [mx, my] = mano(400, 1840, 310, [0.95, -1.1]);
      bandeja(mx + 80, my - 90, 0.42, 0.1 * Math.sin(t * 3));
    }],
    // 11. «acolchado de silicona»
    [p('producto', 'acolchado', 0.1), (t, k) => {
      fondo('consola', k, { z: 1.2, x: 0.5, y: 0.5 });
      tinte('#0a0a14', 0.4);
      foco(540, 960, 400);
      const v = ease((t - p('producto', 'acolchado', 0)) / 0.7);
      bandeja(540, 560 + v * 400, 1.35, 0, v > 0.95 ? 1 : 0);
      cartel(t, p('producto', 'acolchado', 0.05), 'ACOLCHADO SILENCIOSO', 540, 380, 60, '#e8f4ff', '#14243a', -0.03);
    }],
    // 12. «dos orificios para los cables»
    [p('producto', 'orificios', 0.3), (t, k) => {
      fondo('interior', k, { z: 1.6, x: 0.5, y: 0.8 });
      tinte('#0a0a14', 0.35);
      bandeja(540, 1050, 1.5, 0, 0);
      cable(300, 1050, 0.7, 0, t, 0);
      cable(780, 1050, 0.7, 3.14, t, 0);
      cartel(t, p('producto', 'orificios', 0.2), '2 ORIFICIOS PARA CABLES', 540, 520, 56, '#e8ffe9', '#0f3a17', 0.03);
    }],
    // 13. «se lava con agua»
    [p('producto', 'lava', 0.3), (t, k) => {
      fondo('consola', k, { z: 1.2, x: 0.5, y: 0.5 });
      tinte('#0a0a14', 0.3);
      bandeja(540, 1050, 1.5, 0, 1);
      gotas(t, 540, 650, 9, 160);
      brillos(t, 540, 1050, 300, 6);
      cartel(t, p('producto', 'lava', 0.2), 'SE LAVA CON AGUA', 540, 440, 66, '#e8f4ff', '#14243a', -0.03);
    }],
    // 14. modelo
    ['modelo', (t, k) => {
      fondo('interior', k, { z: 1.3, x: 0.55, y: 0.6 });
      pj('paco', t, 230, 1900, 255, { cara: 'feliz', mira: 0.8, der: [0.8, -1.25, 'indice'] });
      cartel(t, L.modelo.t0 + 0.05, 'MODEL Y JUNIPER', 640, 520, 62, '#ffe14d', '#14141a', -0.02);
      cartel(t, p('modelo', 'highland', 0.1), 'MODEL 3 HIGHLAND', 640, 660, 56, '#e8ffe9', '#0f3a17', 0.03);
    }],
    // 15. remate: la consola de Paco en silencio
    ['remate', (t, k) => {
      fondo('interior', k, { z: 1.25, x: 0.5, y: 0.66 });
      brillos(t, 740, 900, 230, 6);
      pj('paco', t, 760, 1850, 230, { cara: 'chulo', mira: -0.3, der: [0.9, -1.0, 'puno'] });
      pj('ramon', t, 300, 1850, 230, { cara: 'duda', mira: 0.6 });
      cartel(t, L.remate.t0 + 0.1, '✔ EN SILENCIO', 760, 600, 58, '#e8ffe9', '#0f3a17', 0.04);
    }],
    // 16. «sigue sonando»
    [p('remate', 'sigue', 0.3), (t, k) => {
      fondo('consola', k, { z: 1.3, x: 0.5, y: 0.5 });
      tinte('#0a0a14', 0.3);
      sueltos(t, 540, 1000, 5, 1.2);
      sudor(t, 540, 1700, 300);
      cartel(t, p('remate', 'sigue', 0.2), 'SIGUE SONANDO', 540, 520, 72, '#ffe9b8', '#4a2a10', -0.03);
    }],
    // 17. enlace
    ['enlace', (t, k) => {
      fondo('garaje', k, { z: 1.8, x: 0.35, y: 0.6 });
      pj('ramon', t, 540, 2010, 410, { cara: t > L.enlace.t1 ? 'feliz' : 'duda', ladea: -0.06, izq: [-0.2, -0.4, 'puno'], der: [0.2, -0.4, 'puno'] });
    }],
  ],
});
