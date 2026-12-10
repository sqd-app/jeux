"""Convertit un fichier de programmation Le Juste Chiffre (format séries) en config JSON.

Usage : python3 tools/sheet_to_config_jc.py reglages.json series.json questions.json [endpoint] > config.json

Chaque .json = les valeurs d'un onglet (liste de lignes, en-têtes compris), telles que les renvoie l'API Sheets.

Le principe (proposé par Félix, décembre 2026) :
- une série = un ordre de grandeur et une marge, annoncés sur un écran d'intro ;
- une partie = N séries (Réglages) de Q questions (Réglages), tirées au hasard ;
- barème : +10 dans la marge +10, +5 dans la marge +5, 0 au-delà, +5 de bonus si la réponse est exacte (15).

Onglet Séries : une ligne par série. Marge « fixe » (à 2 ans près) ou « % » (à 10 % près, calculée sur la bonne réponse).
Onglet Questions : une ligne par question, rattachée à une série par son numéro.

Format produit (le jeu porté sur la DA de Félix le lit tel quel) :
    series: [{n, t:{fr,en}, k:'fix'|'pct', m10, m5, mu:{fr,en}, qs:[{v, src, url, fr:[question, unité, explication], en:[…]}]}]
    En % : m10 et m5 sont des fractions (0.1 = 10 %).
"""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sheet_to_config import code
from sheet_to_config_swipe import nbsp

KEYS = {'client': 'client', 'code opé': 'op', 'couleur principale': 'primary', 'couleur secondaire': 'secondary',
        'durée du chrono (secondes)': 'duration', 'séries par partie': 'seriesPerGame', 'questions par série': 'perSerie',
        'points dans la marge +10': 'pointsPerGood', 'points dans la marge +5': 'pointsNear',
        'bonus réponse exacte': 'bonusExact', "bonus 3 bonnes réponses d'affilée": 'streakBonus',
        "date d'ouverture": 'opens', 'date de fermeture': 'closes'}
OUI = {'OUI', 'YES', 'O', 'X', '1', 'TRUE', 'VRAI'}

def number(v):
    s = re.sub(r"[\s  '%]", '', str(v)).replace(',', '.')
    if not s: return None
    n = float(s)
    return int(n) if n == int(n) else n

def table(rows):
    """En-têtes (minuscules) -> index, et les lignes complétées à la largeur des en-têtes."""
    head = [str(h).strip() for h in rows[0]] if rows else []
    col = {h.lower(): i for i, h in enumerate(head)}
    body = [(n, list(r) + [''] * (len(head) - len(r))) for n, r in enumerate(rows[1:], start=2)]
    return head, col, body

def langs_of(head, prefix, errors, tab):
    out = {}
    for h in head:
        m = re.fullmatch(prefix + r'\s+(.+)', h.lower())
        if m:
            c = code(m.group(1))
            if c: out[c] = m.group(1)
            else: errors.append(f'{tab}, colonne « {h} » : code langue inconnu, ignorée')
    return out

def build(reg, ser, que, endpoint=''):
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
    per = max(1, num(r.get('perSerie'), 4))

    # Séries
    head, col, body = table(ser)
    tl = langs_of(head, 'titre', errors, 'Séries')
    series, byn, bad = [], {}, set()
    for n, row in body:
        g = lambda name: str(row[col[name]]).strip() if name in col else ''
        if not g('n° série') and not any(g('titre ' + s) for s in tl.values()):
            continue
        try:
            sn = int(number(g('n° série')))
        except (TypeError, ValueError):
            errors.append(f'Séries, ligne {n} : n° de série manquant ou pas un nombre'); continue
        if sn in byn:
            errors.append(f'Séries, ligne {n} : n° {sn} en double'); continue
        bad.add(sn)  # retiré une fois la série validée
        kind = g('type de marge').lower()
        k = 'pct' if kind in ('%', 'pct', 'pourcentage', 'en %') else 'fix' if kind in ('fixe', 'fix', '') else None
        if not k:
            errors.append(f'Séries, ligne {n} : type de marge « {g("type de marge")} » inconnu (fixe ou %)'); continue
        try:
            m10, m5 = number(g('marge +10')), number(g('marge +5'))
        except ValueError:
            errors.append(f'Séries, ligne {n} : marge qui n’est pas un nombre'); continue
        if m10 is None or m5 is None:
            errors.append(f'Séries, ligne {n} : marge +10 ou +5 vide'); continue
        if m5 < m10:
            errors.append(f'Séries, ligne {n} : marge +5 plus petite que la marge +10')
        if k == 'pct':  # 10, « 10 % » ou 0,1 -> 0.1
            m10, m5 = [round(m / 100, 6) if m >= 1 else m for m in (m10, m5)]
        s = {'n': sn, 't': {}, 'k': k, 'm10': m10, 'm5': m5, 'mu': {}, 'qs': [],
             'on': g('dans la partie').upper() in OUI, 'row': n}
        for lg, src in tl.items():
            if g('titre ' + src):
                s['t'][lg] = nbsp(g('titre ' + src)) if lg == 'fr' else g('titre ' + src)
            u = g('unité de la marge ' + src)
            if u: s['mu'][lg] = u
        for lg in ('fr', 'en'):
            if lg not in s['t']: errors.append(f'Séries, ligne {n} : titre {lg.upper()} vide')
        byn[sn] = s; series.append(s); bad.discard(sn)

    # Questions
    head, col, body = table(que)
    ql = langs_of(head, 'question', errors, 'Questions')
    for n, row in body:
        g = lambda name: str(row[col[name]]).strip() if name in col else ''
        if g('active').upper() == 'NON' or not any(g('question ' + s) for s in ql.values()):
            continue
        try:
            sn, v = number(g('n° série')), number(g('bonne réponse'))
        except ValueError:
            errors.append(f'Questions, ligne {n} : série ou réponse qui n’est pas un nombre'); continue
        if v is None:
            errors.append(f'Questions, ligne {n} : bonne réponse vide'); continue
        s = byn.get(int(sn)) if sn is not None else None
        if not s:
            if sn is not None and int(sn) in bad: continue  # série déjà signalée en erreur
            errors.append(f'Questions, ligne {n} : série « {g("n° série")} » absente de l’onglet Séries'); continue
        it = {'v': v, 'src': g('source')}
        if g('lien source'):
            if re.match(r'https?://', g('lien source')): it['url'] = g('lien source')
            else: errors.append(f'Questions, ligne {n} : lien source qui ne commence pas par http')
        for lg, src in ql.items():
            q = g('question ' + src)
            if q:
                vals = [q, g('unité ' + src), g('explication ' + src)]
                it[lg] = [nbsp(x) for x in vals] if lg == 'fr' else vals
        for lg in ('fr', 'en'):
            if lg not in it: errors.append(f'Questions, ligne {n} : question {lg.upper()} vide')
        if s['k'] == 'pct' and abs(v) < 10:
            errors.append(f'Questions, ligne {n} : réponse sous 10 dans une série en % (la marge ne veut plus rien dire)')
        s['qs'].append(it)

    # Séries jouées : « Dans la partie » = OUI et assez de questions
    kept = []
    for s in series:
        if not s['on']: continue
        if len(s['qs']) < per:
            errors.append(f"Séries, ligne {s['row']} : {len(s['qs'])} question(s) pour {per} demandées, série écartée")
            continue
        kept.append({k: v for k, v in s.items() if k not in ('on', 'row')})
    spg = max(1, num(r.get('seriesPerGame'), 5))
    if len(kept) < spg:
        errors.append(f'{len(kept)} série(s) jouable(s) pour {spg} par partie : le jeu prendra toutes celles qui sont prêtes')

    cfg = {'client': r.get('client', ''), 'op': r.get('op', ''),
           'colors': {'primary': hexok(r.get('primary'), '#E9FF60'), 'secondary': hexok(r.get('secondary'), '#E1C19E')},
           'duration': max(60, min(300, num(r.get('duration'), 180))), 'seriesPerGame': spg, 'perSerie': per,
           'pointsPerGood': num(r.get('pointsPerGood'), 10), 'pointsNear': num(r.get('pointsNear'), 5),
           'bonusExact': num(r.get('bonusExact'), 5), 'streakBonus': num(r.get('streakBonus'), 10),
           'opens': r.get('opens', ''), 'closes': r.get('closes', ''), 'endpoint': endpoint, 'theme': theme,
           'series': kept}
    return cfg, errors

if __name__ == '__main__':
    load = lambda p: json.load(open(p, encoding='utf-8'))
    cfg, errors = build(load(sys.argv[1]), load(sys.argv[2]), load(sys.argv[3]), sys.argv[4] if len(sys.argv) > 4 else '')
    for e in errors: print('ATTENTION', e, file=sys.stderr)
    print(f"{len(cfg['series'])} séries jouables, {sum(len(s['qs']) for s in cfg['series'])} questions", file=sys.stderr)
    json.dump(cfg, sys.stdout, ensure_ascii=False, indent=1)
