// Marca fija de la serie: logo y «chollesla.es» arriba a la izquierda en TODOS los fotogramas.
// Se llama siempre lo último de cada fotograma para que nada la tape.
const logo = new Image();
logo.src = 'logo.svg';
await logo.decode();

export const MARCA = { x: 32, y: 150, alto: 92 }; // zona reservada: x 32–470, y 150–242

export function marca(cx, fuente) {
  const { x, y, alto } = MARCA;
  const icono = alto - 16;
  cx.save();
  cx.textAlign = 'left';
  cx.textBaseline = 'middle';
  cx.font = `900 46px ${fuente}`;
  const ancho = icono + 22 + cx.measureText('chollesla.es').width + 30;
  cx.fillStyle = 'rgba(5,8,20,.62)';
  cx.beginPath();
  cx.roundRect(x, y, ancho, alto, alto / 2);
  cx.fill();
  cx.drawImage(logo, x + 8, y + 8, icono, icono);
  cx.fillStyle = '#fff';
  cx.fillText('chollesla.es', x + icono + 22, y + alto / 2 + 2);
  cx.restore();
}
