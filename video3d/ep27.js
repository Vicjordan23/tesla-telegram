// Episodio 27 «Los pedales resbalan» (fondos dibujados + FOTO REAL del producto): Spigen pedales antideslizantes para Tesla B0GVL2N8VY (39,99 €).
// Se dice que es PARA TESLA (sin modelo concreto) y que no vale para cualquier coche. Paco: camiseta roja con símbolo Tesla blanco.
// Uso: node render.js <build>/ep27 --escena ep27.js [--fotos planos | --salida video.mp4]   (foto en <build>/ep27/fondos/producto.jpg)
import { L, cx, pj, texto, cartel, rayas, foco, tinte, palabra, salta, ease, fondo, arranca } from './motor_dib.js';
import { en, mano, brillos, sudor, gotas, fotoProd, flecha } from './dib_props.js';

const p = (id, w, d = 0.1) => palabra(id, w) - d;
const golpes = [[L.grito.t0, 18], [p('fallo', 'semáforo', 0), 14], [L.producto.t0, 8], [L.tesla.t0, 10]];

// semáforo dibujado: s = escala, rojo encendido
function semaforo(x, y, s = 1) {
  en(x, y, s, 0, () => {
    cx.save(); cx.lineWidth = 10; cx.strokeStyle = '#0b0b10';
    cx.fillStyle = '#3a3d48'; cx.fillRect(-14, 60, 28, 260); cx.strokeRect(-14, 60, 28, 260);
    cx.fillStyle = '#1c1d24'; cx.beginPath(); cx.roundRect(-55, -150, 110, 220, 22); cx.fill(); cx.stroke();
    [['#ff2d2d', -92], ['#4a3a10', -35], ['#103a1c', 22]].forEach(([c, yy]) => {
      cx.fillStyle = c; cx.beginPath(); cx.arc(0, yy, 24, 0, 7); cx.fill();
    });
    cx.restore();
  });
}

arranca({
  golpes,
  ficha: {
    nombre: ['Pedales antideslizantes Spigen', 'de acero inoxidable · hechos para Tesla'],
    precio: '39,99 €',
    fecha: '04/12',
    modelos: ['Freno y acelerador · se ponen en 1 minuto', 'Específicos para Tesla · compatibilidad según el vendedor'],
    dibujo: () => { fotoProd(540, 690, 330, -0.03, 1); },
  },
  planos: [
    // 1. gancho: lluvia y el pie resbala
    [0, (t, k) => {
      fondo('calle', k, { z: 1.25, x: 0.55, y: 0.62 });
      tinte('#0a1428', 0.25);
      gotas(t, 540, 200, 14, 900);
      pj('ramon', t, 300, 1900, 330, { cara: 'sorpresa', mira: 0.6, izq: [-0.9, -0.6, 'abierta'], der: [0.9, -0.5, 'abierta'] });
      cartel(t, p('gancho', 'resbala', 0.1), 'PIE MOJADO', 700, 600, 66, '#e8f4ff', '#14243a', 0.04);
    }],
    // 2. grito
    ['grito', (t, k) => {
      fondo('calle', k, { z: 1.6, x: 0.5, y: 0.7 });
      rayas(t, 540, 1000, 0.8);
      pj('ramon', t, 480, 2080, 430, { cara: 'enfado', izq: [-0.95, -1.05, 'abierta'], der: [0.95, -1.05, 'abierta'], bote: 0.08 });
      cartel(t, L.grito.t0 + 0.1, '¡NO FRENA!', 540, 520, 92, '#ffe2e2', '#5a0f0f', -0.03);
    }],
    // 3. contexto
    ['contexto', (t, k) => {
      fondo('calle', k, { z: 1.3, x: 0.55, y: 0.65 });
      tinte('#0a0a14', 0.2);
      gotas(t, 540, 200, 10, 900);
      semaforo(840, 1000, 1.4 * salta((t - p('contexto', 'semáforo', 0.2)) / 0.3));
      cartel(t, p('contexto', 'Suela', 0.05), 'SUELA MOJADA', 300, 560, 62, '#e8f4ff', '#14243a', -0.05);
      cartel(t, p('contexto', 'pedal', 0.05), 'PEDAL LISO', 320, 760, 66, '#fff7d6', '#14141a', 0.04);
      cartel(t, p('contexto', 'rojo', 0.1), 'SEMÁFORO EN ROJO', 540, 400, 58, '#ffe2e2', '#5a0f0f', -0.03);
    }],
    // 4. plan
    ['plan', (t, k) => {
      fondo('garaje', k, { z: 1.3, x: 0.45, y: 0.62 });
      pj('ramon', t, 520, 1880, 340, { cara: 'chulo', mira: 0.4, der: [0.9, -1.0, 'puno'] });
      texto('🧦', 760, 1450, 190 * salta((t - L.plan.t0 - 0.3) / 0.3), '#fff', 1);
      cartel(t, L.plan.t0 + 0.1, '«CALCETINES DE LANA»', 540, 540, 70, '#fff7d6', '#14141a', 0.03);
    }],
    // 5. fallo: el semáforo se acerca
    ['fallo', (t, k) => {
      fondo('calle', k, { z: 1.3, x: 0.55, y: 0.62 });
      gotas(t, 540, 200, 10, 900);
      const r = ease((t - p('fallo', 'resbalaba', 0)) / 3.0);
      semaforo(540, 950 + r * 200, 0.8 + r * 1.6);
      cartel(t, p('fallo', 'resbalaba', 0.1), '¡MÁS RESBALADIZO!', 540, 420, 64, '#ffe2e2', '#5a0f0f', -0.03);
    }],
    // 6. producto: Paco (camiseta roja, símbolo blanco)
    ['producto', (t, k) => {
      fondo('garaje', k, { z: 1.6, x: 0.55, y: 0.6 });
      brillos(t, 700, 900, 250, 7);
      pj('paco', t, 400, 1840, 310, { cara: 'chulo', mira: 0.7, der: [0.95, -1.1, 'puno'] });
    }],
    // 7. revelado de la foto real
    [p('producto', 'pedales', 0.15), (t, k) => {
      fondo('garaje', k, { z: 1.3, x: 0.5, y: 0.6 });
      tinte('#0a0a14', 0.45);
      foco(540, 960, 520);
      fotoProd(540, 960, 860, -0.03, salta((t - p('producto', 'pedales', 0.15)) / 0.4));
      cartel(t, p('producto', 'pedales', 0.1), 'PEDALES ANTIDESLIZANTES', 540, 430, 52, '#e8f4ff', '#14243a', -0.02);
    }],
    // 8. acero inoxidable
    [p('producto', 'acero', 0.2), (t, k) => {
      fondo('garaje', k, { z: 1.3, x: 0.5, y: 0.6 });
      tinte('#0a0a14', 0.45);
      fotoProd(540, 960, 860, -0.03, 1);
      flecha(130, 700, 345, 960, '#ffe14d', t);
      cartel(t, p('producto', 'acero', 0.1), 'ACERO INOXIDABLE', 540, 380, 58, '#e8f4ff', '#14243a', 0.03);
    }],
    // 9. relieve de goma
    [p('producto', 'relieve', 0.2), (t, k) => {
      fondo('garaje', k, { z: 1.3, x: 0.5, y: 0.6 });
      tinte('#0a0a14', 0.45);
      fotoProd(540, 960, 860, -0.03, 1);
      flecha(900, 680, 700, 910, '#ff8a3d', t);
      cartel(t, p('producto', 'relieve', 0.1), 'RELIEVE DE GOMA QUE AGARRA', 540, 380, 48, '#ffe9b8', '#4a2a10', -0.03);
    }],
    // 10. un minuto
    [p('producto', 'minuto', 0.4), (t, k) => {
      fondo('garaje', k, { z: 1.5, x: 0.5, y: 0.6 });
      pj('paco', t, 540, 1900, 330, { cara: 'feliz', mira: 0.2, izq: [-0.9, -1.0, 'puno'], der: [0.9, -1.0, 'puno'] });
      texto('⏱️', 800, 1100, 170, '#fff', 1);
      cartel(t, p('producto', 'minuto', 0.3), 'SE PONEN EN 1 MINUTO', 540, 560, 62, '#fff7d6', '#14141a', -0.03);
    }],
    // 11. PARA TESLA
    ['tesla', (t, k) => {
      fondo('calle', k, { z: 1.3, x: 0.55, y: 0.65 });
      pj('paco', t, 330, 1900, 400, { cara: 'chulo', mira: 0.5, der: [0.8, -1.25, 'indice'] });
      cartel(t, L.tesla.t0 + 0.05, 'HECHOS PARA TESLA', 640, 480, 62, '#ffe14d', '#14141a', -0.02);
      cartel(t, p('tesla', 'cualquier', 0.1), '✖ NO VALEN PARA CUALQUIER COCHE', 600, 680, 40, '#ffe2e2', '#5a0f0f', 0.03);
    }],
    // 12. remate
    ['remate', (t, k) => {
      fondo('calle', k, { z: 1.3, x: 0.55, y: 0.65 });
      brillos(t, 740, 1200, 230, 6);
      pj('paco', t, 760, 1850, 230, { cara: 'chulo', mira: -0.3, der: [0.9, -1.0, 'puno'] });
      pj('ramon', t, 300, 1850, 230, { cara: 'duda', mira: 0.6 });
      cartel(t, L.remate.t0 + 0.1, '✔ PIE FIRME', 760, 600, 58, '#e8ffe9', '#0f3a17', 0.04);
    }],
    // 13. enlace
    ['enlace', (t, k) => {
      fondo('garaje', k, { z: 1.8, x: 0.35, y: 0.6 });
      pj('ramon', t, 540, 2010, 410, { cara: t > L.enlace.t1 ? 'feliz' : 'duda', ladea: -0.06, izq: [-0.2, -0.4, 'puno'], der: [0.2, -0.4, 'puno'] });
    }],
  ],
});
