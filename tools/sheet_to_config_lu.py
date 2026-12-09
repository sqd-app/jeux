"""Convertit les onglets Réglages + Contenu d'un fichier de programmation Line Up en config JSON.

Usage : python3 tools/sheet_to_config_lu.py reglages.json contenu.json [endpoint] > config.json
Puis : python3 tools/build_jeu.py line-up config.json clients/<client>/<code>/index.html

Contenu : une ligne par série, éléments écrits DANS LE BON ORDRE (le jeu les mélange).
Colonnes par langue : « Critère XX », « Élément 1 XX », « Valeur 1 XX » … « Élément 4 XX », « Valeur 4 XX »,
« Explication XX ». Valeur et explication sont facultatives. 3 à 5 éléments par série
(ajouter des colonnes « Élément 5 XX » / « Valeur 5 XX » pour aller jusqu'à 5).
Partie : 8 séries par défaut (« Nombre de séries par partie » vide = 8, 0 = toutes), chrono de 180 s en filet de sécurité.
"""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sheet_to_config import code
from sheet_to_config_swipe import nbsp

KEYS = {'client': 'client', 'code opé': 'op', 'couleur principale': 'primary', 'couleur secondaire': 'secondary',
        'durée du chrono (secondes)': 'duration', 'nombre de séries par partie': 'perGame',
        'points si tout est dans l\'ordre': 'pointsPerGood', 'points si deux éléments inversés': 'pointsNear',
        "date d'ouverture": 'opens', 'date de fermeture': 'closes'}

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
        m = re.fullmatch(r'critère\s+(.+)', h.lower())
        if m:
            c = code(m.group(1))
            if c: langs[c] = m.group(1)
            else: errors.append(f'colonne « {h} » : code langue inconnu, ignorée')
    items = []
    for n, row in enumerate(con[1:], start=2):
        row = list(row) + [''] * (len(head) - len(row))
        g = lambda name: str(row[col[name]]).strip() if name in col else ''
        if g('active').upper() == 'NON' or not any(g('critère ' + s) for s in langs.values()):
            continue
        it, sizes = {'src': g('source')}, set()
        for lg, src in langs.items():
            q = g('critère ' + src)
            if not q: continue
            vals = [q]
            for k in range(1, 6):
                e = g(f'élément {k} {src}')
                if e: vals += [e, g(f'valeur {k} {src}')]
            sizes.add((len(vals) - 1) // 2)
            vals.append(g('explication ' + src))
            it[lg] = [nbsp(x) for x in vals] if lg == 'fr' else vals
        if len(sizes) > 1:
            errors.append(f'ligne {n} : pas le même nombre d’éléments selon la langue'); continue
        if not sizes or min(sizes) < 3:
            errors.append(f'ligne {n} : il faut au moins 3 éléments'); continue
        items.append(it)
    cfg = {'client': r.get('client', ''), 'op': r.get('op', ''),
           'colors': {'primary': hexok(r.get('primary'), '#E9FF60'), 'secondary': hexok(r.get('secondary'), '#E1C19E')},
           'duration': max(60, min(180, num(r.get('duration'), 180))), 'perGame': num(r.get('perGame'), 8),
           'pointsPerGood': num(r.get('pointsPerGood'), 10), 'pointsNear': num(r.get('pointsNear'), 5),
           'opens': r.get('opens', ''), 'closes': r.get('closes', ''), 'endpoint': endpoint, 'theme': theme, 'items': items}
    return cfg, errors

if __name__ == '__main__':
    reg = json.load(open(sys.argv[1], encoding='utf-8'))
    con = json.load(open(sys.argv[2], encoding='utf-8'))
    cfg, errors = build(reg, con, sys.argv[3] if len(sys.argv) > 3 else '')
    for e in errors: print('ATTENTION', e, file=sys.stderr)
    print(f"{len(cfg['items'])} séries actives", file=sys.stderr)
    json.dump(cfg, sys.stdout, ensure_ascii=False, indent=1)
