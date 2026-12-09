"""Convertit les onglets Réglages + Contenu d'un fichier de programmation Le Juste Chiffre en config JSON.

Usage : python3 tools/sheet_to_config_jc.py reglages.json contenu.json [endpoint] > config.json
Puis : python3 tools/build_jeu.py juste-chiffre config.json clients/<client>/<code>/index.html

Contenu : une ligne par question. « Bonne réponse » = un nombre (virgule ou point décimal).
« Marge 10 pts » / « Marge 5 pts » = écart accepté en plus ou en moins (vide = ±10 % / ±25 % de la réponse).
Colonnes par langue : « Question XX », « Unité XX » (facultative), « Explication XX ».
"""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sheet_to_config import code
from sheet_to_config_swipe import nbsp

KEYS = {'client': 'client', 'code opé': 'op', 'couleur principale': 'primary', 'couleur secondaire': 'secondary',
        'durée du chrono (secondes)': 'duration', 'nombre de questions par partie': 'perGame',
        'points si tout près': 'pointsPerGood', 'points si pas loin': 'pointsNear',
        "date d'ouverture": 'opens', 'date de fermeture': 'closes'}

def number(v):
    s = re.sub(r"[\s  ']", '', str(v)).replace(',', '.')
    if not s: return None
    n = float(s)
    return int(n) if n == int(n) else n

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
    num = lambda v, d: int(float(str(v).replace(',', '.'))) if v is not None and str(v).strip() else d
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
        try:
            v = number(g('bonne réponse'))
            t10, t5 = number(g('marge 10 pts')), number(g('marge 5 pts'))
        except ValueError:
            errors.append(f'ligne {n} : réponse ou marge qui n’est pas un nombre'); continue
        if v is None:
            errors.append(f'ligne {n} : bonne réponse vide'); continue
        it = {'v': v, 'src': g('source')}
        if t10 is not None: it['t10'] = t10
        if t5 is not None: it['t5'] = t5
        if t10 is not None and t5 is not None and t5 < t10: errors.append(f'ligne {n} : marge 5 pts plus petite que marge 10 pts')
        for lg, src in langs.items():
            q = g('question ' + src)
            if q:
                vals = [q, g('unité ' + src), g('explication ' + src)]
                it[lg] = [nbsp(x) for x in vals] if lg == 'fr' else vals
        items.append(it)
    cfg = {'client': r.get('client', ''), 'op': r.get('op', ''),
           'colors': {'primary': hexok(r.get('primary'), '#E9FF60'), 'secondary': hexok(r.get('secondary'), '#E1C19E')},
           'duration': max(60, min(180, num(r.get('duration'), 90))), 'perGame': num(r.get('perGame'), 0),
           'pointsPerGood': num(r.get('pointsPerGood'), 10), 'pointsNear': num(r.get('pointsNear'), 5),
           'opens': r.get('opens', ''), 'closes': r.get('closes', ''), 'endpoint': endpoint, 'theme': theme, 'items': items}
    return cfg, errors

if __name__ == '__main__':
    reg = json.load(open(sys.argv[1], encoding='utf-8'))
    con = json.load(open(sys.argv[2], encoding='utf-8'))
    cfg, errors = build(reg, con, sys.argv[3] if len(sys.argv) > 3 else '')
    for e in errors: print('ATTENTION', e, file=sys.stderr)
    print(f"{len(cfg['items'])} questions actives", file=sys.stderr)
    json.dump(cfg, sys.stdout, ensure_ascii=False, indent=1)
