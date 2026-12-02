const { chromium } = require('C:/Users/mehdi/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: true });
  const page = await browser.newPage({ viewport: { width: 1100, height: 1200 } });
  await page.goto('file:///C:/Users/mehdi/Documents/dev/DC-Mehdi/cv.html');
  await page.emulateMedia({ media: 'print' });
  await page.evaluate(() => document.fonts.ready);
  console.log(JSON.stringify(await page.evaluate(() => [...document.querySelectorAll('main > .page')].map((p,i) => ({page:i+1, height:p.clientHeight, children:[...p.children].map(c=>({name:c.querySelector('.company')?.textContent || c.tagName, height:c.getBoundingClientRect().height, bottom:c.getBoundingClientRect().bottom-p.getBoundingClientRect().top}))}))),null,2));
  await browser.close();
})();
