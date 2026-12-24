// Fotografía las páginas de chollesla.es que salen en los reels de dudas (dudas.json) y las deja en capturas/.
// Repetir cuando cambie el aspecto de la web:  node fabrica/dudas/capturar.js   (necesita playwright)
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const ANCHO = 430, ALTO = 344; // 1,25: lo que admite montar.py sin recortar

(async () => {
  const navegador = await chromium.launch();
  const contexto = await navegador.newContext({ viewport: { width: ANCHO, height: 900 }, deviceScaleFactor: 3 });
  await contexto.addCookies([{ name: "chollesla-no-medir", value: "1", url: "https://chollesla.es" }]); // no cuenta como visita
  const pagina = await contexto.newPage();
  await pagina.route(/google|\/api\//, (r) => r.abort());
  for (const { slug } of JSON.parse(fs.readFileSync(path.join(__dirname, "dudas.json"), "utf8"))) {
    const r = await pagina.goto(`https://chollesla.es/tu-tesla/${slug}`, { waitUntil: "load" });
    if (r.status() !== 200) throw new Error(`${slug}: ${r.status()}`);
    await pagina.waitForTimeout(800);
    const y = await pagina.evaluate(() => {
      for (const e of document.querySelectorAll("body *")) if (getComputedStyle(e).position === "fixed") e.style.display = "none";
      const arriba = (e) => Math.round(e.getBoundingClientRect().top + scrollY);
      const h2 = [...document.querySelectorAll("main h2")].map(arriba);
      return { cabecera: arriba(document.querySelector("header")), h1: arriba(document.querySelector("main h1")), h2 };
    });
    const desde = [y.h1 - 24, y.h2[0] - 16, Math.max(y.h2[1] - 16, y.h2[0] + 200), y.cabecera];
    for (const [k, top] of desde.entries())
      await pagina.screenshot({ path: path.join(__dirname, "capturas", `${slug}-${k + 1}.jpg`), type: "jpeg", quality: 82, fullPage: true, clip: { x: 0, y: top, width: ANCHO, height: ALTO } });
    console.log(slug, desde.join(" "));
  }
  await navegador.close();
})();
