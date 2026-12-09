"""Convertit les onglets Réglages + Contenu d'un fichier de programmation Coup d'œil en config JSON.

Usage : python3 tools/sheet_to_config_co.py reglages.json contenu.json [endpoint] > config.json
Puis : python3 tools/build_jeu.py coup-d-oeil config.json clients/<client>/<code>/index.html
       et copier les images dans clients/<client>/<code>/img/

Contenu : une ligne par image. « Image » = nom du fichier (rangé dans img/ à côté de la page) ou adresse https.
Colonnes par langue : « Question XX », « Bonne réponse XX », « Fausse 1 XX », « Fausse 2 XX », « Fausse 3 XX »,
« Explication XX » (facultative, affichée dans le récap).
"""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sheet_to_config import code
from sheet_to_config_swipe import nbsp

KEYS = {'client': 'client', 'code opé': 'op', 'couleur principale': 'primary', 'couleur secondaire': 'secondary',
        'durée du chrono (secondes)': 'duration', "temps d'affichage de l'image (secondes)": 'look',
        'nombre de questions par partie': 'perGame', 'points par bonne réponse': 'pointsPerGood',
        "date d'ouverture": 'opens', 'date de fermeture': 'closes'}

def img_path(v):
    v = v.strip()
    if re.match(r'https://', v): return v
    if not v or '/' in v.strip('/') and not v.startswith('img/'): return ''
    return v if v.startswith('img/') else 'img/' + v

def build(reg, con, endpoint=''):
    r, theme, errors = {}, {}, []
    for row in reg[1:]:
        if not row: continue
        k = str(row[0]).strip().lower().replace('’', "'")
        v = str(row[1]).strip() if len(row) > 1 else ''
        m = re.fullmatch(r'thème\s+(.+)', k)
        if m:
            c = code(m.group(1))
            if c and v: theme[c] = nbsp(v) if c == 'fr' else v
        elif k in KEYS:
            r[KEYS[k]] = v
    hexok = lambda v, d: v if re.fullmatch(r'#[0-9A-Fa-f]{6}', v or '') else d
    num = lambda v, d: float(str(v).replace(',', '.')) if v is not None and str(v).strip() else d
    head = [str(h).strip() for h in con[0]]
    col = {h.lower(): i for i, h in enumerate(head)}
    langs = {}
    for h in head:
        m = re.fullmatch(r'question\s+(.+)', h.lower())
        if m:
            c = code(m.group(1))
            if c: langs[c] = m.group(1)
            else: errors.append(f'colonne « {h} » : code langue inconnu, ignorée')
    items = []
    for n, row in enumerate(con[1:], start=2):
        row = list(row) + [''] * (len(head) - len(row))
        g = lambda name: str(row[col[name]]).strip() if name in col else ''
        if g('active').upper() == 'NON' or not any(g('question ' + s) for s in langs.values()):
            continue
        img = img_path(g('image'))
        if not img:
            errors.append(f'ligne {n} : image manquante ou adresse non https'); continue
        it, bad = {'img': img, 'src': g('source')}, False
        for lg, src in langs.items():
            q = g('question ' + src)
            if not q: continue
            vals = [q, g('bonne réponse ' + src)] + [g(f'fausse {k} {src}') for k in (1, 2, 3)]
            if not all(vals):
                errors.append(f'ligne {n} ({src}) : il faut la question, la bonne réponse et 3 fausses'); bad = True; break
            if len(set(v.lower() for v in vals[1:])) < 4:
                errors.append(f'ligne {n} ({src}) : deux réponses identiques'); bad = True; break
            vals.append(g('explication ' + src))
            it[lg] = [nbsp(x) for x in vals] if lg == 'fr' else vals
        if not bad: items.append(it)
    cfg = {'client': r.get('client', ''), 'op': r.get('op', ''),
           'colors': {'primary': hexok(r.get('primary'), '#E9FF60'), 'secondary': hexok(r.get('secondary'), '#E1C19E')},
           'duration': int(max(60, min(180, num(r.get('duration'), 60)))), 'look': max(2, min(10, num(r.get('look'), 5))),
           'perGame': int(num(r.get('perGame'), 0)), 'pointsPerGood': int(num(r.get('pointsPerGood'), 10)),
           'opens': r.get('opens', ''), 'closes': r.get('closes', ''), 'endpoint': endpoint, 'theme': theme, 'items': items}
    if cfg['look'] == int(cfg['look']): cfg['look'] = int(cfg['look'])
    return cfg, errors

if __name__ == '__main__':
    reg = json.load(open(sys.argv[1], encoding='utf-8'))
    con = json.load(open(sys.argv[2], encoding='utf-8'))
    cfg, errors = build(reg, con, sys.argv[3] if len(sys.argv) > 3 else '')
    for e in errors: print('ATTENTION', e, file=sys.stderr)
    print(f"{len(cfg['items'])} images actives", file=sys.stderr)
    json.dump(cfg, sys.stdout, ensure_ascii=False, indent=1)
