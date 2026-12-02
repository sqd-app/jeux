"""Convertit les onglets Réglages + Contenu d'un fichier de programmation Vrai ou Fake
en config JSON pour le moteur du jeu.

Usage : python3 sheet_to_config.py reglages.json contenu.json endpoint > config.json
(reglages.json / contenu.json = tableaux de valeurs lus dans le Sheet)
"""
import json, re, sys

KEYS = {
    'client': 'client', 'code opé': 'op', 'langues': 'langs', 'langue par défaut': 'defaultLang',
    'couleur principale': 'primary', 'couleur secondaire': 'secondary',
    'durée du chrono (secondes)': 'duration', 'points par bonne réponse': 'pointsPerGood',
    'points max': 'maxPoints', "date d'ouverture": 'opens', 'date de fermeture': 'closes',
    'une seule partie par personne': 'onePlay',
}

def build(reg, con, endpoint=''):
    r = {}
    for row in reg[1:]:
        k = KEYS.get(str(row[0]).strip().lower())
        if k: r[k] = str(row[1]).strip() if len(row) > 1 else ''
    langs = [x.strip().lower() for x in r.get('langs', 'fr').split(',') if x.strip()]
    hexok = lambda v, d: v if re.fullmatch(r'#[0-9A-Fa-f]{6}', v or '') else d
    num = lambda v, d: int(float(str(v).replace(',', '.'))) if str(v).strip() else d
    head = [str(h).strip() for h in con[0]]
    col = {h.lower(): i for i, h in enumerate(head)}
    items, errors = [], []
    for n, row in enumerate(con[1:], start=2):
        row = row + [''] * (len(head) - len(row))
        g = lambda name: str(row[col[name]]).strip() if name in col else ''
        if g('active').upper() == 'NON' or not g('affirmation fr') and not g('affirmation en'):
            continue
        rep = g('réponse').upper()
        if rep not in ('VRAI', 'FAKE'):
            errors.append(f'ligne {n} : réponse « {rep} » (attendu VRAI ou FAKE)'); continue
        it = {'a': 1 if rep == 'VRAI' else 0, 'src': g('source')}
        for lg in set(langs) | {'fr', 'en'}:
            q, e = g('affirmation ' + lg), g('explication ' + lg)
            if q: it[lg] = [q, e]
        items.append(it)
    cfg = {
        'client': r.get('client', ''), 'op': r.get('op', ''), 'langs': langs,
        'defaultLang': (r.get('defaultLang') or langs[0]).lower(),
        'colors': {'primary': hexok(r.get('primary'), '#E9FF60'), 'secondary': hexok(r.get('secondary'), '#E1C19E')},
        'duration': max(30, min(180, num(r.get('duration'), 60))),
        'pointsPerGood': num(r.get('pointsPerGood'), 10), 'maxPoints': num(r.get('maxPoints'), 100),
        'opens': r.get('opens', ''), 'closes': r.get('closes', ''),
        'onePlay': r.get('onePlay', 'OUI').upper() == 'OUI', 'endpoint': endpoint, 'items': items,
    }
    return cfg, errors

if __name__ == '__main__':
    reg = json.load(open(sys.argv[1], encoding='utf-8'))
    con = json.load(open(sys.argv[2], encoding='utf-8'))
    cfg, errors = build(reg, con, sys.argv[3] if len(sys.argv) > 3 else '')
    for e in errors: print('ATTENTION', e, file=sys.stderr)
    print(f"{len(cfg['items'])} affirmations actives", file=sys.stderr)
    json.dump(cfg, sys.stdout, ensure_ascii=False, indent=1)
