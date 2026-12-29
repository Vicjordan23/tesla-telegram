// Uso: node captura.js <página de la web> <canal de Telegram> <carpeta>  ->  web.png y tg.png, como se ven en un móvil
const { chromium } = require('playwright');
const [pagina, canal, dir] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch();
  const c = await b.newContext({ viewport: { width: 412, height: 760 }, deviceScaleFactor: 2.1, isMobile: true, locale: 'es-ES', userAgent: 'Mozilla/5.0 (Linux; Android 14; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Mobile Safari/537.36' });
  await Promise.all([['web', pagina], ['tg', 'https://t.me/s/' + canal]].map(async ([n, url]) => {
    const p = await c.newPage();
    await p.goto(url, { timeout: 60000, waitUntil: 'domcontentloaded' });
    await p.addStyleTag({ content: '*{content-visibility:visible!important;animation:none!important;transition:none!important}.tgme_page_extra,.tgme_page_context_link_wrap,.tgme_page_additional,.tgme_head_right,.tgme_head_dl_button{display:none!important}[id*=cookie i],[class*=cookie i],[id*=cky i],[class*=cmplz i]{display:none!important}' });
    await p.evaluate(async () => { for (let y = 0; y < 4000; y += 400) { scrollTo(0, y); await new Promise(r => setTimeout(r, 200)); } scrollTo(0, 0); });
    await p.waitForTimeout(1500);
    const no = p.getByRole('button', { name: /^(rechazar|denegar|solo necesarias)/i }).first();
    if (await no.isVisible().catch(() => false)) await no.click().catch(() => {});
    await p.waitForTimeout(600);
    let y = 0;
    if (n === 'tg') y = await p.evaluate(() => {  // los últimos avisos con foto, sin los vídeos
      document.querySelectorAll('.tgme_widget_message_wrap').forEach(m => { if (!m.querySelector('.tgme_widget_message_photo_wrap')) m.remove(); });
      const m = [...document.querySelectorAll('.tgme_widget_message_wrap')].slice(-3)[0];
      document.querySelectorAll('.tgme_header,.tgme_footer').forEach(e => e.remove());
      return m ? m.getBoundingClientRect().top + scrollY : 0;
    });
    await p.waitForTimeout(500);
    const alto = await p.evaluate(() => document.documentElement.scrollHeight);
    await p.screenshot({ path: `${dir}/${n}.png`, fullPage: true, clip: { x: 0, y, width: 412, height: Math.min(alto - y, 2300) } });
  }));
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
