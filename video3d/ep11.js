// Episodio 11 «Los espaguetis del garaje»: soporte de pared Graft para cable Tipo 2 (B09KGW2J62). Garaje de noche.
// Uso: node render.js <build>/ep11 --escena ep11.js [--fotos planos | --salida video.mp4]
import { crea, clamp, ease, salta, mix, W } from './motor3d.js';
import { tesla } from './tesla.js';
import { garaje, tubo, conectorT2, std } from './decorado10.js';

const E = await crea({ cielo: [0x0b1230, 0x1d2a52], exposicion: 1.0 });
const { THREE, escena, L, palabra, actor, cam, rotulo, texto, panel, proyecta, anillo, pum, rayasComic, plano, golpes, paco, ramon, cx, sol, hemi } = E;
const V = (x, y, z) => new THREE.Vector3(x, y, z);

const gar = garaje();
escena.add(gar.g);
gar.cargR.position.x = -8.8;
const luces = [-5.6, 5.6].map((x) => { const l = new THREE.PointLight(0xfff1dc, 22, 22, 1.4); l.position.set(x, 6, 1); escena.add(l); return l; });
const azul = tesla('my', 0x2f62c9), rojo = tesla('m3', 0xc8202b);
escena.add(azul.g, rojo.g);
const PA = [-5.6, 0, 0.2], PP = [5.6, 0, 1.6];
const goma = std(0x16171b, 0.55);
const cableR = tubo(0.055, goma, 320), cableP = tubo(0.055, goma, 320);
escena.add(cableR, cableP);
const conR = conectorT2(), conP = conectorT2();
escena.add(conR, conP);

const coloca = (k, [x, y, z]) => { k.g.position.set(x, y, z); k.g.rotation.set(0, 0, 0); };
const enMano = (m, lado) => m.brazos[lado].mano.getWorldPosition(new THREE.Vector3());

// ---- cable de Ramón: tirado en el suelo y enrollado «como una manguera»
const SALR = V(-8.8, 1.9, -4.8), ROLLO = V(-7.6, 0, 1.0);
function espiral(c, r0, r1, vueltas, desde = 0, alto = 0.06) {
  const p = [];
  const n = Math.round(vueltas * 28);
  for (let i = 0; i <= n; i++) {
    const a = desde + (i / n) * vueltas * Math.PI * 2, r = mix(r0, r1, i / n);
    p.push(V(c.x + Math.cos(a) * r, alto + 0.012 * (i / n) * vueltas, c.z + Math.sin(a) * r));
  }
  return p;
}
function cableSuelo(cargando = true) {
  const pts = [SALR, V(-8.8, 0.5, -4.75), V(-8.6, 0.06, -4.0), V(-8.3, 0.06, -1.2), ...espiral(ROLLO, 0.95, 0.45, 2.6, Math.PI)];
  const fin = pts[pts.length - 1];
  if (cargando) {
    const port = azul.g.localToWorld(azul.puntos.carga.clone());
    pts.push(V(fin.x + 0.25, 0.06, fin.z - 0.8), V(port.x - 0.35, 0.5, port.z - 0.4), V(port.x - 0.25, port.y - 0.15, port.z));
    conR.position.set(port.x - 0.18, port.y, port.z);
    conR.rotation.set(0, Math.PI / 2, 0);
  } else {
    pts.push(V(fin.x + 0.4, 0.06, fin.z + 0.5), V(fin.x + 0.6, 0.1, fin.z + 0.75));
    conR.position.set(fin.x + 0.75, 0.16, fin.z + 0.9);
    conR.rotation.set(0, 0.6, 0);
  }
  cableR.pon(pts);
  cableR.visible = conR.visible = true;
}
// enganchado en la rueda trasera izquierda mientras el coche sale
function cableRueda(giro) {
  const r = azul.ruedas[2].getWorldPosition(new THREE.Vector3());
  const vueltas = clamp(giro / (Math.PI * 2), 0, 3.2);
  const pts = [SALR, V(-8.8, 0.5, -4.75), V(-8.6, 0.06, -4.0), V(r.x - 0.6, 0.06, mix(-1.2, r.z - 1.6, 0.8)), V(r.x - 0.3, 0.08, r.z - 0.7)];
  const n = Math.max(2, Math.round(vueltas * 30));
  for (let i = 0; i <= n; i++) {
    const a = -Math.PI / 2 - (i / n) * vueltas * Math.PI * 2 - giro * 0.2;
    pts.push(V(r.x - 0.3 - i * 0.004, r.y + Math.sin(a) * 0.68, r.z + Math.cos(a) * 0.68));
  }
  cableR.pon(pts);
  cableR.visible = true;
  conR.visible = false;
}

// ---- cable de Paco: colgado en el soporte con el conector en su funda
const SALP = V(3.0, 1.9, -4.8), GANCHO = V(4.6, 2.15, -4.7), FUNDA = V(5.5, 2.2, -4.62);
function vueltasColgadas(f) {
  const p = [];
  const n = Math.round(Math.max(0.02, f) * 3 * 30);
  for (let i = 0; i <= n; i++) {
    const a = (i / n) * f * 3 * Math.PI * 2;
    p.push(V(GANCHO.x + Math.sin(a) * 0.62, GANCHO.y - 0.66 + Math.cos(a) * 0.66, GANCHO.z + 0.05 + 0.05 * (i / n) * f * 3));
  }
  return p;
}
function cablePared(f = 1, mano = null) {
  const pts = [SALP, V(3.2, 1.2, -4.75), V(3.9, 1.0, -4.72), V(4.3, 1.9, -4.7), ...vueltasColgadas(f)];
  const ult = pts[pts.length - 1];
  if (mano) {
    pts.push(V(mix(ult.x, mano.x, 0.5), Math.min(ult.y, mano.y) - 0.5, mix(ult.z, mano.z, 0.5)), V(mano.x, mano.y - 0.25, mano.z + 0.1));
    conP.position.set(mano.x, mano.y, mano.z + 0.12);
    conP.rotation.set(-0.3, Math.PI, 0);
  } else {
    pts.push(V(5.2, 1.35, -4.45), V(5.5, 1.75, -4.3), V(FUNDA.x, FUNDA.y - 0.18, FUNDA.z + 0.42));
    conP.position.copy(FUNDA);
    conP.rotation.set(0, Math.PI, 0);
  }
  cableP.pon(pts);
  cableP.visible = conP.visible = true;
}

function noche() {
  sol.position.set(-2, 14, 6);
  sol.target.position.set(0, 0, -1);
  sol.color.setHex(0xfff3e2);
  sol.intensity = 1.5;
  hemi.intensity = 0.45;
  E.cieloU.arriba.value.setHex(0x0b1230);
  E.cieloU.abajo.value.setHex(0x1d2a52);
}
function manana() {
  noche();
  sol.intensity = 1.8;
  hemi.intensity = 0.8;
  E.cieloU.arriba.value.setHex(0x7fb0e8);
  E.cieloU.abajo.value.setHex(0xf4d9c0);
}
// etiqueta que sigue a un punto 3D
function etiqueta(p, txt, t, desde, color = '#ffe14d', tam = 54, dy = -90) {
  if (t < desde) return;
  const [x, y] = proyecta(p);
  const s = salta((t - desde) / 0.3);
  texto(txt, clamp(x, 220, W - 220), y + dy, tam, color, s, 440);
}

const tZ = palabra('gancho', 'zancadilla');

// ---------------------------------------------------------------- planos
plano(0, (t, k) => { // gancho: Ramón entra y tropieza con el cable
  noche();
  cableSuelo();
  cablePared(1);
  const lento = t > tZ ? tZ + (t - tZ) * 0.6 : t; // cámara lenta al caer
  const z = mix(-3.6, -0.1, clamp(lento / tZ));
  const cae = ease((lento - tZ) / 0.5);
  cam(k, [-8.4, 2.8, 10.5], [-8.3, 2.2, 7.5], [-8.2, 1.5, -1.0], [-8.2, 1.0, 0.6], 44, 42);
  actor(ramon, t, { x: -8.2, z, ry: 0, cara: cae > 0.1 ? 'sorpresa' : 'feliz', pose: cae > 0 ? { izq: [-0.7, 1.9, 0.3], der: [0.7, 1.9, 0.3], paso: 1.2 } : { paso: t * 9 } });
  ramon.g.rotateX(cae * 1.25);
  pum(t, tZ + 0.1, '¡PATAPLOF!', 540, 820, 100, '#ffb02e', 1.4);
});
golpes.push([tZ + 0.35, 0.15]);

plano(L.grito.t0 - 0.05, (t, k) => { // grito: en el suelo, liado con la «serpiente»
  noche();
  cableSuelo();
  cablePared(1);
  cam(k, [-7.0, 2.2, 5.4], [-7.2, 2.0, 4.8], [-8.0, 1.0, 1.0], [-8.0, 1.0, 1.0], 44);
  actor(ramon, t, { x: -8.0, z: 1.6, ry: 0.3, cara: 'enfado', pose: { agacha: 1, inclina: -0.25, izq: [-0.6, 1.5, 0.5], der: [0.7, 1.9 + 0.1 * Math.sin(t * 14), 0.3] } });
  ramon.g.position.y = -0.55;
  E.extra(() => rayasComic(t, L.grito.t0, 0.6));
  rotulo(t, palabra('grito', 'serpiente') - 0.1, '🐍 ¡LA SERPIENTE!', 430, 96, '#ff5a5a');
});

plano(L.veras.t0 - 0.05, (t, k) => { // verás: cable largo, pesa, en el suelo
  noche();
  cableSuelo();
  cablePared(1);
  cam(k, [-9.6, 5.9, 6.0], [-9.6, 6.0, 5.2], [-8.0, 0, -0.6], [-8.0, 0, -0.8], 52);
  E.extra(() => {
    etiqueta(V(-8.6, 0, -2.6), 'LARGO 📏', t, palabra('veras', 'largo') - 0.1);
    etiqueta(ROLLO, 'PESA 🏋', t, palabra('veras', 'pesa') - 0.1, '#ffc08a', 54, -70);
    etiqueta(V(-8.0, 0, 2.6), 'AL SUELO ⬇', t, palabra('veras', 'suelo') - 0.1, '#ff8a8a', 54, 80);
  });
});

plano(L.plan.t0 - 0.05, (t, k) => { // plan: lo enrolla como una manguera
  noche();
  cableSuelo(false);
  cablePared(1);
  cam(k, [-5.4, 2.8, 6.8], [-5.8, 2.6, 6.0], [-8.0, 1.5, 0.6], [-8.0, 1.5, 0.6], 44);
  const gira = t * 6;
  actor(ramon, t, { x: -8.2, z: 2.3, ry: 0.5, cara: 'chulo', pose: { inclina: 0.3, izq: [-0.4 + 0.2 * Math.cos(gira), 1.0 + 0.2 * Math.sin(gira), 0.6], der: [0.4 + 0.2 * Math.cos(gira), 1.0 + 0.2 * Math.sin(gira), 0.6] } });
  rotulo(t, palabra('plan', 'manguera') - 0.1, 'PLAN: «MANGUERA» 🌀', 420, 88, '#ffc08a');
  rotulo(t, palabra('plan', 'abuelos') - 0.2, 'COLGAR = DE ABUELOS 👴', 525, 64, '#fff');
});

plano(L.pulla.t0 - 0.05, (t, k) => { // pulla: Paco por encima del murete
  noche();
  cableSuelo(false);
  cablePared(1);
  cam(k, [-1.6, 2.7, 6.2], [-1.3, 2.6, 5.4], [1.0, 2.1, 0], [1.0, 2.1, 0], 44);
  actor(paco, t, { x: 1.0, z: 0.4, ry: -0.7, cara: 'duda', pose: { izq: [-0.5, 1.55, 0.35], der: [0.55, 1.0, 0.1] } });
  rotulo(t, palabra('pulla', 'pisar') - 0.1, '⚠ ¡LA RUEDA!', 430, 100, '#9ff3ff');
});

plano(L.apuesta.t0 - 0.05, (t, k) => { // apuesta: la cena
  noche();
  cableSuelo(false);
  cablePared(1);
  cam(k, [0, 2.9, 11.5], [0, 2.8, 10.5], [0, 2.0, 0], [0, 2.0, 0], 44);
  actor(ramon, t, { x: -1.5, z: 0.8, ry: 0.55, cara: 'chulo', pose: { izq: [-0.5, 1.0, 0.1], der: [0.6, 1.75, 0.7] } });
  actor(paco, t, { x: 1.5, z: 0.8, ry: -0.55, cara: 'feliz' });
  rotulo(t, palabra('apuesta', 'cena') - 0.1, 'APUESTA: LA CENA 🍝', 430, 92, '#ffe14d');
});

plano(L.raro.t0 - 0.05, (t, k) => { // raro: a la mañana siguiente, el coche arranca hacia el rollo
  manana();
  cableSuelo(false);
  cablePared(1);
  const z = PA[2] + 1.0 * ease(k);
  coloca(azul, [PA[0], 0, z]);
  azul.gira(z / 0.64);
  cam(k, [-9.6, 0.7, 4.8], [-9.4, 0.8, 4.2], [-6.9, 0.5, -1.2], [-6.9, 0.6, -0.8], 50);
  rotulo(t, L.raro.t0 + 0.1, 'A LA MAÑANA SIGUIENTE…', 430, 64, '#fff');
});

plano(L.fallo.t0 - 0.05, (t, k) => { // fallo: el coche sale arrastrando el cable enrollado en la rueda
  manana();
  cablePared(1);
  const z = PA[2] + 1.0 + 13 * ease(k * 0.95);
  coloca(azul, [PA[0], 0, z]);
  azul.gira(z / 0.64);
  cableRueda(Math.max(0, (z - 2.3) / 0.64));
  cam(k, [-10.4, 2.4, 8.5], [-12.5, 3.0, 17], [-6.6, 1.0, z - 2], [-6.6, 1.0, z - 2], 48);
  actor(ramon, t, { x: PA[0] - 1.65, y: -0.35, z: z - 0.6, ry: -Math.PI / 2 + 0.3, s: 0.85, cara: 'sorpresa', pose: { izq: [-0.6, 2.0, 0.2], der: [0.7, 2.1, 0.3] } });
  pum(t, L.fallo.t0 + 0.3, '¡RRRIIIC!', 560, 860, 90, '#ffb02e', 1.0);
});
golpes.push([L.fallo.t0 + 0.3, 0.12]);

plano(L.producto.t0 - 0.05, (t, k) => { // producto: Paco cuelga el cable y encaja el conector
  noche();
  azul.g.visible = false;
  cableR.visible = conR.visible = false;
  const pal = palabra('producto', 'conector');
  const f = clamp((t - L.producto.t0 - 0.4) / (pal - L.producto.t0 - 0.6));
  cam(k, [2.4, 3.0, 2.4], [2.6, 2.8, 1.8], [5.3, 1.7, -4.4], [5.3, 1.7, -4.4], 46);
  const coloco = t > pal + 0.4;
  actor(paco, t, { x: 6.2, z: -3.7, ry: -0.7, cara: coloco ? 'feliz' : 'chulo', pose: { izq: [-0.6, 1.7, 0.4], der: [0.5, 1.0, 0.1] } });
  cablePared(f, coloco ? null : enMano(paco, 0));
  E.extra(() => anillo(V(4.9, 1.7, -4.6), t, palabra('producto', 'soporte') - 0.1, 170));
  rotulo(t, palabra('producto', 'soporte') - 0.1, 'SOPORTE DE PARED', 400, 92, '#ffe14d');
  rotulo(t, palabra('producto', 'encajado') - 0.2, 'conector en su funda ✅', 505, 60, '#fff');
});

plano(L.demo.t0 - 0.05, (t, k) => { // demo: ni barro, ni tropiezos, ni pisotones
  noche();
  azul.g.visible = false;
  cableR.visible = conR.visible = false;
  cablePared(1);
  cam(k, [0.9, 3.1, 10.5], [1.1, 2.9, 9.4], [3.4, 1.6, -1.5], [3.4, 1.6, -1.5], 46);
  actor(paco, t, { x: 2.8, z: mix(5.5, 1.8, ease(k)), ry: 0.2, cara: 'feliz', pose: { paso: k < 1 ? t * 9 : 0, izq: [-0.6, 1.7, 0.3], der: [0.6, 1.7, 0.3] } });
  const ws = [['barro', '❌ BARRO'], ['tropiezos', '❌ TROPIEZOS'], ['pisotones', '❌ PISOTONES']];
  ws.forEach(([w, txt], i) => rotulo(t, palabra('demo', w) - 0.1, txt, 380 + i * 95, 76, '#7dff9b'));
});

plano(L.truco.t0 - 0.05, (t, k) => { // truco 1: el cable del suelo
  noche();
  azul.g.visible = false;
  cableSuelo(false);
  cablePared(1);
  cam(k, [-5.4, 3.4, 6.6], [-5.8, 3.1, 6.0], [-7.6, 0.4, 0.6], [-7.6, 0.4, 0.8], 48);
  E.extra(() => {
    const a = palabra('truco', 'pisa') - 0.1, b = palabra('truco', 'moja') - 0.1, c = palabra('truco', 'ensucia') - 0.1;
    etiqueta(ROLLO, 'SE PISA', t, a, '#ff8a8a', 66, -330);
    etiqueta(ROLLO, 'SE MOJA', t, b, '#ff8a8a', 66, -255);
    etiqueta(ROLLO, 'SE ENSUCIA', t, c, '#ff8a8a', 66, -180);
  });
});

plano(palabra('truco', 'arriba') - 0.35, (t, k) => { // truco 2: arriba y recogido
  noche();
  azul.g.visible = false;
  cableSuelo(false);
  cablePared(1);
  cam(k, [2.4, 3.0, 2.4], [2.7, 2.8, 1.6], [5.0, 1.7, -4.5], [5.0, 1.7, -4.5], 46);
  E.extra(() => {
    const d = palabra('truco', 'arriba') - 0.1;
    etiqueta(GANCHO, 'DURA MÁS ✅', t, d, '#7dff9b', 66, -230);
    etiqueta(GANCHO, 'SIN POLVO ✅', t, palabra('truco', 'polvo') - 0.3, '#7dff9b', 60, -155);
    anillo(V(4.9, 1.6, -4.6), t, d, 120, '#7dff9b');
  });
});

plano(L.remate.t0 - 0.05, (t, k) => { // remate: cena en el italiano
  noche();
  azul.g.visible = false;
  cableSuelo(false);
  cablePared(1);
  cam(k, [0, 2.8, 10.5], [0, 2.7, 9.6], [0, 2.0, 0], [0, 2.0, 0], 44);
  actor(ramon, t, { x: -1.4, z: 0.8, ry: 0.5, cara: 'triste', pose: { izq: [-0.4, 0.9, 0.2], der: [0.4, 0.9, 0.2] } });
  actor(paco, t, { x: 1.4, z: 0.8, ry: -0.5, cara: 'risa', pose: { izq: [-0.5, 1.5, 0.4] } });
  rotulo(t, L.remate.t0 + 0.1, '🍝 CENA EN EL ITALIANO', 430, 84, '#ffe14d');
});

plano(L.enlace.t0 - 0.1, (t, k) => { // enlace + tarjeta
  noche();
  azul.g.visible = false;
  cableSuelo(false);
  cablePared(1);
  cam(k, [-7.0, 2.6, 6.0], [-7.2, 2.5, 5.2], [-8.0, 2.2, 1.6], [-8.0, 2.2, 1.6], 42);
  actor(ramon, t, { x: -8.0, z: 2.0, ry: 0.25, cara: t > L.enlace.t1 ? 'feliz' : 'triste', pose: { izq: [-0.25, 1.6, 0.4], der: [0.25, 1.6, 0.4], ladea: -0.06 } });
  rotulo(t, L.enlace.t0 + 0.4, '🤫', 430, 150, '#fff', E.datos.final);
  E.extra(() => E.tarjeta(t, { nombre: 'Soporte de pared Graft', nombre2: 'para cable Tipo 2', precio: '22,95 €', fecha: '02/12', modelos: 'Cables con conector Tipo 2' }));
});

E.arranca({
  reinicia: (t) => {
    azul.g.visible = rojo.g.visible = true;
    coloca(azul, PA);
    coloca(rojo, PP);
    azul.gira(0);
    rojo.gira(0);
    for (const l of luces) l.intensity = 22;
  },
});
