from pathlib import Path
import re
from html.parser import HTMLParser
from pypdf import PdfReader
from PIL import Image, ImageDraw, ImageOps

class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.data = []
    def handle_data(self, data):
        self.data.append(data)

def plain(html):
    p = Text(); p.feed(html)
    return ''.join(p.data)

def norm(s):
    return re.sub(r'\s+', '', s).casefold()

def articles(html):
    return [x.replace('experience featured','experience') for x in re.findall(r'<article class="experience[\s\S]*?</article>', html)]

for source, pdf, count, prefix in [
    ('dc.html', 'Mehdi_Hamerlaine_Dossier_Competences.pdf', 13, 'dc-fr'),
    ('cv-en.html', 'Mehdi_Hamerlaine_Resume_EN.pdf', 5, 'cv-en'),
    ('dc-en.html', 'Mehdi_Hamerlaine_Skills_Portfolio_EN.pdf', 12, 'dc-en'),
]:
    original = Path('tmp/pdfs/'+source+'.before').read_text(encoding='utf-8')
    updated = Path(source).read_text(encoding='utf-8')
    old_articles, new_articles = articles(original), articles(updated)
    assert old_articles == new_articles[1:], f'Previous content changed: {source}'
    r = PdfReader('tmp/pdfs/'+pdf)
    assert len(r.pages) == count, (pdf,len(r.pages))
    text = norm(''.join(p.extract_text() for p in r.pages))
    for block in new_articles:
        for element in re.findall(r'<(?:p|h3|li)\b[^>]*>([\s\S]*?)</(?:p|h3|li)>', block):
            assert norm(plain(element)) in text, f'PDF text missing in {pdf}: {plain(element)}'
    first = r.pages[1].extract_text()
    assert 'iMSA'.upper() in first or 'iMSA' in first
    assert '2026' in first and ('Present' in first or "Aujourd'hui" in first)
    assert 'Angular 17 / 21' in first and 'Java 8 / 21' in first
    print(pdf, ':', count, 'pages; previous articles preserved; all article text present.')
    paths = sorted(Path('tmp/pdfs').glob(prefix+'-*.png'), key=lambda p:int(p.stem.rsplit('-',1)[1]))
    assert len(paths) == count
    for offset in range(0,len(paths),6):
        group = paths[offset:offset+6]
        contact = Image.new('RGB', (1440,1420),'#d8dde2')
        draw = ImageDraw.Draw(contact)
        for i,path in enumerate(group):
            contact.paste(ImageOps.contain(Image.open(path),(470,675)),((i%3)*480,(i//3)*710+25))
            draw.text(((i%3)*480+10,(i//3)*710+5),f'{prefix} - Page {offset+i+1}',fill='black')
        contact.save('tmp/pdfs/'+prefix+f'-contact{offset//6+1}.png')
