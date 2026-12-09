"""Convertit les onglets Réglages + Contenu d'un fichier de programmation Swipe Express en config JSON.

Usage : python3 tools/sheet_to_config_swipe.py reglages.json contenu.json [endpoint] > config.json
(reglages.json / contenu.json = tableaux de valeurs lus dans le Sheet, en-têtes compris)
Puis : python3 tools/build_jeu.py swipe-express config.json clients/<client>/<code>/index.html

Langues du contenu : une paire de colonnes « Carte XX » / « Explication XX » par langue, plus les lignes
« Thème XX », « Catégorie gauche XX » et « Catégorie droite XX » dans Réglages.
"""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sheet_to_config import code

KEYS = {'client': 'client', 'code opé': 'op', 'couleur principale': 'primary', 'couleur secondaire': 'secondary',
        'durée du chrono (secondes)': 'duration', 'nombre de cartes par partie': 'perGame',
        'points par bonne réponse': 'pointsPerGood', "date d'ouverture": 'opens', 'date de fermeture': 'closes'}

def nbsp(s):
    """Français : espace insécable avant ; : ! ? » et après «, pour éviter une ponctuation seule en début de ligne."""
    s = re.sub(r'\s+([;:!?»])', '\u00a0\\1', s)
    s = re.sub(r'«\s+', '«\u00a0', s)
    # chiffres : milliers, « ≈ », unités et « 24 h 37 » ne se coupent pas en fin de ligne
    s = re.sub(r'(?<=\d) (?=\d{3}(?!\d))', '\u00a0', s)
    s = re.sub(r'≈ ', '≈\u00a0', s)
    s = re.sub(r'(?<=\d) (?=(?:km/h|km²|kcal|kg|km|min|m|t|g|h|s|L|%|°C)(?![\w²/]))', '\u00a0', s)
    return re.sub(r'(?<=\d\u00a0h) (?=\d)', '\u00a0', s)

def build(reg, con, endpoint=''):
    r, theme, cats, errors = {}, {}, {'L': {}, 'R': {}}, []
    for row in reg[1:]:
        if not row: continue
        k = str(row[0]).strip().lower().replace('’', "'")
        v = str(row[1]).strip() if len(row) > 1 else ''
        m = re.fullmatch(r'(thème|catégorie gauche|catégorie droite)\s+(.+)', k)
        if m:
            c = code(m.group(2))
            if not c: errors.append(f'ligne « {row[0]} » : code langue inconnu'); continue
            if v:
                if c == 'fr': v = nbsp(v)
                if m.group(1) == 'thème': theme[c] = v
                else: cats['L' if 'gauche' in m.group(1) else 'R'][c] = v
        elif k in KEYS:
            r[KEYS[k]] = v
    for s in 'LR':
        if 'en' not in cats[s]: errors.append(f'catégorie {"gauche" if s == "L" else "droite"} EN manquante')
    hexok = lambda v, d: v if re.fullmatch(r'#[0-9A-Fa-f]{6}', v or '') else d
    num = lambda v, d: int(float(str(v).replace(',', '.'))) if v is not None and str(v).strip() else d
    head = [str(h).strip() for h in con[0]]
    col = {h.lower(): i for i, h in enumerate(head)}
    langs = {}
    for h in head:
        m = re.fullmatch(r'carte\s+(.+)', h.lower())
        if m:
            c = code(m.group(1))
            if c: langs[c] = m.group(1)
            else: errors.append(f'colonne « {h} » : code langue inconnu, ignorée')
    items = []
    for n, row in enumerate(con[1:], start=2):
        row = list(row) + [''] * (len(head) - len(row))
        g = lambda name: str(row[col[name]]).strip() if name in col else ''
        if g('active').upper() == 'NON' or not any(g('carte ' + s) for s in langs.values()):
            continue
        side = g('côté').upper()
        if side not in ('GAUCHE', 'DROITE'):
            errors.append(f'ligne {n} : côté « {side} » (attendu GAUCHE ou DROITE)'); continue
        it = {'s': 'L' if side == 'GAUCHE' else 'R', 'src': g('source')}
        for lg, src in langs.items():
            q = g('carte ' + src)
            if q:
                e = g('explication ' + src)
                if lg == 'fr': q, e = nbsp(q), nbsp(e)
                it[lg] = [q, e]
                if len(q) > 110: errors.append(f'ligne {n} : carte {lg.upper()} trop longue ({len(q)} car.)')
        items.append(it)
    sides = [i['s'] for i in items]
    if items and min(sides.count('L'), sides.count('R')) < len(items) / 4:
        errors.append(f'côtés déséquilibrés : {sides.count("L")} à gauche, {sides.count("R")} à droite')
    cfg = {'client': r.get('client', ''), 'op': r.get('op', ''),
           'colors': {'primary': hexok(r.get('primary'), '#E9FF60'), 'secondary': hexok(r.get('secondary'), '#E1C19E')},
           'duration': max(60, min(180, num(r.get('duration'), 60))), 'perGame': num(r.get('perGame'), 0),
           'pointsPerGood': num(r.get('pointsPerGood'), 10), 'opens': r.get('opens', ''), 'closes': r.get('closes', ''),
           'endpoint': endpoint, 'theme': theme, 'categories': cats, 'items': items}
    return cfg, errors

if __name__ == '__main__':
    reg = json.load(open(sys.argv[1], encoding='utf-8'))
    con = json.load(open(sys.argv[2], encoding='utf-8'))
    cfg, errors = build(reg, con, sys.argv[3] if len(sys.argv) > 3 else '')
    for e in errors: print('ATTENTION', e, file=sys.stderr)
    print(f"{len(cfg['items'])} cartes actives", file=sys.stderr)
    json.dump(cfg, sys.stdout, ensure_ascii=False, indent=1)
