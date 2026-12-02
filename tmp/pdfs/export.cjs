const { chromium } = require('C:/Users/mehdi/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: true });
  const page = await browser.newPage({ viewport: { width: 1100, height: 1200 } });
  await page.goto('file:///C:/Users/mehdi/Documents/dev/DC-Mehdi/cv.html');
  await page.emulateMedia({ media: 'print' });
  await page.evaluate(() => document.fonts.ready);
  const overflow = await page.evaluate(() => [...document.querySelectorAll('main > .page')].flatMap((p,i) => [...p.children].filter(c => c.getBoundingClientRect().bottom > p.getBoundingClientRect().bottom - 12).map(c => ({ page:i+1, element:c.className }))));
  if (overflow.length) throw Error(JSON.stringify(overflow));
  await page.pdf({ path: 'tmp/pdfs/CV-imsa.pdf', preferCSSPageSize: true, printBackground: true, displayHeaderFooter: false });
  console.log('PDF exported; all blocks fit within their pages.');
  await browser.close();
})();
