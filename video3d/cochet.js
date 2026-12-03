// Coche normal y sencillo con el símbolo de Tesla (Vic, 02/12: nada de imitar el Model 3/Y). Desde el ep16.
import * as THREE from 'three';
import { cocheGenerico } from './decorado10.js';

function textura() {
  const c = document.createElement('canvas');
  c.width = c.height = 128;
  const x = c.getContext('2d');
  x.fillStyle = '#e8e8ec';
  x.beginPath(); x.arc(64, 64, 62, 0, 7); x.fill();
  x.fillStyle = '#c8202b';
  x.beginPath(); x.moveTo(22, 46); x.quadraticCurveTo(64, 26, 106, 46); x.lineTo(98, 56); x.quadraticCurveTo(64, 42, 30, 56); x.closePath(); x.fill();
  x.beginPath(); x.moveTo(57, 50); x.lineTo(71, 50); x.lineTo(68, 108); x.lineTo(60, 108); x.closePath(); x.fill();
  x.beginPath(); x.moveTo(34, 38); x.quadraticCurveTo(64, 24, 94, 38); x.lineTo(90, 42); x.quadraticCurveTo(64, 31, 38, 42); x.closePath(); x.fill();
  const t = new THREE.CanvasTexture(x.canvas);
  t.colorSpace = THREE.SRGBColorSpace;
  return t;
}
export function cocheT(color) {
  const g = cocheGenerico(color);
  const mat = new THREE.MeshBasicMaterial({ map: textura(), transparent: true });
  const logo = (w, px, py, pz, ry) => {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(w, w), mat);
    m.position.set(px, py, pz);
    m.rotation.y = ry;
    g.add(m);
  };
  logo(0.62, 0, 1.12, 3.56, 0);          // morro
  logo(0.5, 0, 1.2, -3.56, Math.PI);     // trasera
  logo(0.46, 1.42, 1.25, 1.2, Math.PI / 2);   // puertas
  logo(0.46, -1.42, 1.25, 1.2, -Math.PI / 2);
  return g;
}
