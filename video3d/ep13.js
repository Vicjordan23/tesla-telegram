// Episodio 13 «La maleta del cuñado»: protector de umbral de maletero Spigen (B0FBHD7RVT; sustituye al 3W del guion).
// Los dos coches son Model Y (el producto solo sirve en Model Y Juniper Premium y Performance 2025-2026, no Standard).
// Uso: node render.js <build>/ep13 --escena ep13.js [--fotos planos | --salida video.mp4]
import { crea, clamp, ease, salta, mix } from './motor3d.js';
import { tesla } from './tesla.js';
import { entradaCasa, maleta, rayaCara, protectorUmbral, chispas, particulas } from './decorado10.js';

const E = await crea({ cielo: [0x6f8fc8, 0xf3cfb0], exposicion: 1.05 });
const { THREE, escena, L, palabra, actor, cam, rotulo, texto, proyecta, anillo, pum, rayasComic, plano, golpes, paco, ramon, cx, sol, hemi } = E;
const V = (x, y, z) => new THREE.Vector3(x, y, z);

const casa = entradaCasa();
escena.add(casa);
const copos = particulas(400, [30, 14, 18], 0.06, 0xffffff, 0.45);
copos.position.set(0, 0, 4);
escena.add(copos);
const azul = tesla('my', 0x2f62c9, { porton: true }), rojo = tesla('my', 0xc8202b, { porton: true });
escena.add(azul.g, rojo.g);
// los coches dan la trasera a la cámara
const PA = [-3.4, 0, -1.2], PP = [3.4, 0, -1.2];
const U = azul.partes.umbral; // (0, 1.08, -3.72) local
const raya = rayaCara(1.2, 0.41); // sobre el umbral, donde roza la maleta
raya.position.set(0, U.y + 0.012, U.z + 0.02);
raya.rotation.set(-Math.PI / 2, 0, 0);
raya.scale.y = -1; // la cara se lee derecha desde detrás del coche
azul.g.add(raya);
const prot = protectorUmbral(1.9);
prot.position.set(0, U.y + 0.005, U.z - 0.05);
rojo.g.add(prot);
const mR = maleta(0x2f7fd1), mP = maleta(0xe0a030);
escena.add(mR, mP);

const coloca = (k, [x, y, z]) => { k.g.position.set(x, y, z); k.g.rotation.set(0, Math.PI, 0); };
const umbral = (k) => k.g.localToWorld(U.clone());
// maleta: f 0 = en el suelo detrás del coche, 0.5 = apoyada en el umbral, 1 = dentro del maletero
function cargaMaleta(m, coche, f) {
  const u = umbral(coche);
  m.visible = true;
  if (f < 0.5) {
    const a = ease(f / 0.5);
    m.position.set(u.x, mix(0, u.y + 0.02, a), mix(u.z + 2.2, u.z + 0.9, a));
    m.rotation.set(-a * Math.PI / 2, 0, 0); // se tumba hacia el coche
  } else {
    const a = ease((f - 0.5) / 0.5);
    m.position.set(u.x, u.y + 0.02, mix(u.z + 0.9, u.z - 1.2, a));
    m.rotation.set(-Math.PI / 2, 0, 0);
  }
}
const esquina = (m) => m.localToWorld(V(0, 0.05, 0.0));
function tarde() {
  sol.position.set(-12, 10, 14);
  sol.target.position.set(0, 0, 0);
  sol.color.setHex(0xffd2a8);
  sol.intensity = 2.3;
  hemi.intensity = 1.0;
}
function vistaUmbral(k, coche, de = [1.4, 2.6, 4.6], a = [1.1, 2.3, 4.0]) {
  const u = umbral(coche);
  cam(k, [u.x + de[0], de[1], u.z + de[2]], [u.x + a[0], a[1], u.z + a[2]], [u.x, 1.0, u.z], [u.x, 0.95, u.z], 42);
}

// ---------------------------------------------------------------- planos
plano(0, (t, k) => { // gancho: Ramón arrastra la maleta por el borde y se oye el rascazo
  tarde();
  azul.abrePorton(1);
  rojo.abrePorton(1);
  const ras = palabra('gancho', 'esto') + 0.25;
  const f = mix(0.5, 0.78, clamp((t - ras + 0.4) / 1.2));
  cargaMaleta(mR, azul, t < ras - 0.4 ? 0.5 * ease(t / (ras - 0.4)) : f);
  raya.material.opacity = clamp((t - ras) / 0.8) * 0.45;
  cam(k, [-0.4, 3.0, 9.0], [-1.6, 2.2, 6.2], [-3.4, 1.4, 2.2], [-3.4, 1.0, 2.6], 46, 42);
  actor(ramon, t, { x: -3.4, z: 5.0, ry: Math.PI, cara: t > ras ? 'sorpresa' : 'chulo', pose: { inclina: 0.35, izq: [-0.35, 1.3, 0.8], der: [0.35, 1.3, 0.8], paso: t < ras ? t * 7 : 0 } });
  if (t > ras && t < ras + 1.2) E.extra(() => { const [x, y] = proyecta(esquina(mR)); chispas(cx, x, y, t, 1.2); });
  pum(t, ras, '¡RIIIIIC!', 560, 820, 100, '#ffb02e', 1.2);
});
golpes.push([palabra('gancho', 'esto') + 0.25, 0.1]);

plano(L.grito.t0 - 0.05, (t, k) => { // grito
  tarde();
  azul.abrePorton(1);
  rojo.abrePorton(1);
  cargaMaleta(mR, azul, 0.78);
  raya.material.opacity = 0.45;
  cam(k, [-2.6, 2.8, 9.4], [-2.8, 2.6, 8.8], [-3.6, 2.2, 4.8], [-3.6, 2.2, 4.8], 44);
  actor(ramon, t, { x: -3.6, z: 5.0, ry: 0.1, cara: 'sorpresa', pose: { izq: [-0.35, 2.55, 0.15], der: [0.35, 2.55, 0.15], ladea: Math.sin(t * 9) * 0.05 } });
  E.extra(() => rayasComic(t, L.grito.t0, 0.7));
  rotulo(t, palabra('grito', 'rascazo') - 0.1, '😱 ¡RASCAZO!', 400, 100, '#ff5a5a');
});

plano(L.veras.t0 - 0.05, (t, k) => { // verás: el borde donde apoyas todo
  tarde();
  azul.abrePorton(1);
  rojo.abrePorton(1);
  raya.material.opacity = 0.45;
  vistaUmbral(k, azul, [2.4, 3.4, 6.4], [1.8, 3.0, 5.6]);
  E.extra(() => anillo(umbral(azul), t, L.veras.t0 + 0.3, 150));
  rotulo(t, palabra('veras', 'borde') - 0.1, 'EL BORDE DEL MALETERO', 400, 76, '#ffe14d');
  rotulo(t, palabra('veras', 'maletas') - 0.1, '🧳 MALETAS', 500, 70, '#fff');
  rotulo(t, palabra('veras', 'cajas') - 0.1, '📦 CAJAS', 590, 70, '#fff');
  rotulo(t, palabra('veras', 'árbol') - 0.1, '🎄 EL ÁRBOL…', 680, 70, '#fff');
});

plano(L.plan.t0 - 0.05, (t, k) => { // plan: una raya da carácter
  tarde();
  azul.abrePorton(1);
  rojo.abrePorton(1);
  raya.material.opacity = 0.45;
  cam(k, [-1.8, 2.8, 10.2], [-2.2, 2.6, 9.4], [-3.4, 2.0, 4.6], [-3.4, 2.0, 4.6], 44);
  actor(ramon, t, { x: -3.0, z: 5.2, ry: 0.35, cara: 'chulo', pose: { izq: [-0.15, 1.6, 0.35], der: [0.6, 1.0, 0.1], inclina: -0.08 } });
  rotulo(t, palabra('plan', 'carácter') - 0.1, 'UNA RAYA DA CARÁCTER 😎', 400, 76, '#ffc08a');
  rotulo(t, palabra('plan', 'valientes') - 0.1, '💪 DE VALIENTES', 500, 66, '#fff');
});

plano(L.pulla.t0 - 0.05, (t, k) => { // pulla: aún tiene el plástico de nuevo
  tarde();
  azul.abrePorton(1);
  rojo.abrePorton(1);
  cam(k, [2.6, 2.7, 10.2], [2.8, 2.6, 9.4], [3.6, 2.1, 4.8], [3.6, 2.1, 4.8], 44);
  actor(paco, t, { x: 3.8, z: 5.0, ry: -0.4, cara: 'duda', pose: { izq: [-0.5, 1.2, 0.35], der: [0.6, 1.05, 0.1] } });
  rotulo(t, palabra('pulla', 'plástico') - 0.1, '🆕 ¡RECIÉN ESTRENADO!', 430, 80, '#9ff3ff');
});

plano(L.apuesta.t0 - 0.05, (t, k) => { // apuesta: quién carga más rápido
  tarde();
  azul.abrePorton(1);
  rojo.abrePorton(1);
  cam(k, [0, 2.9, 14.5], [0, 2.8, 13.5], [0, 2.0, 5.0], [0, 2.0, 5.0], 44);
  actor(ramon, t, { x: -1.5, z: 5.6, ry: 0.55, cara: 'chulo', pose: { izq: [-0.5, 1.0, 0.1], der: [0.6, 1.75, 0.7] } });
  actor(paco, t, { x: 1.5, z: 5.6, ry: -0.55, cara: 'feliz' });
  rotulo(t, palabra('apuesta', 'rápido') - 0.1, 'APUESTA: ¿QUIÉN CARGA ANTES? ⏱', 430, 64, '#ffe14d');
});

plano(L.raro.t0 - 0.05, (t, k) => { // raro: la carrera de maletas
  tarde();
  azul.abrePorton(1);
  rojo.abrePorton(1);
  cargaMaleta(mR, azul, clamp(k * 1.2));
  cargaMaleta(mP, rojo, clamp(k * 1.1));
  cam(k, [0, 4.2, 15], [0, 3.8, 13.5], [0, 1.4, 1.5], [0, 1.4, 1.5], 46);
  actor(ramon, t, { x: -3.4, z: mix(5.4, 4.2, k), ry: Math.PI, cara: 'enfado', pose: { inclina: 0.3, izq: [-0.35, 1.5, 0.8], der: [0.35, 1.5, 0.8], paso: t * 14 } });
  actor(paco, t, { x: 3.4, z: mix(5.4, 4.4, k), ry: Math.PI, cara: 'feliz', pose: { inclina: 0.2, izq: [-0.35, 1.5, 0.8], der: [0.35, 1.5, 0.8], paso: t * 10 } });
  if (k > 0.3 && k < 0.85) E.extra(() => { const [x, y] = proyecta(umbral(azul)); chispas(cx, x, y, t, 0.8); });
  E.extra(() => texto('⏱ ' + (k * 3).toFixed(1) + ' s', 540, 470, 90, '#fff', 1));
});

plano(L.fallo.t0 - 0.05, (t, k) => { // fallo: la raya tiene forma de la cara de Ramón
  tarde();
  azul.abrePorton(1);
  rojo.g.visible = false;
  raya.material.opacity = 1;
  const u = umbral(azul);
  cam(k, [u.x + 0.9, 3.4, u.z + 2.9], [u.x + 0.7, 3.1, u.z + 2.5], [u.x, 1.05, u.z], [u.x, 1.05, u.z], 42);
  actor(ramon, t, { x: u.x + 2.1, z: u.z + 1.4, ry: -0.9, cara: 'sorpresa', pose: { izq: [-0.55, 2.0, 0.3], der: [0.6, 2.1, 0.3] } });
  E.extra(() => {
    const pr = azul.g.localToWorld(V(0.0, U.y, U.z));
    anillo(pr, t, palabra('fallo', 'cara') - 0.1, 140, '#ff5a5a');
    anillo(azul.g.localToWorld(V(0.36, U.y, U.z)), t, palabra('fallo', 'ruedecita') - 0.1, 70, '#ffe14d');
  });
  rotulo(t, palabra('fallo', 'cara') - 0.1, '¡ES MI CARA! 😱', 400, 96, '#ff5a5a');
});
golpes.push([L.fallo.t0 + 0.1, 0.12]);

plano(L.producto.t0 - 0.05, (t, k) => { // producto: el protector de Paco
  tarde();
  azul.abrePorton(1);
  rojo.abrePorton(1);
  vistaUmbral(k, rojo, [-1.6, 3.0, 5.0], [-1.3, 2.6, 4.3]);
  actor(paco, t, { x: PP[0] + 2.1, z: umbral(rojo).z + 1.4, ry: -0.9, cara: 'chulo', pose: { izq: [-0.6, 1.5, 0.5], der: [0.6, 1.0, 0.1] } });
  E.extra(() => anillo(umbral(rojo), t, palabra('producto', 'protector') - 0.1, 170));
  rotulo(t, palabra('producto', 'protector') - 0.1, 'PROTECTOR DE UMBRAL', 400, 84, '#ffe14d');
  rotulo(t, palabra('producto', 'pintura') - 0.2, 'roza el protector, no la pintura', 500, 52, '#fff');
});

plano(L.demo.t0 - 0.05, (t, k) => { // demo: apoyo, deslizo y cierro
  tarde();
  azul.g.visible = false;
  const ap = palabra('demo', 'apoyo'), de = palabra('demo', 'deslizo'), ci = palabra('demo', 'cierro');
  const f = t < de ? 0.5 * ease((t - L.demo.t0 + 0.05) / (ap - L.demo.t0 + 0.4)) : mix(0.5, 1, ease((t - de) / 0.5));
  cargaMaleta(mP, rojo, f);
  rojo.abrePorton(1 - ease((t - ci) / 0.5));
  vistaUmbral(k, rojo, [-2.0, 3.0, 6.2], [-1.6, 2.8, 5.6]);
  actor(paco, t, { x: PP[0] + 1.9, z: umbral(rojo).z + 1.6, ry: -2.3, cara: 'feliz', pose: { inclina: 0.2, izq: [-0.35, 1.4, 0.8], der: [0.35, 1.4, 0.8] } });
  rotulo(t, ap - 0.1, 'APOYO', 400, 84, '#7dff9b');
  rotulo(t, de - 0.1, 'DESLIZO', 495, 84, '#7dff9b');
  rotulo(t, ci - 0.1, 'CIERRO ✨', 590, 84, '#7dff9b');
});

plano(L.truco.t0 - 0.05, (t, k) => { // truco: todo el peso en una esquina pequeña
  tarde();
  azul.abrePorton(1);
  rojo.abrePorton(1);
  const pr = palabra('truco', 'protector');
  const coche = t < pr - 0.3 ? azul : rojo;
  cargaMaleta(mR, azul, 0.5);
  cargaMaleta(mP, rojo, 0.5);
  vistaUmbral(k, coche, [1.8, 2.4, 3.4], [1.5, 2.2, 3.0]);
  E.extra(() => {
    const e = proyecta(umbral(coche).add(V(0, 0.05, 0.4)));
    const a = palabra('truco', 'esquina') - 0.2;
    if (t > a && coche === azul) {
      texto('⬇ TODO EL PESO AQUÍ', 540, e[1] - 260, 62, '#ff8a8a', salta((t - a) / 0.3), 900);
      anillo(umbral(coche).add(V(0, 0.05, 0.4)), t, a, 90, '#ff5a5a');
    }
    if (coche === rojo) {
      texto('BLANDO Y DURADERO ✅', 540, e[1] - 260, 62, '#7dff9b', salta((t - pr + 0.3) / 0.3), 900);
      anillo(umbral(coche), t, pr - 0.3, 130, '#7dff9b');
    }
  });
});

plano(L.remate.t0 - 0.05, (t, k) => { // remate: Paco elige la música del viaje
  tarde();
  azul.abrePorton(1);
  rojo.abrePorton(0);
  cam(k, [0, 2.8, 13.5], [0, 2.7, 12.5], [0, 2.0, 5.0], [0, 2.0, 5.0], 44);
  actor(ramon, t, { x: -1.4, z: 5.6, ry: 0.5, cara: 'triste', pose: { izq: [-0.4, 0.9, 0.2], der: [0.4, 0.9, 0.2] } });
  actor(paco, t, { x: 1.5, z: 5.6, ry: -0.5, cara: 'risa', pose: { izq: [-0.6, 1.9 + 0.15 * Math.sin(t * 8), 0.3], der: [0.6, 1.9 + 0.15 * Math.sin(t * 8 + 2), 0.3] } });
  E.extra(() => {
    for (let i = 0; i < 4; i++) {
      const f = ((t - L.remate.t0) * 0.7 + i / 4) % 1;
      texto(i % 2 ? '♪' : '♫', 700 + i * 60 + Math.sin(t * 3 + i) * 30, 900 - f * 380, 80, ['#ffe14d', '#9ff3ff'][i % 2], 1 - f * 0.4);
    }
  });
  rotulo(t, palabra('remate', 'gané') - 0.1, '🏆 ¡GANÉ!', 400, 100, '#ffe14d');
  rotulo(t, palabra('remate', 'música') - 0.1, '🎵 PACO PONE LA MÚSICA', 500, 66, '#fff');
});

plano(L.enlace.t0 - 0.1, (t, k) => { // enlace + tarjeta
  tarde();
  azul.abrePorton(1);
  rojo.abrePorton(0);
  raya.material.opacity = 1;
  cam(k, [-2.6, 2.7, 9.4], [-2.8, 2.6, 8.6], [-3.6, 2.3, 4.8], [-3.6, 2.3, 4.8], 42);
  actor(ramon, t, { x: -3.6, z: 5.0, ry: 0.15, cara: t > L.enlace.t1 ? 'feliz' : 'triste', pose: { izq: [-0.25, 1.6, 0.4], der: [0.25, 1.6, 0.4], ladea: -0.06 } });
  rotulo(t, L.enlace.t0 + 0.4, '🤫', 430, 150, '#fff', E.datos.final);
  E.extra(() => E.tarjeta(t, { nombre: 'Protector de umbral', nombre2: 'de maletero Spigen', precio: '39,99 €', fecha: '02/12', modelos: 'Model Y Juniper Premium y Performance', modelos2: '2025-2026 (no Standard)' }));
});

E.arranca({
  reinicia: (t) => {
    casa.pinta(t);
    copos.pon(t);
    azul.g.visible = rojo.g.visible = true;
    coloca(azul, PA);
    coloca(rojo, PP);
    azul.abrePorton(0);
    rojo.abrePorton(0);
    raya.material.opacity = 0.45;
    mR.visible = mP.visible = false;
  },
});
