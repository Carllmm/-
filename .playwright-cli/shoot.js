const { chromium } = require('playwright');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });
  await page.goto('http://127.0.0.1:8000/#/contact', { waitUntil: 'networkidle' });
  await page.waitForTimeout(1200);
  await page.screenshot({ path: 'C:/Users/Administrator/Documents/产品官网/_shots/contact_before.png', fullPage: true });
  const text = await page.evaluate(() => document.body.innerText);
  require('fs').writeFileSync('C:/Users/Administrator/Documents/产品官网/_shots/contact_before.txt', text);
  await browser.close();
  console.log('OK');
})();
