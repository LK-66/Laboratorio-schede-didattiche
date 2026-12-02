"""Aggiunge (o aggiorna) una dashboard esportata dal Laboratorio Schede al sito.

Uso:  python3 strumenti/aggiungi_dash.py percorso/dashboard.html ["Argomento"]
(Di solito si fa più comodamente dall'Area docente del sito.)
La dashboard finisce in <materia>/<titolo>.html e compare nella pagina iniziale.
Se esiste già una dashboard con lo stesso titolo e materia, viene sostituita (il link resta uguale).
"""
import json, re, sys, unicodedata, datetime, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
MARK = "DashRender.mount(document.getElementById('app'), "

def slug(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')[:60] or 'scheda'

def main(path, topic=''):
    html = pathlib.Path(path).read_text(encoding='utf8')
    i = html.find(MARK)
    if i < 0: sys.exit('Non sembra una dashboard esportata dal Laboratorio.')
    data, _ = json.JSONDecoder().raw_decode(html, i + len(MARK))
    subject = (data.get('subject') or 'Altro').strip() or 'Altro'
    folder, name = slug(subject), slug(data.get('title') or 'scheda') + '.html'
    # link per tornare alla pagina iniziale + icona per la schermata Home
    home = ('<a href="../" style="display:inline-block;margin:10px 12px 0;font:700 15px Nunito,system-ui,sans-serif;'
            'color:#2457A6;text-decoration:none">← Tutte le schede</a>')
    html = re.sub(r'<body>', '<body>' + home, html, count=1)
    html = html.replace('</head>', '<link rel="apple-touch-icon" href="../icon.png"><link rel="icon" href="../icon.png"></head>', 1)
    (ROOT / folder).mkdir(exist_ok=True)
    (ROOT / folder / name).write_text(html, encoding='utf8')
    lst_path = ROOT / 'contenuti.json'
    lst = json.loads(lst_path.read_text(encoding='utf8')) if lst_path.exists() else []
    old = next((d for d in lst if d['file'] == f'{folder}/{name}'), None)
    lst = [d for d in lst if d['file'] != f'{folder}/{name}']
    lst.append({
        'id': (old or {}).get('id') or datetime.datetime.now().strftime('%y%m%d%H%M%S'),
        'subject': (old or {}).get('subject') or subject, 'topic': (old or {}).get('topic') or topic or data.get('title', ''),
        'kind': 'dash', 'file': f'{folder}/{name}', 'title': data.get('title', ''), 'emoji': data.get('emoji', ''),
        'size': len(html.encode('utf8')), 'added': datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')})
    lst_path.write_text(json.dumps(lst, ensure_ascii=False, indent=1), encoding='utf8')
    print('OK:', f'{folder}/{name}')

if __name__ == '__main__':
    if len(sys.argv) < 2: sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else '')
