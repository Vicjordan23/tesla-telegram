// Prueba de las piezas nuevas de los episodios 10-13 (coches tipo Model 3 / Model Y y Paco con camiseta roja).
// Uso: node render.js <build>/prueba --escena prueba10.js --fotos 0.5,1.5,2.5,3.5,4.5,5.5  (timeline.json de relleno)
import { crea } from './motor3d.js';
import { tesla } from './tesla.js';

const E = await crea({ cielo: [0x5d9be0, 0xe6eef7] });
const { THREE, escena } = E;
const suelo = new THREE.Mesh(new THREE.PlaneGeometry(80, 80).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ color: 0x7d8290, roughness: 0.9 }));
suelo.receiveShadow = true;
escena.add(suelo);
const m3 = tesla('m3', 0xc8202b);
const my = tesla('my', 0x2f62c9, { frunk: true, porton: true });
m3.g.position.set(-2.2, 0, 0);
my.g.position.set(2.2, 0, 0);
escena.add(m3.g, my.g);

const vistas = [
  [[-12, 3.2, 9], [0, 1.2, 0]],
  [[12, 3.0, -9], [0, 1.2, 0]],
  [[0, 2.2, 14], [0, 1.2, 0]],
  [[-14, 1.8, 0.5], [0, 1.2, 0]],
  [[4, 6, -9], [2.2, 1.2, -3]],
  [[3, 6.5, 8], [2.2, 1.2, 2.5]],
];
E.plano(0, (t) => {
  const i = Math.min(vistas.length - 1, Math.floor(t));
  const [de, a] = vistas[i];
  E.cam(0, de, de, a, a, 40);
  my.abreFrunk(i === 5 ? 1 : 0);
  my.abrePorton(i === 4 ? 1 : 0);
  E.actor(E.paco, t, { x: -2.2, z: 5.2, ry: 0.3, cara: 'feliz' });
  E.actor(E.ramon, t, { x: 2.4, z: 5.2, ry: -0.3, cara: 'chulo' });
});
E.arranca();
