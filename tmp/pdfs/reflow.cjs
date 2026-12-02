const fs = require('node:fs');
const filename = 'cv.html';
const html = fs.readFileSync(filename, 'utf8');
const start = html.indexOf('      <section class="page">');
const prefix = html.slice(0, start);
const articles = [...html.slice(start).matchAll(/        <article class="experience[\s\S]*?        <\/article>/g)].map(m => m[0]);
const minor = html.match(/        <section class="minor-missions">[\s\S]*?        <\/section>/)[0];
if (articles.length !== 13) throw Error(`Unexpected article count: ${articles.length}`);
const pages = [];
for (let i = 0; i < articles.length; i += 3) {
  const title = i === 0 ? 'Détail chronologique' : 'Suite chronologique';
  const content = articles.slice(i, i + 3);
  if (i + 3 >= articles.length) content.push(minor);
  pages.push(`      <section class="page">\n        <header class="page-heading">\n          <p>Expériences professionnelles</p>\n          <h2>${title}</h2>\n        </header>\n\n${content.join('\n\n')}\n\n      </section>`);
}
fs.writeFileSync(filename, prefix + pages.join('\n\n') + '\n    </main>\n  </body>\n</html>\n');
