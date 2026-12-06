from pathlib import Path
from pypdf import PdfReader
from PIL import Image, ImageOps, ImageDraw

pairs = [
    ('CV-imsa.pdf', 'Mehdi_Hamerlaine_CV.pdf', 'location-cv-fr'),
    ('Mehdi_Hamerlaine_Dossier_Competences.pdf', 'Mehdi_Hamerlaine_Dossier_Competences.pdf', 'location-dc-fr'),
    ('Mehdi_Hamerlaine_Resume_EN.pdf', 'Mehdi_Hamerlaine_Resume_EN.pdf', 'location-cv-en'),
    ('Mehdi_Hamerlaine_Skills_Portfolio_EN.pdf', 'Mehdi_Hamerlaine_Skills_Portfolio_EN.pdf', 'location-dc-en'),
]
canvas = Image.new('RGB', (1700, 2450), '#d8dde2')
for i, (src, dst, prefix) in enumerate(pairs):
    old, new = PdfReader(dst), PdfReader('tmp/pdfs/' + src)
    assert len(old.pages) == len(new.pages)
    for index, (a, b) in enumerate(zip(old.pages, new.pages)):
        previous = a.extract_text().replace('32330, Gers', 'Île-de-France').replace('Gers, France', 'Île-de-France')
        assert ''.join(previous.split()) == ''.join(b.extract_text().split()), (dst, index + 1)
    full = ''.join(p.extract_text() for p in new.pages)
    assert 'Île-de-France' in full and 'Gers' not in full and '32330' not in full
    img = Image.open(next(Path('tmp/pdfs').glob(prefix + '-*.png')))
    canvas.paste(ImageOps.contain(img, (840, 1200)), ((i % 2) * 850, (i // 2) * 1225 + 20))
    ImageDraw.Draw(canvas).text(((i % 2) * 850 + 10, (i // 2) * 1225 + 3), prefix, fill='black')
    print(dst, len(new.pages), 'pages; address updated; remaining PDF text unchanged.')
canvas.save('tmp/pdfs/location-review.png')
