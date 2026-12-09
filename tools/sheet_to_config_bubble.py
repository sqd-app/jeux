"""Convertit les onglets Réglages + Contenu d'un fichier de programmation Bubble Rush en config JSON.

Usage : python3 tools/sheet_to_config_bubble.py reglages.json contenu.json [endpoint] > config.json
Puis : python3 tools/build_jeu.py bubble-rush config.json clients/<client>/<code>/index.html

Contenu : une ligne par bulle. « Type » = BON (à attraper) ou PIÈGE (à laisser filer).
Colonnes par langue : « Bulle XX » (30 caractères max) et « Explication XX ».
Réglages : « Thème XX » (accroche de l'accueil) et « Consigne XX » (affichée au-dessus des bulles).
"""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sheet_to_config import code
from sheet_to_config_swipe import nbsp

KEYS = {'client': 'client', 'code opé': 'op', 'couleur principale': 'primary', 'couleur secondaire': 'secondary',
        'durée du chrono (secondes)': 'duration', 'points par bonne bulle': 'pointsPerGood',
        'pénalité piège (secondes)': 'penalty', "date d'ouverture": 'opens', 'date de fermeture': 'closes'}

def build(reg, con, endpoint=''):
    r, theme, goal, errors = {}, {}, {}, []
    for row in reg[1:]:
        if not row: continue
        k = str(row[0]).strip().lower().replace('’', "'")
        v = str(row[1]).strip() if len(row) > 1 else ''
        m = re.fullmatch(r'(thème|consigne)\s+(.+)', k)
        if m:
            c = code(m.group(2))
            if c and v: (theme if m.group(1) == 'thème' else goal)[c] = nbsp(v) if c == 'fr' else v
        elif k in KEYS:
            r[KEYS[k]] = v
    hexok = lambda v, d: v if re.fullmatch(r'#[0-9A-Fa-f]{6}', v or '') else d
    num = lambda v, d: int(float(str(v).replace(',', '.'))) if v is not None and str(v).strip() else d
    head = [str(h).strip() for h in con[0]]
    col = {h.lower(): i for i, h in enumerate(head)}
    langs = {}
    for h in head:
        m = re.fullmatch(r'bulle\s+(.+)', h.lower())
        if m:
            c = code(m.group(1))
            if c: langs[c] = m.group(1)
            else: errors.append(f'colonne « {h} » : code langue inconnu, ignorée')
    items = []
    for n, row in enumerate(con[1:], start=2):
        row = list(row) + [''] * (len(head) - len(row))
        g = lambda name: str(row[col[name]]).strip() if name in col else ''
        if g('active').upper() == 'NON' or not any(g('bulle ' + s) for s in langs.values()):
            continue
        t = g('type').upper().replace('PIEGE', 'PIÈGE')
        if t not in ('BON', 'PIÈGE'):
            errors.append(f'ligne {n} : type « {t} » (attendu BON ou PIÈGE)'); continue
        it = {'g': 1 if t == 'BON' else 0, 'src': g('source')}
        for lg, src in langs.items():
            q = g('bulle ' + src)
            if q:
                e = g('explication ' + src)
                if lg == 'fr': q, e = nbsp(q), nbsp(e)
                if len(q) > 32: errors.append(f'ligne {n} : bulle {lg.upper()} trop longue ({len(q)} car.)')
                it[lg] = [q, e]
        items.append(it)
    if items and not any(i['g'] for i in items): errors.append('aucune bulle BON : rien à attraper')
    cfg = {'client': r.get('client', ''), 'op': r.get('op', ''),
           'colors': {'primary': hexok(r.get('primary'), '#E9FF60'), 'secondary': hexok(r.get('secondary'), '#E1C19E')},
           'duration': max(60, min(180, num(r.get('duration'), 60))), 'pointsPerGood': num(r.get('pointsPerGood'), 10),
           'penalty': max(0, min(10, num(r.get('penalty'), 3))), 'opens': r.get('opens', ''), 'closes': r.get('closes', ''),
           'endpoint': endpoint, 'theme': theme, 'goal': goal, 'items': items}
    return cfg, errors

if __name__ == '__main__':
    reg = json.load(open(sys.argv[1], encoding='utf-8'))
    con = json.load(open(sys.argv[2], encoding='utf-8'))
    cfg, errors = build(reg, con, sys.argv[3] if len(sys.argv) > 3 else '')
    for e in errors: print('ATTENTION', e, file=sys.stderr)
    print(f"{len(cfg['items'])} bulles actives", file=sys.stderr)
    json.dump(cfg, sys.stdout, ensure_ascii=False, indent=1)
