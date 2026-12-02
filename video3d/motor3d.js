// Motor común de los episodios 3D 10-13: render de calidad (sombras suaves, MSAA x8, reflejos de entorno,
// tono neutro), muñecos con la camiseta nueva de Paco, cámara, rótulos, subtítulos, tarjeta final y marca.
// Cada episodio (ep10.js…) crea su decorado y sus planos con esta API. No lo usan los episodios 1-9.
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { Muneco } from './personaje.js';
import { marca } from './marca.js';

export const W = 1080, H = 1920;
export const FUENTE = '"Arial Black", "Segoe UI Black", Arial';
export const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
export const ease = (v) => { v = clamp(v); return v * v * (3 - 2 * v); };
export const salta = (v) => { v = clamp(v); const c = 1.9; return v <= 0 ? 0 : 1 + (c + 1) * (v - 1) ** 3 + c * (v - 1) ** 2; };
export const mix = (a, b, k) => a + (b - a) * k;
export const v3 = (a, b, k) => [mix(a[0], b[0], k), mix(a[1], b[1], k), mix(a[2], b[2], k)];

// Paco desde el episodio 10 (Vic, 02/12): camiseta ROJA con el símbolo de Tesla en NEGRO.
export function pacoNuevo() {
  const p = new Muneco({ cuerpo: 0xd3222c, gorro: 0xffc43d, logo: true });
  p.g.traverse((o) => { if (o.isMesh && o.material && o.material.map) o.material.color.setHex(0x0d0d10); });
  return p;
}
export const ramonSerie = () => new Muneco({ cuerpo: 0xf47b20, gorro: 0x33384a, bigote: true, ancho: 1.22 });

export async function crea({ cielo = [0x6aa6e8, 0xdfe9f5], exposicion = 1.0 } = {}) {
  const datos = await (await fetch('timeline.json')).json();
  const L = Object.fromEntries(datos.lineas.map((l) => [l.id, l]));
  const FPS = datos.fps;

  const gl = document.createElement('canvas');
  const render = new THREE.WebGLRenderer({ canvas: gl, antialias: true, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
  render.setPixelRatio(1);
  render.setSize(W, H, false);
  render.shadowMap.enabled = true;
  render.shadowMap.type = THREE.PCFSoftShadowMap;
  render.toneMapping = THREE.NeutralToneMapping;
  render.toneMappingExposure = exposicion;

  const escena = new THREE.Scene();
  const pm = new THREE.PMREMGenerator(render);
  escena.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture;
  escena.environmentIntensity = 0.55;
  const camara = new THREE.PerspectiveCamera(50, W / H, 0.1, 400);
  const destino = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, samples: 8 });
  const compo = new EffectComposer(render, destino);
  compo.addPass(new RenderPass(escena, camara));
  const brillo = new UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), 0.35, 0.4, 1.1);
  compo.addPass(brillo);
  compo.addPass(new OutputPass());

  const salida = document.getElementById('salida');
  const cx = salida.getContext('2d');

  // cielo degradado
  const cieloU = { arriba: { value: new THREE.Color(cielo[0]) }, abajo: { value: new THREE.Color(cielo[1]) } };
  const bola = new THREE.Mesh(new THREE.SphereGeometry(300, 32, 16), new THREE.ShaderMaterial({
    side: THREE.BackSide, depthWrite: false, uniforms: cieloU,
    vertexShader: 'varying vec3 p; void main(){p=position; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
    fragmentShader: 'uniform vec3 arriba; uniform vec3 abajo; varying vec3 p; void main(){float h=clamp(normalize(p).y*2.4,0.,1.); gl_FragColor=vec4(mix(abajo,arriba,pow(h,.75)),1.);\n#include <colorspace_fragment>\n}',
  }));
  escena.add(bola);

  // luces: cielo + sol con sombras suaves + relleno puntual + recorte
  const hemi = new THREE.HemisphereLight(0xdfe8ff, 0x4a4d5e, 1.2);
  const sol = new THREE.DirectionalLight(0xfff2e0, 2.2);
  sol.castShadow = true;
  sol.shadow.mapSize.set(4096, 4096);
  Object.assign(sol.shadow.camera, { left: -16, right: 16, top: 16, bottom: -16, near: 1, far: 90 });
  sol.shadow.bias = -0.0004;
  sol.shadow.normalBias = 0.035;
  sol.position.set(8, 16, 12);
  const relleno = new THREE.PointLight(0xffffff, 0, 14, 1.2);
  const contra = new THREE.DirectionalLight(0xbfd4ff, 0.0);
  contra.position.set(-6, 7, -10);
  escena.add(hemi, sol, sol.target, relleno, contra);

  const paco = pacoNuevo(), ramon = ramonSerie();
  escena.add(paco.g, ramon.g);
  const munecos = [paco, ramon];

  // ---------- utilidades de tiempo ----------
  const limpia = (w) => w.toLowerCase().replace(/[¿?¡!.,:;…]/g, '');
  const palabra = (id, trozo, n = 0) => {
    const c = L[id].palabras.filter((p) => limpia(p.w) === trozo);
    return (c[n] || c[0] || L[id].palabras[0]).t;
  };
  function habla(quien, t) {
    const voz = quien === ramon ? 'ramon' : quien === paco ? 'paco' : null;
    const l = datos.lineas.find((x) => x.voz === voz && t >= x.t0 && t <= x.t1);
    return l ? 0.55 + 0.45 * Math.abs(Math.sin(t * 22)) : 0;
  }
  function actor(m, t, { x, z, y = 0, ry = 0, pose = {}, cara = 'feliz', s = 1 }) {
    m.g.visible = true;
    m.g.position.set(x, y, z);
    m.g.rotation.set(0, ry, 0);
    m.g.scale.setScalar(s);
    m.pose(pose);
    m.cara(cara, habla(m, t));
  }
  function cam(k, de, a, miraDe, miraA = miraDe, fov = 50, fovA = fov) {
    const e = ease(k);
    camara.position.set(...v3(de, a, e));
    camara.fov = mix(fov, fovA, e);
    camara.lookAt(...v3(miraDe, miraA, e));
    camara.updateProjectionMatrix();
    camara.updateMatrixWorld();
  }

  // ---------- rótulos 2D ----------
  let extras = [];
  function texto(txt, x, y, tam, color = '#fff', escala = 1, ancho = 960, alinea = 'center') {
    if (escala <= 0) return;
    cx.save();
    cx.translate(x, y);
    cx.scale(escala, escala);
    cx.font = `900 ${tam}px ${FUENTE}`;
    cx.textAlign = alinea;
    cx.textBaseline = 'middle';
    cx.lineJoin = 'round';
    cx.lineWidth = tam * 0.24;
    cx.strokeStyle = '#08080c';
    cx.strokeText(txt, 0, 0, ancho);
    cx.fillStyle = color;
    cx.fillText(txt, 0, 0, ancho);
    cx.restore();
  }
  const rotulo = (t, desde, txt, y, tam, color, hasta = 1e9) => { if (t > desde && t < hasta) texto(txt, W / 2, y, tam, color, salta((t - desde) / 0.3)); };
  function panel(x, y, w, h, color = 'rgba(8,12,30,.88)', r = 38) {
    cx.fillStyle = color;
    cx.beginPath();
    cx.roundRect(x, y, w, h, r);
    cx.fill();
  }
  function proyecta(p) {
    const v = (p.isVector3 ? p.clone() : new THREE.Vector3(...p)).project(camara);
    return [(v.x * 0.5 + 0.5) * W, (-v.y * 0.5 + 0.5) * H];
  }
  function anillo(p, t, desde, radio = 90, color = '#ffe14d') {
    if (t < desde) return;
    const [x, y] = proyecta(p);
    const r = Math.max(1, radio * salta((t - desde) / 0.3) * (1 + 0.06 * Math.sin(t * 9)));
    cx.save();
    cx.beginPath();
    cx.arc(x, y, r, 0, Math.PI * 2);
    cx.strokeStyle = '#08080c';
    cx.lineWidth = 22;
    cx.stroke();
    cx.strokeStyle = color;
    cx.lineWidth = 13;
    cx.stroke();
    cx.restore();
  }
  function rayasComic(t, desde, dur = 0.6, color = 'rgba(255,255,255,.75)') {
    const d = t - desde;
    if (d < 0 || d > dur) return;
    cx.save();
    cx.translate(W / 2, H * 0.45);
    cx.strokeStyle = color;
    cx.lineWidth = 10;
    for (let i = 0; i < 26; i++) {
      const a = (i / 26) * Math.PI * 2 + i;
      const r0 = 520 + (i % 3) * 40 - d * 200, r1 = r0 + 160;
      cx.beginPath();
      cx.moveTo(Math.cos(a) * r0, Math.sin(a) * r0 * 1.6);
      cx.lineTo(Math.cos(a) * r1, Math.sin(a) * r1 * 1.6);
      cx.stroke();
    }
    cx.restore();
  }
  // onomatopeya con estallido de cómic
  function pum(t, desde, txt, x, y, tam = 100, color = '#ff5a3c', dur = 1.2) {
    const d = t - desde;
    if (d < 0 || d > dur) return;
    const s = salta(d / 0.2) * (1 - 0.15 * clamp((d - dur + 0.3) / 0.3));
    cx.save();
    cx.translate(x, y);
    cx.rotate(-0.08);
    cx.scale(s, s);
    cx.fillStyle = '#fff6c8';
    cx.strokeStyle = '#08080c';
    cx.lineWidth = 10;
    cx.beginPath();
    for (let i = 0; i < 24; i++) {
      const a = (i / 24) * Math.PI * 2, r = (i % 2 ? 0.66 : 1) * tam * 2.1;
      cx.lineTo(Math.cos(a) * r * 1.3, Math.sin(a) * r * 0.72);
    }
    cx.closePath();
    cx.fill();
    cx.stroke();
    cx.restore();
    texto(txt, x, y, tam, color, s, 900);
  }

  const trozos = [];
  for (const l of datos.lineas) {
    let g = [];
    l.palabras.forEach((p, i) => {
      g.push(p);
      const sig = l.palabras[i + 1];
      const largo = g.map((x) => x.w).join(' ').length;
      if (!sig || /[.,:;?!…]$/.test(p.w) || g.length === 3 || largo + sig.w.length + 1 > 16) {
        trozos.push({ t: g[0].t, fin: l.t1 + 0.12, voz: l.voz, txt: g.map((x) => x.w).join(' ').replace(/(?<![.])[.,:;]$/, '') });
        g = [];
      }
    });
  }
  trozos.forEach((c, i) => { if (trozos[i + 1]) c.fin = Math.min(c.fin, trozos[i + 1].t); });
  const COLOR_VOZ = { narra: '#ffffff', ramon: '#ffd08a', paco: '#a8f0ff' };
  function subtitulo(t) {
    const c = trozos.find((x) => t >= x.t - 0.03 && t < x.fin);
    if (c) texto(c.txt, W / 2, 1330, 94, COLOR_VOZ[c.voz] || '#fff', 0.82 + 0.18 * salta((t - c.t + 0.03) / 0.14), 930);
  }

  // ---------- tarjeta final ----------
  function tarjeta(t, { nombre, nombre2 = '', precio, fecha, modelos, modelos2 = '' }) {
    const d = t - datos.final;
    if (d < 0) return;
    const s = (k) => salta((d - k) / 0.32);
    cx.fillStyle = `rgba(5,8,22,${0.86 * clamp(d / 0.45)})`;
    cx.fillRect(0, 262, W, 1420);
    texto(nombre, W / 2, 400, 66, '#ffe14d', s(0), 980);
    if (nombre2) texto(nombre2, W / 2, 478, 66, '#ffe14d', s(0.04), 980);
    texto(precio, W / 2, 640, 150, '#ffffff', s(0.1) * (1 + 0.03 * Math.sin(d * 5)));
    texto(`en Amazon · precio del ${fecha}`, W / 2, 770, 46, '#cfe0ff', s(0.16));
    texto(modelos, W / 2, 880, 50, '#9ff3ff', s(0.22), 990);
    if (modelos2) texto(modelos2, W / 2, 945, 44, '#9ff3ff', s(0.24), 990);
    texto('Enlace en la descripción', W / 2, 1090, 62, '#ffffff', s(0.3));
    texto('chollesla.es', W / 2, 1250, 118, '#ff5a5f', s(0.36) * (1 + 0.035 * Math.sin(d * 5)));
    cx.save();
    cx.globalAlpha = clamp((d - 0.4) / 0.3);
    texto('En calidad de Afiliado de Amazon, obtengo ingresos', W / 2, 1420, 32, '#cfd6e8', 1, 1000);
    texto('por las compras adscritas que cumplen los requisitos.', W / 2, 1465, 32, '#cfd6e8', 1, 1000);
    texto('Chollesla no es una web oficial de Tesla.', W / 2, 1530, 28, '#9aa3b8', 1, 1000);
    cx.restore();
  }

  // ---------- planos ----------
  const PLANOS = [];
  const plano = (a, fn) => PLANOS.push({ a, fn });
  const golpes = []; // [tiempo, fuerza]

  function arranca({ reinicia = () => {}, despues = () => {}, bloom = 0.35 } = {}) {
    PLANOS.sort((a, b) => a.a - b.a);
    window.PLANOS = PLANOS.map((p) => p.a);
    window.DURACION = datos.dur;
    window.FPS = FPS;
    window.fotograma = (n) => {
      const t = n / FPS;
      let i = PLANOS.length - 1;
      while (i > 0 && t < PLANOS[i].a) i--;
      const p = PLANOS[i], fin = PLANOS[i + 1] ? PLANOS[i + 1].a : datos.dur;
      const k = clamp((t - p.a) / (fin - p.a));
      for (const m of munecos) { m.g.visible = false; m.g.scale.setScalar(1); }
      relleno.intensity = 0;
      contra.intensity = 0;
      extras = [];
      brillo.strength = bloom;
      reinicia(t);
      p.fn(t, k);
      if (i > 0) camara.fov *= 1 + 0.08 * (1 - ease((t - p.a) / 0.22)); // golpe de zoom en cada corte
      for (const [cuando, fuerza] of golpes) {
        const d = t - cuando;
        if (d > 0 && d < 0.4) {
          camara.position.x += Math.sin(t * 97) * fuerza * (1 - d / 0.4);
          camara.position.y += Math.cos(t * 83) * fuerza * (1 - d / 0.4);
        }
      }
      camara.updateProjectionMatrix();
      camara.updateMatrixWorld();
      despues(t);
      compo.render();
      cx.drawImage(gl, 0, 0);
      for (const f of extras) f();
      if (t < datos.final) subtitulo(t);
      marca(cx, FUENTE);
    };
    window.foto = (n, calidad = 0.93) => {
      window.fotograma(n);
      return salida.toDataURL('image/jpeg', calidad).slice(23);
    };
    window.LISTO = true;
  }

  return {
    THREE, datos, L, FPS, escena, camara, render, hemi, sol, relleno, contra, brillo, cieloU, paco, ramon, munecos,
    palabra, habla, actor, cam, texto, rotulo, panel, proyecta, anillo, rayasComic, pum, tarjeta, plano, golpes, arranca,
    extra: (f) => extras.push(f), cx,
  };
}
