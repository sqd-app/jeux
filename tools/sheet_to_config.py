"""Convertit les onglets Réglages + Contenu d'un fichier de programmation Vrai ou Fake
en config JSON pour le moteur du jeu.

Usage : python3 sheet_to_config.py reglages.json contenu.json endpoint > config.json
(reglages.json / contenu.json = tableaux de valeurs lus dans le Sheet)

Langues du contenu : une paire de colonnes « Affirmation XX » / « Explication XX » par langue.
Les colonnes sont détectées toutes seules. Codes acceptés : FR, EN, ES, IT, DE, NL, PT,
BR ou PT-BR, RU, PL, RO, CS, SK, HU, TR, TH, ZH (simplifié), ZH-HANT ou TW (traditionnel),
MS, AR, KO, VI, JA. Une langue non traduite s'affiche en anglais chez le joueur.
"""
import json, re, sys

KEYS = {
    'client': 'client', 'code opé': 'op',
    'couleur principale': 'primary', 'couleur secondaire': 'secondary',
    'durée du chrono (secondes)': 'duration', "nombre d'affirmations par partie": 'perGame',
    'points par bonne réponse': 'pointsPerGood',
    "date d'ouverture": 'opens', 'date de fermeture': 'closes',
}
LANGS = {'fr', 'en', 'es', 'it', 'de', 'nl', 'pt', 'pt-br', 'ru', 'pl', 'ro', 'cs', 'sk', 'hu',
         'tr', 'th', 'zh-hans', 'zh-hant', 'ms', 'ar', 'ko', 'vi', 'ja'}
ALIAS = {'br': 'pt-br', 'ptbr': 'pt-br', 'pt_br': 'pt-br', 'zh': 'zh-hans', 'cn': 'zh-hans', 'zh-cn': 'zh-hans',
         'tw': 'zh-hant', 'zh-tw': 'zh-hant', 'hk': 'zh-hant', 'cz': 'cs', 'jp': 'ja', 'kr': 'ko', 'vn': 'vi',
         'sp': 'es', 'esp': 'es', 'ger': 'de', 'my': 'ms'}

def code(x):
    x = x.strip().lower().replace(' ', '')
    x = ALIAS.get(x, x)
    return x if x in LANGS else None

def build(reg, con, endpoint=''):
    r = {}
    for row in reg[1:]:
        k = KEYS.get(str(row[0]).strip().lower().replace('’', "'"))
        if k: r[k] = str(row[1]).strip() if len(row) > 1 else ''
    hexok = lambda v, d: v if re.fullmatch(r'#[0-9A-Fa-f]{6}', v or '') else d
    num = lambda v, d: int(float(str(v).replace(',', '.'))) if v is not None and str(v).strip() else d
    head = [str(h).strip() for h in con[0]]
    col = {h.lower(): i for i, h in enumerate(head)}
    langs, errors = {}, []
    for h in head:
        m = re.fullmatch(r'affirmation\s+(.+)', h.strip().lower())
        if m:
            c = code(m.group(1))
            if c: langs[c] = m.group(1)
            else: errors.append(f'colonne « {h} » : code langue inconnu, ignorée')
    if 'en' not in langs:
        errors.append('pas de colonne « Affirmation EN » : les joueurs hors langues traduites verront le français')
    items = []
    for n, row in enumerate(con[1:], start=2):
        row = row + [''] * (len(head) - len(row))
        g = lambda name: str(row[col[name]]).strip() if name in col else ''
        if g('active').upper() == 'NON' or not any(g('affirmation ' + s) for s in langs.values()):
            continue
        rep = g('réponse').upper()
        if rep not in ('VRAI', 'FAKE'):
            errors.append(f'ligne {n} : réponse « {rep} » (attendu VRAI ou FAKE)'); continue
        it = {'a': 1 if rep == 'VRAI' else 0, 'src': g('source')}
        for lg, src in langs.items():
            q, e = g('affirmation ' + src), g('explication ' + src)
            if q: it[lg] = [q, e]
        items.append(it)
    per = num(r.get('perGame'), 0)
    if per and per > len(items):
        errors.append(f'{per} affirmations par partie demandées, seulement {len(items)} actives : on les prend toutes')
    cfg = {
        'client': r.get('client', ''), 'op': r.get('op', ''),
        'colors': {'primary': hexok(r.get('primary'), '#E9FF60'), 'secondary': hexok(r.get('secondary'), '#E1C19E')},
        'duration': max(60, min(180, num(r.get('duration'), 60))),
        'perGame': max(0, per), 'pointsPerGood': num(r.get('pointsPerGood'), 10),
        'opens': r.get('opens', ''), 'closes': r.get('closes', ''),
        'endpoint': endpoint, 'items': items,
    }
    return cfg, errors

if __name__ == '__main__':
    reg = json.load(open(sys.argv[1], encoding='utf-8'))
    con = json.load(open(sys.argv[2], encoding='utf-8'))
    cfg, errors = build(reg, con, sys.argv[3] if len(sys.argv) > 3 else '')
    for e in errors: print('ATTENTION', e, file=sys.stderr)
    print(f"{len(cfg['items'])} affirmations actives", file=sys.stderr)
    json.dump(cfg, sys.stdout, ensure_ascii=False, indent=1)
