import re
import subprocess
from pathlib import Path
from pypdf import PdfReader

old = subprocess.check_output(['git', 'show', 'HEAD:cv.html']).decode('utf-8')
updated = Path('cv.html').read_text(encoding='utf-8')
def articles(html):
    return [x.replace('experience featured', 'experience') for x in re.findall(r'<article class="experience[\s\S]*?</article>', html)]
a, b = articles(old), articles(updated)
assert len(a) == 12 and len(b) == 13
assert a == b[1:], 'Previous experience content changed'
print('All 12 previous experience blocks preserved verbatim.')
r = PdfReader('tmp/pdfs/CV-imsa.pdf')
assert len(r.pages) == 6
t = r.pages[1].extract_text()
assert t.index('Tech Lead Fullstack Java / Angular') < t.index('AIRBUS HELICOPTERS')
assert all(x in t for x in ['Sept. 2026', 'Full remote', 'Angular 17 / 21', 'Java 8 / 21', 'GED', 'LDAP', 'Kafka', 'SonarQube'])
print('Six PDF pages verified; current iMSA experience and technologies present.')
print('Text characters per page:', [len(p.extract_text()) for p in r.pages])
