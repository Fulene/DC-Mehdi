const { chromium } = require('C:/Users/mehdi/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: true });
  const page = await browser.newPage({ viewport: { width: 1100, height: 1200 } });
  for (const file of ['dc.html','cv-en.html','dc-en.html']) {
    await page.goto('file:///C:/Users/mehdi/Documents/dev/DC-Mehdi/'+file);
    await page.emulateMedia({ media: 'print' });
    await page.evaluate(() => document.fonts.ready);
    console.log(file,JSON.stringify(await page.evaluate(() => [...document.querySelectorAll('main > .page')].map((p,i) => ({page:i+1, cls:p.className, children:[...p.children].map(c=>({name:c.querySelector('.company')?.textContent || c.className, height:Math.round(c.getBoundingClientRect().height), bottom:Math.round(c.getBoundingClientRect().bottom-p.getBoundingClientRect().top)}))}))),null,2));
  }
  await browser.close();
})();
