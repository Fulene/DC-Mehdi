from pathlib import Path
for name in ['styles.css', 'styles.scss']:
    p = Path(name)
    text = p.read_text(encoding='utf-8').replace('.dc-export > .dc-detail-page', '.dc-export > .page.dc-detail-page')
    text += '''
@media print {
  .dc-export > .page.dc-dense-page .experience {
    line-height: 1.4;
  }

  .dc-export > .page.dc-dense-page .experience li {
    margin-bottom: 4px;
  }
}
'''
    p.write_text(text, encoding='utf-8')
p = Path('dc.html')
text = p.read_text(encoding='utf-8')
count = [0]
def mark(m):
    count[0] += 1
    cls = m.group(1)
    if count[0] in (4,5):
        cls += ' dc-dense-page'
    return '      <section class="' + cls + '">'
text = __import__('re').sub(r'^      <section class="(page[^"]*)">', mark, text, flags=__import__('re').M)
p.write_text(text, encoding='utf-8')
