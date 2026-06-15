const { chromium } = require('C:/Users/Administrator/Documents/浜у搧瀹樼綉/frontend/node_modules/playwright-core');

(async () => {
  const browser = await chromium.launch({ headless: true });
  const ctx = await browser.newContext({
    viewport: { width: 1280, height: 800 },
    locale: 'zh-CN',
  });
  const page = await ctx.newPage();

  const responses = [];
  page.on('response', (r) => {
    const url = r.url();
    if (url.startsWith('http://127.0.0.1:8000/')) {
      const ct = r.headers()['content-type'] || '';
      responses.push({ url, status: r.status(), ct });
    }
  });

  await page.goto('http://127.0.0.1:8000/#/contact', { waitUntil: 'networkidle' });
  await page.waitForTimeout(1500);

  const data = await page.evaluate(() => ({
    title: document.title,
    htmlLang: document.documentElement.lang,
    charsetMeta: document.querySelector('meta[charset]')?.getAttribute('charset'),
    documentEncoding: document.characterSet,
    documentInputEncoding: document.inputEncoding,
    url: location.href,
    hash: location.hash,
    bodyTextSample: (document.body.innerText || '').slice(0, 800),
    h1s: [...document.querySelectorAll('h1')].map((h) => h.textContent.trim()),
    navLinks: [...document.querySelectorAll('nav a, header a')].slice(0, 6).map((a) => a.textContent.trim()),
    eyebrows: [...document.querySelectorAll('.eyebrow')].map((e) => e.textContent.trim()),
    infoLabels: [...document.querySelectorAll('.info-label')].map((e) => e.textContent.trim()),
    infoValues: [...document.querySelectorAll('.info-value')].map((e) => e.textContent.trim()),
  }));

  console.log('=== PAGE DATA ===');
  console.log(JSON.stringify(data, null, 2));

  console.log('\n=== RESPONSES ===');
  for (const r of responses) console.log(`${r.status}  ${r.ct.padEnd(40)}  ${r.url}`);

  await page.screenshot({ path: 'C:/Users/Administrator/Documents/产品官网/output/playwright/contact.png', fullPage: true });
  console.log('\nScreenshot saved.');

  await browser.close();
})().catch((e) => { console.error('FATAL:', e); process.exit(1); });