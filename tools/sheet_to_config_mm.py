"""Convertit les onglets Réglages + Contenu d'un fichier de programmation Mot mystère en config JSON.

Usage : python3 tools/sheet_to_config_mm.py reglages.json contenu.json [endpoint] > config.json
Puis : python3 tools/build_jeu.py mot-mystere config.json clients/<client>/<code>/index.html

Contenu : une ligne par mot. Colonnes par langue : « Mot XX », « Indice XX », « Explication XX » (facultative).
Le mot de chaque langue est indépendant (on ne traduit pas lettre à lettre). 4 à 8 lettres, alphabet latin :
les accents sont ignorés (É = E), pas d'espace, de chiffre ni de tiret. 6 essais par mot (fixe).
"""
import json, re, sys, os, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sheet_to_config import code
from sheet_to_config_swipe import nbsp

KEYS = {'client': 'client', 'code opé': 'op', 'couleur principale': 'primary', 'couleur secondaire': 'secondary',
        'durée du chrono (secondes)': 'duration', 'nombre de mots par partie': 'perGame',
        'points par mot trouvé': 'pointsPerGood',
        "date d'ouverture": 'opens', 'date de fermeture': 'closes'}

def plain(w):
    """Le mot tel que le joueur le tape : majuscules, sans accents."""
    w = w.upper().replace('Œ', 'OE').replace('Æ', 'AE').replace('ß', 'SS')
    return ''.join(c for c in unicodedata.normalize('NFD', w) if unicodedata.category(c) != 'Mn')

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
        m = re.fullmatch(r'mot\s+(.+)', h.lower())
        if m:
            c = code(m.group(1))
            if c: langs[c] = m.group(1)
            else: errors.append(f'colonne « {h} » : code langue inconnu, ignorée')
    items = []
    for n, row in enumerate(con[1:], start=2):
        row = list(row) + [''] * (len(head) - len(row))
        g = lambda name: str(row[col[name]]).strip() if name in col else ''
        if g('active').upper() == 'NON' or not any(g('mot ' + s) for s in langs.values()):
            continue
        it, bad = {'src': g('source')}, False
        for lg, src in langs.items():
            w = g('mot ' + src)
            if not w: continue
            if not re.fullmatch(r'[A-Z]{4,8}', plain(w)):
                errors.append(f'ligne {n} ({src}) : « {w} » doit faire 4 à 8 lettres, sans espace, chiffre ni tiret'); bad = True; break
            if not g('indice ' + src):
                errors.append(f'ligne {n} ({src}) : il manque l’indice'); bad = True; break
            vals = [w.upper(), g('indice ' + src), g('explication ' + src)]
            it[lg] = [vals[0]] + [nbsp(x) for x in vals[1:]] if lg == 'fr' else vals
        if not bad: items.append(it)
    cfg = {'client': r.get('client', ''), 'op': r.get('op', ''),
           'colors': {'primary': hexok(r.get('primary'), '#E9FF60'), 'secondary': hexok(r.get('secondary'), '#E1C19E')},
           'duration': max(60, min(180, num(r.get('duration'), 120))), 'perGame': num(r.get('perGame'), 0),
           'pointsPerGood': num(r.get('pointsPerGood'), 10),
           'opens': r.get('opens', ''), 'closes': r.get('closes', ''), 'endpoint': endpoint, 'theme': theme, 'items': items}
    return cfg, errors

if __name__ == '__main__':
    reg = json.load(open(sys.argv[1], encoding='utf-8'))
    con = json.load(open(sys.argv[2], encoding='utf-8'))
    cfg, errors = build(reg, con, sys.argv[3] if len(sys.argv) > 3 else '')
    for e in errors: print('ATTENTION', e, file=sys.stderr)
    print(f"{len(cfg['items'])} mots actifs", file=sys.stderr)
    json.dump(cfg, sys.stdout, ensure_ascii=False, indent=1)
