// Episodio 12 «Concierto de botellas»: divisores de frunk Spigen, pack de 2 (B0FVJW98P7). Aparcamiento del súper.
// Los dos coches son Model Y (el producto solo sirve en Model Y Juniper Premium y Performance 2025-2026).
// Uso: node render.js <build>/ep12 --escena ep12.js [--fotos planos | --salida video.mp4]
import { crea, clamp, ease, salta, mix } from './motor3d.js';
import { tesla } from './tesla.js';
import { supermercado, botella, cajaDulce, turron, calcetin, corcho, espuma, divisor, std, pieza } from './decorado10.js';

const E = await crea({ cielo: [0x7fb2ea, 0xf6e2cc], exposicion: 1.05 });
const { THREE, escena, L, palabra, actor, cam, rotulo, texto, proyecta, anillo, pum, rayasComic, plano, golpes, paco, ramon, sol, hemi } = E;
const V = (x, y, z) => new THREE.Vector3(x, y, z);

const super_ = supermercado();
escena.add(super_);
const isla = new THREE.Group();
isla.add(pieza(new THREE.CylinderGeometry(2.6, 2.7, 0.35, 40), std(0x9a9ca2, 0.8), 0, 0.17, 0), pieza(new THREE.CylinderGeometry(2.3, 2.3, 0.4, 40), std(0x4f9c58, 0.9), 0, 0.2, 0));
isla.position.set(0, 0, 17);
escena.add(isla);
const azul = tesla('my', 0x2f62c9, { frunk: true }), rojo = tesla('my', 0xc8202b, { frunk: true });
escena.add(azul.g, rojo.g);
const PA = [-3.3, 0, 0.5], PP = [3.3, 0, 0.5];
const F = azul.partes.frunk; // mismo hueco en los dos
const cy = F.centro.y, cz = F.centro.z;

// compra suelta de Ramón (hijos del coche azul)
const sueltos = {
  b1: botella(), b2: botella(0x3a1420, 0x8a1a2a), polv: cajaDulce(), tur: turron(), c1: calcetin(), c2: calcetin(0x3a6fc6),
};
for (const o of Object.values(sueltos)) azul.g.add(o);
// compra ordenada de Paco
const orden = { b1: botella(), b2: botella(0x3a1420, 0x8a1a2a), polv: cajaDulce(), tur: turron(), d1: divisor(F.largo * 0.9), d2: divisor(F.largo * 0.9) };
for (const o of Object.values(orden)) rojo.g.add(o);
orden.d1.position.set(-0.36, cy, cz);
orden.d2.position.set(0.36, cy, cz);
orden.d1.rotation.y = orden.d2.rotation.y = Math.PI / 2;
const tapon = corcho(), chorro = espuma(160);
azul.g.add(tapon, chorro);
chorro.position.set(0, cy + 0.3, cz);
const turronMano = turron();
escena.add(turronMano);

const coloca = (k, [x, y, z], ry = 0) => { k.g.position.set(x, y, z); k.g.rotation.set(0, ry, 0); };
const tumbada = (o, x, z, giro = 0, rumbo = 0) => { o.position.set(x, cy + 0.15, z); o.rotation.set(0, rumbo, Math.PI / 2 + giro); };
// colocación de lo suelto: baile = cuánto se menea (0 quieto), desliza = empujón por inercia (hacia el morro)
function ponSueltos(t, baile = 0, desliza = 0, calcetines = false) {
  const s = (f, a) => Math.sin(t * f + a) * baile;
  const dz = desliza * 0.55;
  tumbada(sueltos.b1, -0.45 + 0.25 * s(7, 0), cz - 0.25 + dz + 0.1 * s(5, 1), s(9, 0) * 0.2, 0.2 * s(4, 2));
  tumbada(sueltos.b2, 0.15 + 0.25 * s(6, 2), cz + 0.35 + dz + 0.1 * s(8, 3), s(8, 1) * 0.2, Math.PI / 2 + 0.3 * s(3, 1));
  sueltos.polv.position.set(0.55 + 0.15 * s(5, 4), cy + Math.abs(s(11, 2)) * 0.12, cz - 0.5 + dz);
  sueltos.polv.rotation.set(0.15 * s(7, 1), 0.4 * s(3, 0), 0.15 * s(6, 3));
  sueltos.tur.position.set(-0.6 + 0.1 * s(6, 5), cy + Math.abs(s(10, 1)) * 0.1, cz + 0.55 + dz);
  sueltos.tur.rotation.set(0, 0.6 + 0.3 * s(4, 2), 0);
  sueltos.c1.visible = sueltos.c2.visible = calcetines;
  sueltos.c1.position.set(-0.15, cy + 0.02, cz - 0.25 + dz);
  sueltos.c1.rotation.set(0, 0, Math.PI / 2);
  sueltos.c2.position.set(0.15, cy + 0.02, cz + 0.2 + dz);
  sueltos.c2.rotation.set(0, 1.2, Math.PI / 2);
}
// colocación ordenada: botellas en el hueco central, dulces a los lados (0..1 = cayendo a su sitio)
function ponOrden(botellas = 1, dulces = 1) {
  const cae = (k) => (1 - ease(k)) * 1.6;
  tumbada(orden.b1, -0.12, cz, 0, Math.PI / 2);
  tumbada(orden.b2, 0.12, cz, 0, Math.PI / 2);
  orden.b1.position.y += cae(botellas);
  orden.b2.position.y += cae(botellas);
  orden.b1.visible = orden.b2.visible = botellas > 0;
  orden.polv.position.set(-0.68, cy + cae(dulces), cz - 0.2);
  orden.polv.rotation.set(0, Math.PI / 2, 0);
  orden.tur.position.set(0.68, cy + cae(dulces), cz + 0.1);
  orden.tur.rotation.set(0, Math.PI / 2, 0);
  orden.polv.visible = orden.tur.visible = dulces > 0;
}
const enMano = (m, lado, obj, off = [0, 0, 0]) => {
  const p = m.brazos[lado].mano.getWorldPosition(new THREE.Vector3());
  obj.position.set(p.x + off[0], p.y + off[1], p.z + off[2]);
  obj.visible = true;
};
// notas musicales 2D que salen del frunk
function notas(p, t, desde, n = 6) {
  if (t < desde) return;
  const [x, y] = proyecta(p);
  for (let i = 0; i < n; i++) {
    const f = ((t - desde) * 0.8 + i / n) % 1;
    texto(i % 2 ? '♪' : '♫', x - 260 + i * 105 + Math.sin(t * 3 + i) * 30, y - 80 - f * 420, 70 + 20 * (i % 3), ['#ffe14d', '#9ff3ff', '#ff8ad8'][i % 3], 1 - f * 0.4);
  }
}
const frunkMundo = (k) => k.g.localToWorld(V(0, cy + 0.2, cz));
function vistaFrunk(k, coche, cerca = 1) {
  const p = coche.g.position;
  cam(k, [p.x + 0.8, mix(5.2, 4.3, cerca), p.z + mix(9.5, 7.2, cerca)], [p.x + 0.4, mix(5.0, 4.0, cerca), p.z + mix(9.0, 6.6, cerca)], [p.x, 0.9, p.z + 2.4], [p.x, 0.9, p.z + 2.5], 44);
}
function dia() {
  sol.position.set(-10, 14, 14);
  sol.target.position.set(0, 0, 1);
  sol.color.setHex(0xffe7c8);
  sol.intensity = 2.4;
  hemi.intensity = 1.1;
}

// ---------------------------------------------------------------- planos
plano(0, (t, k) => { // gancho: Ramón abre el frunk y suena el concierto de botellas
  dia();
  const abre = palabra('gancho', 'abre');
  azul.abreFrunk(ease((t - abre) / 0.6));
  ponSueltos(t, t > abre + 0.3 ? 1 : 0);
  cam(k, [-1.5, 3.4, 13], [-2.4, 3.8, 8.6], [-3.3, 1.3, 2], [-3.3, 1.0, 2.8], 46, 44);
  actor(ramon, t, { x: -4.6, z: 5.3, ry: 2.6, cara: t > palabra('gancho', 'concierto') ? 'sorpresa' : 'feliz', pose: { izq: [-0.6, 1.8, 0.5], der: [0.6, 1.8, 0.5], inclina: 0.15 } });
  E.extra(() => notas(frunkMundo(azul), t, palabra('gancho', 'concierto') - 0.1));
  rotulo(t, palabra('gancho', 'navidad') - 0.1, '🎄 COMPRA DE NAVIDAD', 400, 80, '#fff');
});

plano(L.grito.t0 - 0.05, (t, k) => { // grito
  dia();
  azul.abreFrunk(1);
  ponSueltos(t, 1);
  cam(k, [-3.0, 2.8, 10.2], [-3.1, 2.6, 9.6], [-3.6, 2.2, 5.5], [-3.6, 2.2, 5.5], 44);
  actor(ramon, t, { x: -3.6, z: 5.6, ry: 0.1, cara: 'enfado', pose: { izq: [-0.35, 2.55, 0.15], der: [0.35, 2.55, 0.15], ladea: Math.sin(t * 9) * 0.06 } });
  E.extra(() => rayasComic(t, L.grito.t0, 0.7));
  rotulo(t, palabra('grito', 'cava') - 0.1, '🍾 ¡MI CAVA!', 400, 96, '#ff5a5a');
});

plano(L.veras.t0 - 0.05, (t, k) => { // verás: una cueva donde todo baila
  dia();
  azul.abreFrunk(1);
  ponSueltos(t, 1.3);
  const p = azul.g.position;
  cam(k, [p.x + 0.2, 6.2, p.z + 4.4], [p.x + 0.1, 5.8, p.z + 4.0], [p.x, 0.8, p.z + 2.45], [p.x, 0.8, p.z + 2.45], 40);
  rotulo(t, palabra('veras', 'cueva') - 0.1, '🕳 UNA CUEVA…', 420, 90, '#ffc08a');
  rotulo(t, palabra('veras', 'baile') - 0.15, '↔ ¡TODO BAILA! ↕', 520, 76, '#ffe14d');
});

plano(L.plan.t0 - 0.05, (t, k) => { // plan: calcetines de lana
  dia();
  azul.abreFrunk(1);
  ponSueltos(t, 0, 0, t > palabra('plan', 'calcetines') - 0.1);
  vistaFrunk(k, azul, 1);
  actor(ramon, t, { x: -4.7, z: 4.9, ry: 2.4, cara: 'chulo', pose: { inclina: 0.35, izq: [-0.4, 1.3, 0.7], der: [0.4, 1.3 + 0.15 * Math.sin(t * 8), 0.7] } });
  rotulo(t, palabra('plan', 'calcetines') - 0.1, 'PLAN: CALCETINES 🧦', 400, 88, '#ffc08a');
  rotulo(t, palabra('plan', 'ingeniería') - 0.1, 'INGENIERÍA 🔧', 500, 66, '#fff');
});

plano(L.pulla.t0 - 0.05, (t, k) => { // pulla: ¿y la rotonda?
  dia();
  cam(k, [3.0, 2.7, 11.2], [3.2, 2.6, 10.4], [3.9, 2.1, 5.4], [3.9, 2.1, 5.4], 44);
  actor(paco, t, { x: 3.9, z: 5.6, ry: -0.35, cara: 'duda', pose: { izq: [-0.5, 1.2, 0.35], der: [0.7, 1.9, 0.0] } });
  rotulo(t, palabra('pulla', 'rotonda') - 0.1, '🔄 ¿LA ROTONDA?', 430, 96, '#9ff3ff');
});

plano(L.apuesta.t0 - 0.05, (t, k) => { // apuesta: los turrones
  dia();
  cam(k, [0, 2.9, 15.5], [0, 2.8, 14.5], [0, 2.0, 5.5], [0, 2.0, 5.5], 44);
  actor(ramon, t, { x: -1.5, z: 6.0, ry: 0.55, cara: 'chulo', pose: { izq: [-0.5, 1.0, 0.1], der: [0.6, 1.75, 0.7] } });
  actor(paco, t, { x: 1.5, z: 6.0, ry: -0.55, cara: 'feliz' });
  rotulo(t, palabra('apuesta', 'turrones') - 0.1, 'APUESTA: LOS TURRONES', 430, 84, '#ffe14d');
});

plano(L.raro.t0 - 0.05, (t, k) => { // raro: el coche azul da vueltas a la rotonda
  dia();
  rojo.g.visible = false;
  const a = -1.6 + k * 3.6;
  const R = 6.2;
  coloca(azul, [isla.position.x + Math.sin(a) * R, 0, isla.position.z + Math.cos(a) * R], a + Math.PI / 2);
  azul.g.rotateZ(-0.07);
  azul.gira(a * R / 0.64);
  cam(k, [0, 16, 34], [3, 15, 33], [0, 0.5, 17], [0, 0.5, 17], 52);
  rotulo(t, L.raro.t0 + 0.4, '🔄🔄🔄', 420, 110, '#fff');
});

plano(L.fallo.t0 - 0.05, (t, k) => { // fallo: el cava explota
  dia();
  rojo.g.visible = false;
  const abre = L.fallo.t0 + 0.05;
  azul.abreFrunk(ease((t - abre) / 0.35));
  ponSueltos(t, 0, 1);
  const f = clamp((t - abre - 0.1) / 1.6);
  chorro.pon(f);
  tapon.visible = true;
  tapon.position.set(0.2, cy + 0.4 + Math.max(0, 9 * f - 6 * f * f) * 1.2, cz - f * 1.5);
  tapon.rotation.set(t * 9, 0, t * 7);
  cam(k, [-2.0, 3.6, 11.5], [-2.4, 4.5, 12.5], [-3.3, 1.6, 3], [-3.3, 2.4, 3], 46, 50);
  actor(ramon, t, { x: -4.9, z: 5.4, ry: 2.6, cara: f > 0.15 ? 'cegado' : 'sorpresa', pose: { izq: [-0.6, 2.2, 0.2], der: [0.6, 2.2, 0.2], inclina: -0.2 } });
  pum(t, abre + 0.1, '¡POP!', 540, 640, 130, '#ff5a3c', 1.1);
  rotulo(t, palabra('fallo', 'polvorones') - 0.1, '🫧 POLVORONES CON ESPUMA', 1520, 60, '#fff');
});
golpes.push([L.fallo.t0 + 0.15, 0.16]);

plano(L.producto.t0 - 0.05, (t, k) => { // producto: los dos divisores de Paco
  dia();
  rojo.abreFrunk(1);
  ponOrden(1, 1);
  vistaFrunk(k, rojo, 0.6);
  actor(paco, t, { x: 5.4, z: 5.2, ry: -2.5, cara: 'chulo', pose: { izq: [-0.6, 1.1, 0.4], der: [0.6, 1.6, 0.6] } });
  E.extra(() => {
    anillo(rojo.g.localToWorld(V(-0.36, cy + 0.3, cz)), t, palabra('producto', 'divisores') - 0.1, 95);
    anillo(rojo.g.localToWorld(V(0.36, cy + 0.3, cz)), t, palabra('producto', 'divisores') + 0.1, 95);
  });
  rotulo(t, palabra('producto', 'divisores') - 0.1, '2 DIVISORES DE FRUNK', 400, 86, '#ffe14d');
  rotulo(t, palabra('producto', 'hueco') - 0.2, 'cada cosa en su hueco', 500, 60, '#fff');
});

plano(L.demo.t0 - 0.05, (t, k) => { // demo: botellas aquí, dulces allí, y a casa
  dia();
  const aqui = palabra('demo', 'aquí'), alli = palabra('demo', 'allí'), casa = palabra('demo', 'casa');
  rojo.abreFrunk(1); // el capó no se cierra: taparía la cámara cenital
  ponOrden(clamp((t - aqui + 0.35) / 0.35), clamp((t - alli + 0.35) / 0.35));
  const p = rojo.g.position;
  cam(k, [p.x + 0.2, 6.2, p.z + 4.4], [p.x + 0.1, 5.8, p.z + 4.0], [p.x, 0.8, p.z + 2.45], [p.x, 0.8, p.z + 2.45], 40);
  rotulo(t, aqui - 0.1, '🍾 AQUÍ', 400, 90, '#7dff9b');
  rotulo(t, alli - 0.1, '🍪 ALLÍ', 500, 90, '#7dff9b');
  rotulo(t, casa - 0.1, '🏠 ¡Y A CASA!', 1560, 80, '#fff');
});

plano(L.truco.t0 - 0.05, (t, k) => { // truco: frenazo → inercia; con divisores no chocan
  dia();
  azul.abreFrunk(1);
  rojo.abreFrunk(1);
  const frena = Math.max(0, Math.sin((t - L.truco.t0) * 2.2));
  ponSueltos(t, 0.3, frena);
  ponOrden(1, 1);
  azul.g.position.z = PA[2] - 0.12 * frena;
  rojo.g.position.z = PP[2] - 0.12 * frena;
  const a = palabra('truco', 'inercia') - 0.2, b = palabra('truco', 'espacio') - 0.2;
  const p = (t < b - 0.3 ? azul : rojo).g.position;
  cam(k, [p.x + 0.2, 6.2, p.z + 4.4], [p.x + 0.1, 5.8, p.z + 4.0], [p.x, 0.8, p.z + 2.45], [p.x, 0.8, p.z + 2.45], 40);
  E.extra(() => {
    if (t > palabra('truco', 'frena') - 0.1) {
      const [x, y] = proyecta(frunkMundo(azul));
      texto('⬇ ⬇', x, y + 170, 80, '#ff8a8a', salta((t - palabra('truco', 'frena') + 0.1) / 0.3));
    }
    if (t > a) { const [x, y] = proyecta(frunkMundo(azul)); texto('INERCIA', x, y - 230, 66, '#ff8a8a', salta((t - a) / 0.3)); }
    if (t > b) { const [x, y] = proyecta(frunkMundo(rojo)); texto('NO CHOCA ✅', x, y - 230, 66, '#7dff9b', salta((t - b) / 0.3)); }
  });
});

plano(L.remate.t0 - 0.05, (t, k) => { // remate: turrones de almendra
  dia();
  cam(k, [0, 2.8, 14.5], [0, 2.7, 13.5], [0, 2.0, 5.5], [0, 2.0, 5.5], 44);
  const da = ease((t - L.remate.t0 - 0.2) / 0.6);
  actor(ramon, t, { x: -1.3, z: 6.0, ry: 0.6, cara: 'triste', pose: { der: [0.45, 1.5, mix(0.1, 0.65, da)], izq: [-0.5, 1.0, 0.1] } });
  actor(paco, t, { x: 1.5, z: 6.0, ry: -0.6, cara: 'risa', pose: { izq: [-0.5, 1.4, 0.4] } });
  enMano(ramon, 1, turronMano, [0, 0.05, 0]);
  turronMano.rotation.set(0, 0.6, 0);
  rotulo(t, L.remate.t0 + 0.1, '🍫 TURRÓN DE ALMENDRA', 430, 84, '#ffe14d');
});

plano(L.enlace.t0 - 0.1, (t, k) => { // enlace + tarjeta
  dia();
  chorro.pon(1);
  azul.abreFrunk(1);
  ponSueltos(t, 0, 1);
  cam(k, [-3.0, 2.7, 10.4], [-3.1, 2.6, 9.6], [-3.6, 2.3, 5.5], [-3.6, 2.3, 5.5], 42);
  actor(ramon, t, { x: -3.6, z: 5.8, ry: 0.15, cara: t > L.enlace.t1 ? 'feliz' : 'triste', pose: { izq: [-0.25, 1.6, 0.4], der: [0.25, 1.6, 0.4], ladea: -0.06 } });
  rotulo(t, L.enlace.t0 + 0.4, '🤫', 430, 150, '#fff', E.datos.final);
  E.extra(() => E.tarjeta(t, { nombre: 'Divisores de frunk Spigen', nombre2: '(pack de 2)', precio: '31,99 €', fecha: '02/12', modelos: 'Model Y Juniper Premium y Performance', modelos2: '2025-2026 (no Standard)' }));
});

E.arranca({
  reinicia: (t) => {
    super_.pinta(t);
    azul.g.visible = rojo.g.visible = true;
    coloca(azul, PA);
    coloca(rojo, PP);
    azul.gira(0);
    rojo.gira(0);
    azul.abreFrunk(0);
    rojo.abreFrunk(0);
    ponSueltos(t, 0);
    ponOrden(1, 1);
    chorro.pon(0);
    tapon.visible = false;
    turronMano.visible = false;
  },
});
