const { chromium } = require('C:/Users/mehdi/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const fs = require('node:fs');
const outputs = [
  ['dc.html','Mehdi_Hamerlaine_Dossier_Competences.pdf'],
  ['cv-en.html','Mehdi_Hamerlaine_Resume_EN.pdf'],
  ['dc-en.html','Mehdi_Hamerlaine_Skills_Portfolio_EN.pdf'],
];
(async () => {
  const browser = await chromium.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: true });
  const page = await browser.newPage({ viewport: { width: 1100, height: 1200 } });
  for (const [source, output] of outputs) {
    await page.goto('file:///C:/Users/mehdi/Documents/dev/DC-Mehdi/'+source);
    await page.emulateMedia({ media: 'print' });
    await page.evaluate(() => document.fonts.ready);
    const checks = await page.evaluate(() => [...document.querySelectorAll('main > .page')].map((p,i) => {
      const rect = p.getBoundingClientRect();
      const elements = [...p.children];
      const bottom = Math.max(...elements.map(c=>c.getBoundingClientRect().bottom));
      const clippedText = [];
      const walker = document.createTreeWalker(p,NodeFilter.SHOW_TEXT);
      while(walker.nextNode()) {
        const text = walker.currentNode;
        if (!text.textContent.trim()) continue;
        const range = document.createRange(); range.selectNodeContents(text);
        for (const r of range.getClientRects()) if(r.right > rect.right-12 || r.left<rect.left+12 || r.bottom>rect.bottom-12) clippedText.push(text.textContent.trim());
      }
      return { page:i+1, bottomMargin:Math.round(rect.bottom-bottom), clippedText };
    }));
    console.log(source, JSON.stringify(checks));
    if (checks.some(c=>c.bottomMargin<24||c.clippedText.length)) throw Error('Page overflow: '+source);
    if (!fs.existsSync('tmp/pdfs/'+output+'.before')) fs.copyFileSync(output,'tmp/pdfs/'+output+'.before');
    await page.pdf({ path: 'tmp/pdfs/'+output, preferCSSPageSize: true, printBackground: true, displayHeaderFooter: false });
  }
  await browser.close();
})();
