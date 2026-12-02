from pathlib import Path
import re
import shutil

stack = 'Java 8 / 21, Spring, Spring Boot, Hibernate, Angular 17 / 21, TypeScript, RxJS, REST, SOAP, Kafka, GED, PostgreSQL, Keycloak, LDAP, Docker, Kubernetes, SonarQube, Jenkins, GitLab.'
fr_points = [
    "Conception et développement d'une nouvelle application Angular / Spring Boot pour moderniser les parcours métier.",
    "Intégration avec les services existants via des API REST et SOAP.",
    "Analyse du code et des flux métier pour préparer les évolutions de l'application de tarification.",
    "Adaptation des contrats d'échange avec le moteur de calcul et préparation de nouveaux soins, notamment dentaires.",
    "Mise en place de tests, diagnostic des échanges interapplicatifs et rédaction de documentation technique.",
]
en_points = [
    'Design and development of a new Angular / Spring Boot application to modernize business workflows.',
    'Integration with existing services through REST and SOAP APIs.',
    'Analysis of source code and business flows to prepare changes to the pricing application.',
    'Adaptation of data exchange contracts with the calculation engine to support additional treatments, including dental care.',
    'Test implementation, diagnosis of interapplication exchanges and technical documentation.',
]

def article(en, detailed):
    title = 'Fullstack Tech Lead - Java / Angular' if en else 'Tech Lead Fullstack Java / Angular'
    period = 'Sep. 2026 - Present · Fully remote' if en else "Sept. 2026 - Aujourd'hui · Full remote"
    context = ('Social insurance - Modernization of supplementary health insurance applications covering quotes, care authorization and billing workflows used by fund staff.' if en else
               'Protection sociale - Modernisation des applications de complémentaire santé, sur les parcours de devis, de prise en charge et de facturation utilisés par les agents de caisse.')
    functional = ''
    if detailed:
        heading = 'Functional context' if en else 'Contexte fonctionnel'
        text = ('Work on the applications supporting supplementary health insurance processes, from quotes to billing. The scope includes modernizing business workflows, analyzing the existing pricing application and adapting its exchanges with the calculation engine to support additional treatments, including dental care.' if en else
                "Intervention sur les applications de complémentaire santé utilisées par les agents de caisse, du devis à la facturation en passant par la prise en charge. Le périmètre couvre la modernisation des parcours métier, l'analyse de l'application de tarification existante et l'évolution de ses échanges avec le moteur de calcul pour préparer la prise en charge de nouveaux soins, notamment dentaires.")
        functional = f'          <div class="functional-context">\n            <h4>{heading}</h4>\n            <p>{text}</p>\n          </div>\n'
    bullets = '\n'.join(f'                <li>{point}</li>' for point in (en_points if en else fr_points))
    if detailed:
        lines = ([
            'Frontend: Angular 17 / 21, TypeScript, RxJS.',
            'Backend: Java 8 / 21, Spring, Spring Boot, Hibernate. Integration: REST, SOAP, Kafka.',
            'Data and documents: PostgreSQL, electronic document management (GED). Security: Keycloak, LDAP.',
            'CI/CD and Ops: Docker, Kubernetes, SonarQube, Jenkins, GitLab.',
        ] if en else [
            'Frontend : Angular 17 / 21, TypeScript, RxJS.',
            'Backend : Java 8 / 21, Spring, Spring Boot, Hibernate. Intégration : REST, SOAP, Kafka.',
            'Données et documents : PostgreSQL, GED. Sécurité : Keycloak, LDAP.',
            'CI/CD et Ops : Docker, Kubernetes, SonarQube, Jenkins, GitLab.',
        ])
    else:
        lines = [stack.replace('GED,', 'electronic document management (GED),') if en else stack]
    tech = '\n'.join(f'              <p>{line}</p>' for line in lines)
    return f'''        <article class="experience featured">
          <div class="experience-head">
            <div>
              <p class="company">iMSA</p>
              <h3>{title}</h3>
            </div>
            <p class="period">{period}</p>
          </div>
          <p class="context">{context}</p>
{functional}          <div class="experience-body">
            <div>
              <h4>{'Key contributions' if en else 'Contribution'}</h4>
              <ul>
{bullets}
              </ul>
            </div>
            <div>
              <h4>Stack</h4>
{tech}
            </div>
          </div>
        </article>'''

for name in ['dc.html', 'cv-en.html', 'dc-en.html']:
    p = Path(name)
    backup = Path('tmp/pdfs') / (name + '.before')
    if backup.exists():
        raise RuntimeError('Already updated: ' + name)
    shutil.copy2(p, backup)
    html = p.read_text(encoding='utf-8').replace('Angular 4-19', 'Angular 4-21')
    en = '-en' in name
    if name == 'cv-en.html':
        start = html.index('      <section class="page">')
        prefix = html[:start]
        articles = re.findall(r'        <article class="experience[\s\S]*?        </article>', html[start:])
        articles = [article(True, False)] + [a.replace('experience featured', 'experience') for a in articles]
        minor = re.search(r'        <section class="minor-missions">[\s\S]*?        </section>', html).group(0)
        pages = []
        for i in range(0, len(articles), 3):
            title = 'Detailed timeline' if i == 0 else 'Continued timeline'
            blocks = articles[i:i+3]
            if i + 3 >= len(articles):
                blocks.append(minor)
            pages.append('      <section class="page">\n        <header class="page-heading">\n          <p>Professional experience</p>\n          <h2>' + title + '</h2>\n        </header>\n\n' + '\n\n'.join(blocks) + '\n\n      </section>')
        html = prefix + '\n\n'.join(pages) + '\n    </main>\n  </body>\n</html>\n'
    else:
        # Preserve the formatting of existing detailed pages when their page numbers shift.
        count = [0]
        def mark_page(m):
            count[0] += 1
            cls = m.group(1)
            if count[0] in (2,4,5,6,7):
                cls += ' dc-detail-page'
            return '      <section class="' + cls + '">'
        html = re.sub(r'^      <section class="(page[^"]*)">', mark_page, html, flags=re.M)
        timeline_entry = ('            <li>\n              <time>2026 - Present</time>\n              <span>iMSA - Fullstack Tech Lead - Java / Angular</span>\n            </li>\n' if en else
                          '            <li>\n              <time>2026 - Actuel</time>\n              <span>iMSA - Tech Lead Fullstack Java / Angular</span>\n            </li>\n')
        html = html.replace('          <ol class="timeline">\n', '          <ol class="timeline">\n' + timeline_entry, 1)
        heading = 'Professional experience' if en else 'Expériences professionnelles'
        first = 'Detailed timeline' if en else 'Détail chronologique'
        continued = 'Continued timeline' if en else 'Suite chronologique'
        html = html.replace('<h2>'+first+'</h2>', '<h2>'+continued+'</h2>', 1)
        html = html.replace('experience featured', 'experience', 1)
        start = html.index('      <section class="page dc-detail-page">')
        new_page = f'      <section class="page dc-detail-page">\n        <header class="page-heading">\n          <p>{heading}</p>\n          <h2>{first}</h2>\n        </header>\n\n{article(en, True)}\n\n      </section>\n\n'
        html = html[:start] + new_page + html[start:]
    p.write_text(html, encoding='utf-8')

for name in ['styles.css', 'styles.scss']:
    p = Path(name)
    html = p.read_text(encoding='utf-8')
    pattern = r'  \.dc-export > \.page:nth-of-type\(2\)([^,\n{]+),\n  \.dc-export > \.page:nth-of-type\(4\)\1,\n  \.dc-export > \.page:nth-of-type\(5\)\1,\n  \.dc-export > \.page:nth-of-type\(6\)\1,\n  \.dc-export > \.page:nth-of-type\(7\)\1 \{'
    html, count = re.subn(pattern, r'  .dc-export > .dc-detail-page\1 {', html)
    assert count >= 1, (name, count)
    p.write_text(html, encoding='utf-8')

print('Updated three HTML documents and preserved detailed-page styling.')
