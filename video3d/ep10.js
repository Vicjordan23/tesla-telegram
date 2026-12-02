// Episodio 10 «La rueda del cuñado»: inflador digital AstroAI (B0C1YKQYQ9). Calle helada y gasolinera.
// Uso: node render.js <build>/ep10 --escena ep10.js [--fotos planos | --salida video.mp4]
import { crea, clamp, ease, salta, mix, W } from './motor3d.js';
import { tesla } from './tesla.js';
import { calleHelada, gasolinera, escarcha, inflador, tubo, std, pieza } from './decorado10.js';

const E = await crea({ cielo: [0x8fb6e6, 0xfbe3cc], exposicion: 1.05 });
const { THREE, escena, L, palabra, actor, cam, rotulo, texto, panel, anillo, pum, rayasComic, plano, golpes, paco, ramon, cx, sol, hemi } = E;

const calle = calleHelada();
const gas = gasolinera();
escena.add(calle, gas.g);
const azul = tesla('my', 0x2f62c9), rojo = tesla('m3', 0xc8202b);
escena.add(azul.g, rojo.g);
escarcha(azul);
escarcha(rojo);
const RA = [-5.5, 0, -3.6], RP = [5.5, 0, -3.6];
const pinchada = azul.ruedas[0]; // delantera, lado de la cámara
const inf = inflador();
escena.add(inf);
const manguera = tubo(0.03, std(0x15161a, 0.6), 60);
escena.add(manguera);
// taza de café del remate
const taza = new THREE.Group();
taza.add(pieza(new THREE.CylinderGeometry(0.13, 0.1, 0.26, 20), std(0xffffff, 0.4)), pieza(new THREE.CylinderGeometry(0.115, 0.115, 0.01, 20), std(0x7a4a2a, 0.3), 0, 0.12, 0));
taza.add(pieza(new THREE.TorusGeometry(0.07, 0.018, 8, 16), std(0xffffff, 0.4), 0.14, 0, 0));
escena.add(taza);

const coloca = (k, [x, y, z], ry = Math.PI / 2) => { k.g.position.set(x, y, z); k.g.rotation.set(0, ry, 0); };
const enMano = (m, lado, obj, off = [0, 0, 0]) => {
  const p = m.brazos[lado].mano.getWorldPosition(new THREE.Vector3());
  obj.position.set(p.x + off[0], p.y + off[1], p.z + off[2]);
  obj.visible = true;
};
const ruedaMundo = (k, i) => k.ruedas[i].getWorldPosition(new THREE.Vector3());
const tPinchazo = palabra('gancho', 'rueda') + 0.35;

function lugar(cual) {
  calle.visible = cual === 'calle';
  gas.g.visible = cual === 'gas';
  if (cual === 'calle') {
    sol.position.set(-12, 9, 14);
    sol.target.position.set(0, 0, -2);
    sol.color.setHex(0xffd9b0);
    sol.intensity = 2.5;
    hemi.intensity = 1.05;
  } else {
    sol.position.set(-4, 14, 16);
    sol.target.position.set(6, 0, 4);
    sol.color.setHex(0xfff0dc);
    sol.intensity = 2.2;
    hemi.intensity = 1.15;
  }
}
// aviso en la pantalla del coche
function avisoPresion(x, y, s, t, desde) {
  const k = salta((t - desde) / 0.3);
  if (k <= 0) return;
  cx.save();
  cx.translate(x, y);
  cx.scale(k * s, k * s);
  panel(-230, -150, 460, 300, 'rgba(10,12,18,.93)', 30);
  cx.strokeStyle = '#d6dbe6';
  cx.lineWidth = 6;
  cx.beginPath();
  cx.roundRect(-70, -110, 140, 220, 50);
  cx.stroke();
  const roja = Math.sin(t * 10) > -0.3;
  for (const [a, b, mala] of [[-95, -70, 1], [95, -70, 0], [-95, 70, 0], [95, 70, 0]]) {
    cx.fillStyle = mala ? (roja ? '#ff3b3b' : '#7a1a1a') : '#3ddc84';
    cx.beginPath();
    cx.roundRect(a - 18, b - 34, 36, 68, 10);
    cx.fill();
  }
  cx.restore();
  texto('⚠ 2,1 bar', x, y + 190 * k * s, 52 * s, '#ff5a5a', k);
}
function termometro(x, y, t, desde) {
  const k = salta((t - desde) / 0.3), f = ease((t - desde - 0.4) / 2.0);
  if (k <= 0) return;
  cx.save();
  cx.translate(x, y);
  cx.scale(k, k);
  panel(-120, -260, 240, 520, 'rgba(8,12,30,.88)', 40);
  cx.fillStyle = '#e8eef8';
  cx.beginPath();
  cx.roundRect(-22, -200, 44, 330, 22);
  cx.fill();
  cx.beginPath();
  cx.arc(0, 160, 46, 0, 7);
  cx.fill();
  const nivel = mix(-150, 60, f);
  cx.fillStyle = f > 0.5 ? '#4aa8ff' : '#ff5a3c';
  cx.fillRect(-12, nivel, 24, 170 - nivel);
  cx.beginPath();
  cx.arc(0, 160, 34, 0, 7);
  cx.fill();
  cx.restore();
  texto(f > 0.5 ? '-2 °C' : '15 °C', x, y - 300 * k, 60, f > 0.5 ? '#9fd4ff' : '#ffb08a', k);
}

// ---------------------------------------------------------------- planos
plano(0, (t, k) => { // gancho: calle helada, Ramón sale y la rueda se aplasta
  lugar('calle');
  coloca(azul, RA);
  coloca(rojo, RP);
  pinchada.desinfla(ease((t - tPinchazo) / 0.5));
  cam(k, [-1.5, 3.4, 13], [-3.2, 1.6, 4.6], [-3.5, 1.5, -2], [-3.2, 0.8, -2.4], 46, 42);
  const anda = clamp(t / 2.2);
  actor(ramon, t, { x: mix(-9, -6.2, ease(anda)), z: 0.4, ry: 0.5, cara: t > tPinchazo ? 'sorpresa' : 'feliz', pose: anda < 1 ? { paso: t * 9 } : { izq: [-0.6, 1.5, 0.2], der: [0.6, 1.5, 0.2] } });
  actor(paco, t, { x: 8.2, z: 0.6, ry: -0.5, cara: 'feliz' });
  pum(t, tPinchazo, 'PFFF…', 640, 980, 90, '#9fd4ff', 1.4);
  if (t > tPinchazo + 0.6) E.extra(() => avisoPresion(790, 640, 0.8, t, tPinchazo + 0.6));
});
golpes.push([tPinchazo, 0.12]);

plano(L.grito.t0 - 0.05, (t, k) => { // grito
  lugar('calle');
  coloca(azul, RA);
  coloca(rojo, RP);
  pinchada.desinfla(1);
  cam(k, [-5.2, 2.6, 5.6], [-5.4, 2.4, 5.0], [-5.8, 2.2, 0], [-5.8, 2.2, 0], 44);
  actor(ramon, t, { x: -5.8, z: 0.6, ry: 0.15, cara: 'enfado', pose: { izq: [-0.5, 1.0, 0.1], der: [0.7, 2.3 + 0.15 * Math.sin(t * 14), 0.3], ladea: Math.sin(t * 9) * 0.05 } });
  E.extra(() => rayasComic(t, L.grito.t0, 0.7));
  rotulo(t, palabra('grito', 'vecino') - 0.1, '¡EL VECINO! 😠', 430, 100, '#ff5a5a');
});

plano(L.veras.t0 - 0.05, (t, k) => { // verás: rueda blanda + termómetro
  lugar('calle');
  coloca(azul, RA);
  coloca(rojo, RP);
  pinchada.desinfla(1);
  const r = ruedaMundo(azul, 0);
  cam(k, [r.x + 1.6, 1.4, r.z + 4.2], [r.x + 0.8, 1.1, r.z + 3.4], [r.x, 0.6, r.z], [r.x, 0.5, r.z], 48);
  E.extra(() => termometro(830, 760, t, L.veras.t0 + 0.2));
  rotulo(t, palabra('veras', 'encoge') - 0.15, '❄ EL AIRE SE ENCOGE', 410, 82, '#9fd4ff');
  rotulo(t, palabra('veras', 'presión') - 0.1, 'PRESIÓN ⬇', 515, 90, '#ffe14d');
});

plano(L.plan.t0 - 0.05, (t, k) => { // plan: a la gasolinera
  lugar('calle');
  coloca(azul, RA);
  coloca(rojo, RP);
  pinchada.desinfla(1);
  cam(k, [-2.6, 2.6, 8], [-3.2, 2.5, 7], [-5.6, 1.9, -1], [-5.6, 1.9, -1], 46);
  actor(ramon, t, { x: -4.8, z: 0.8, ry: 0.35, cara: 'chulo', pose: { izq: [-0.5, 1.0, 0.1], der: [0.95, 1.9, -0.2], inclina: -0.06 } });
  rotulo(t, palabra('plan', 'gasolinera') - 0.1, 'PLAN: GASOLINERA ⛽', 420, 88, '#ffc08a');
  rotulo(t, palabra('plan', 'monedas') - 0.1, '🪙 compresor de monedas', 520, 56, '#fff');
});

plano(L.pulla.t0 - 0.05, (t, k) => { // pulla de Paco
  lugar('calle');
  coloca(azul, RA);
  coloca(rojo, RP);
  pinchada.desinfla(1);
  cam(k, [4.6, 2.6, 6.8], [4.9, 2.5, 6.0], [6.6, 2.0, 0], [6.6, 2.0, 0], 46);
  actor(paco, t, { x: 6.4, z: 0.9, ry: -0.35, cara: 'duda', pose: { izq: [-0.45, 1.2, 0.35], der: [0.6, 1.05, 0.1] } });
  rotulo(t, palabra('pulla', 'ocho') - 0.1, '📍 8 km', 430, 120, '#9ff3ff');
});

plano(L.apuesta.t0 - 0.05, (t, k) => { // apuesta
  lugar('calle');
  coloca(azul, RA);
  coloca(rojo, RP);
  pinchada.desinfla(1);
  cam(k, [0, 2.8, 14], [0, 2.7, 12.5], [0, 1.9, -1], [0, 1.9, -1], 44);
  actor(ramon, t, { x: -1.6, z: 0.6, ry: 0.55, cara: 'chulo', pose: { izq: [-0.5, 1.0, 0.1], der: [0.6, 1.75, 0.7] } });
  actor(paco, t, { x: 1.7, z: 0.6, ry: -0.55, cara: 'feliz' });
  rotulo(t, palabra('apuesta', 'café') - 0.1, 'APUESTA: UN CAFÉ ☕', 430, 92, '#ffe14d');
});

plano(L.raro.t0 - 0.05, (t, k) => { // raro: el coche azul llega a la gasolinera dando botes
  lugar('gas');
  const x = mix(-14, 3.5, ease(k * 1.05));
  coloca(azul, [x, Math.abs(Math.sin(t * 9)) * 0.06, 3.6]);
  azul.gira(x / 0.64);
  pinchada.desinfla(1);
  rojo.g.visible = false;
  cam(k, [-6, 3.2, 15], [0, 3.6, 15], [x, 1.4, 3], [x + 2, 1.4, 3], 46, 50);
  E.camara.rotateZ(0.06 * Math.sin(t * 2));
  pum(t, L.raro.t0 + 0.7, 'CLONC', 380, 1050, 70, '#ffe14d', 0.6);
  pum(t, L.raro.t0 + 1.5, 'CLONC', 700, 980, 70, '#ffe14d', 0.6);
});

plano(L.fallo.t0 - 0.05, (t, k) => { // fallo: fuera de servicio y la cola
  lugar('gas');
  rojo.g.visible = false;
  coloca(azul, [3.5, 0, 3.6]);
  azul.gira(3.5 / 0.64);
  pinchada.desinfla(1);
  const giro = ease((t - palabra('fallo', 'cola') + 0.3) / 0.6);
  cam(giro, [7.3, 1.9, 4.6], [4.0, 5.5, -5.0], [9, 1.5, 0.6], [10.5, 1.2, 20], 40, 42);
  actor(ramon, t, { x: 6.4, z: 3.0, ry: mix(0.9, 0.1, giro), cara: giro > 0.5 ? 'triste' : 'sorpresa', pose: { izq: [-0.7, 2.1, 0.2], der: [0.7, 2.1, 0.2] } });
  rotulo(t, palabra('fallo', 'cola') - 0.1, '🚗🚗🚗🚗🚗', 430, 100, '#fff');
});
golpes.push([L.fallo.t0 + 0.1, 0.1]);

plano(L.producto.t0 - 0.05, (t, k) => { // producto: Paco saca el inflador
  lugar('calle');
  coloca(azul, RA);
  azul.g.visible = false;
  coloca(rojo, RP);
  cam(k, [3.6, 2.5, 5.6], [3.9, 2.3, 4.8], [5.4, 1.9, 0], [5.4, 1.8, 0], 42);
  const sube = ease((t - palabra('producto', 'esto') + 0.1) / 0.5);
  actor(paco, t, { x: 5.0, z: 0.8, ry: -0.25, cara: 'chulo', pose: { izq: [-0.5, 1.0, 0.1], der: [0.42, mix(1.0, 1.75, sube), mix(0.1, 0.55, sube)] } });
  enMano(paco, 1, inf, [-0.02, -0.12, 0.05]);
  inf.rotation.set(0, -0.25, 0);
  inf.pon('2.9', '#7dffb2');
  E.extra(() => anillo(inf.position.clone().add(new THREE.Vector3(0, 0.22, 0)), t, palabra('producto', 'inflador') - 0.1, 120));
  rotulo(t, palabra('producto', 'inflador') - 0.1, 'INFLADOR DIGITAL', 400, 92, '#ffe14d');
  rotulo(t, palabra('producto', 'guantera') - 0.15, 'cabe en la guantera', 505, 60, '#fff');
});

plano(L.demo.t0 - 0.05, (t, k) => { // demo: hinchar hasta la presión de la pegatina y se para solo
  lugar('calle');
  coloca(azul, RA);
  azul.g.visible = false;
  coloca(rojo, RP);
  const r = ruedaMundo(rojo, 0);
  const val = [r.x + 0.25, 0.32, r.z + 0.26];
  inf.visible = true;
  inf.position.set(r.x - 0.6, 0, r.z + 0.9);
  inf.rotation.set(0, 0.5, 0);
  manguera.visible = true;
  manguera.pon([[inf.position.x + 0.08, 0.42, inf.position.z], [inf.position.x + 0.3, 0.5, inf.position.z - 0.1], [val[0] - 0.1, 0.25, val[2] + 0.25], val]);
  const fin = palabra('demo', 'solo');
  const f = clamp((t - L.demo.t0 - 0.3) / (fin - L.demo.t0 - 0.3));
  const parado = t > fin;
  inf.pon(parado ? (Math.sin(t * 12) > 0 ? '2.9' : 'OK') : (2.4 + 0.5 * f).toFixed(1), parado ? '#ffe14d' : '#7dffb2');
  cam(k, [r.x + 0.4, 3.2, r.z + 7.6], [r.x + 0.2, 2.8, r.z + 6.8], [r.x - 0.8, 0.5, r.z + 0.6], [r.x - 0.8, 0.45, r.z + 0.6], 44);
  actor(paco, t, { x: r.x - 1.6, z: r.z + 1.1, ry: 1.0, cara: parado ? 'feliz' : 'chulo', pose: { agacha: 0.8, inclina: 0.25, izq: [-0.4, 0.9, 0.5], der: [0.5, 0.9, 0.5] } });
  if (t > palabra('demo', 'pegatina') - 0.2 && t < fin - 0.2) E.extra(() => {
    const s = salta((t - palabra('demo', 'pegatina') + 0.2) / 0.3);
    cx.save();
    cx.translate(780, 560);
    cx.rotate(0.05);
    cx.scale(s, s);
    panel(-200, -110, 400, 220, 'rgba(8,12,30,.9)', 18);
    cx.restore();
    texto('PRESIÓN EN FRÍO', 780, 510, 36, '#cfe0ff', s);
    texto('2,9 bar', 780, 600, 86, '#ffe14d', s);
  });
  pum(t, fin, '¡CLIC!', 540, 820, 110, '#7dff9b', 1.0);
  E.extra(() => anillo(inf.position.clone().add(new THREE.Vector3(0, 0.28, 0)), t, fin - 0.05, 120, '#7dff9b'));
});

plano(L.truco.t0 - 0.05, (t, k) => { // truco: 10 grados menos ≈ una décima de bar
  lugar('calle');
  coloca(azul, RA);
  coloca(rojo, RP);
  pinchada.desinfla(0.3);
  cam(k, [9, 4.8, 13], [6, 3.6, 11.5], [4, 1.5, -2], [4.5, 1.5, -2.5], 46);
  actor(paco, t, { x: 6.8, z: 0.8, ry: -0.4, cara: 'feliz', pose: { der: [0.6, 1.0, 0.1], izq: [-0.55, 1.6, 0.4] } });
  enMano(paco, 0, inf, [0.02, -0.1, 0.05]);
  inf.pon('2.9');
  const a = palabra('truco', 'diez') - 0.15, b = palabra('truco', 'invierno') - 0.15;
  E.extra(() => {
    if (t > a) {
      const s = salta((t - a) / 0.3);
      cx.save();
      cx.globalAlpha = clamp((t - a) / 0.2);
      panel(110, 380, 860, 330, 'rgba(8,12,30,.88)', 40);
      cx.restore();
      texto('-10 °C', 300, 480, 92, '#9fd4ff', s);
      texto('≈', 540, 480, 92, '#fff', s);
      texto('-0,1 bar', 790, 480, 92, '#ffe14d', s);
      if (t > palabra('truco', 'décima') - 0.2) texto('(más o menos)', W / 2, 620, 52, '#cfd6e8', salta((t - palabra('truco', 'décima') + 0.2) / 0.3));
    }
  });
  rotulo(t, b, '❄ INVIERNO: MÍRALAS MÁS A MENUDO', 800, 60, '#ffffff');
});

plano(L.remate.t0 - 0.05, (t, k) => { // remate: café con leche
  lugar('calle');
  coloca(azul, RA);
  coloca(rojo, RP);
  pinchada.desinfla(1);
  cam(k, [0.2, 2.7, 11.5], [0.2, 2.6, 10.5], [0.2, 2.0, 0], [0.2, 2.0, 0], 44);
  const da = ease((t - L.remate.t0 - 0.2) / 0.6);
  actor(ramon, t, { x: -1.2, z: 0.6, ry: 0.6, cara: 'triste', pose: { der: [0.45, 1.5, mix(0.1, 0.65, da)], izq: [-0.5, 1.0, 0.1] } });
  actor(paco, t, { x: 1.6, z: 0.6, ry: -0.6, cara: 'risa', pose: { izq: [-0.5, 1.4, 0.4] } });
  enMano(ramon, 1, taza, [0, 0.12, 0]);
  rotulo(t, L.remate.t0 + 0.1, '☕ CAFÉ CON LECHE', 430, 92, '#ffe14d');
});

plano(L.enlace.t0 - 0.1, (t, k) => { // enlace + tarjeta
  lugar('calle');
  coloca(azul, RA);
  coloca(rojo, RP);
  pinchada.desinfla(1);
  cam(k, [-4.6, 2.7, 5.4], [-4.8, 2.6, 4.6], [-5.6, 2.3, 0], [-5.6, 2.3, 0], 42);
  actor(ramon, t, { x: -5.6, z: 0.6, ry: 0.2, cara: t > L.enlace.t1 ? 'feliz' : 'triste', pose: { izq: [-0.25, 1.6, 0.4], der: [0.25, 1.6, 0.4], ladea: -0.06 } });
  rotulo(t, L.enlace.t0 + 0.4, '🤫', 430, 150, '#fff', E.datos.final);
  E.extra(() => E.tarjeta(t, { nombre: 'Inflador digital AstroAI', precio: '25,99 €', fecha: '02/12', modelos: 'Cualquier coche con válvula estándar' }));
});

E.arranca({
  reinicia: (t) => {
    calle.pon(t);
    azul.g.visible = rojo.g.visible = true;
    azul.gira(0);
    rojo.gira(0);
    pinchada.desinfla(0);
    inf.visible = false;
    manguera.visible = false;
    taza.visible = false;
  },
});
