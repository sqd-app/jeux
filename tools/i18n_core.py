"""Textes communs à tous les mini-jeux (formulaire, score, mode fun, messages), 23 langues.

Repris des textes de Vrai ou Fake (tools/i18n_vof.py) pour ne traduire qu'une fois.
Génère assets/sqd-i18n.js, chargé par toutes les pages de jeu avant assets/sqd-core.js.

    python3 tools/i18n_core.py            # vérifie et régénère assets/sqd-i18n.js
"""
import importlib.util, json, os, sys

ICI = os.path.dirname(os.path.abspath(__file__))
COMMON = ['email', 'first', 'last', 'privacy', 'go', 'errEmail', 'errName', 'checking', 'timer', 'score',
          'timeUp', 'team', 'pts', 'ok', 'ko', 'again', 'saving', 'saved', 'saveFail', 'retry', 'demo', 'dup',
          'already', 'alreadyTxt', 'funGo', 'funTag', 'funEnd', 'funNote', 'soon', 'soonTxt', 'closed',
          'closedTxt', 'closedNo', 'm0', 'r2', 'sum']

def load(path, name='mod'):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def common():
    vof = load(os.path.join(ICI, 'i18n_vof.py'), 'i18n_vof').T
    out = {lg: {k: d[k] for k in COMMON} for lg, d in vof.items()}
    assert len(out) == 23, len(out)
    return out

if __name__ == '__main__':
    T = common()
    js = ('/* Généré par tools/i18n_core.py : ne pas modifier à la main. */\n'
          'window.SQD_I18N=' + json.dumps(T, ensure_ascii=False, separators=(',', ':')) + ';\n')
    dest = os.path.join(ICI, '..', 'assets', 'sqd-i18n.js')
    open(dest, 'w', encoding='utf-8').write(js)
    print(os.path.normpath(dest), len(js.encode()), 'octets,', len(T), 'langues,', len(COMMON), 'textes')
