"""Convertit l'onglet Réglages d'un fichier de programmation Code secret en config JSON.

Usage : python3 tools/sheet_to_config_cs.py reglages.json [endpoint] > config.json
Puis : python3 tools/build_jeu.py code-secret config.json clients/<client>/<code>/index.html

Code secret n'a pas de contenu : les codes sont tirés au hasard (4 couleurs parmi 6, sans doublon, 8 essais).
On ne règle que l'opé, les couleurs de la page, le chrono, les points et les dates.
"""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sheet_to_config import code
from sheet_to_config_swipe import nbsp

KEYS = {'client': 'client', 'code opé': 'op', 'couleur principale': 'primary', 'couleur secondaire': 'secondary',
        'durée du chrono (secondes)': 'duration', 'points par code craqué': 'pointsPerGood',
        "date d'ouverture": 'opens', 'date de fermeture': 'closes'}

def build(reg, endpoint=''):
    r, theme = {}, {}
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
    return {'client': r.get('client', ''), 'op': r.get('op', ''),
            'colors': {'primary': hexok(r.get('primary'), '#E9FF60'), 'secondary': hexok(r.get('secondary'), '#E1C19E')},
            'duration': max(60, min(180, num(r.get('duration'), 120))),
            'pointsPerGood': num(r.get('pointsPerGood'), 10),
            'opens': r.get('opens', ''), 'closes': r.get('closes', ''), 'endpoint': endpoint, 'theme': theme, 'items': []}

if __name__ == '__main__':
    reg = json.load(open(sys.argv[1], encoding='utf-8'))
    json.dump(build(reg, sys.argv[2] if len(sys.argv) > 2 else ''), sys.stdout, ensure_ascii=False, indent=1)
