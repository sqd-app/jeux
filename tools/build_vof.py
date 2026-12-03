"""Génère une version client de Vrai ou Fake.

Reprend la démo (catalogue/vrai-ou-fake/index.html) et remplace sa config
(bloc <script type="application/json" id="cfg">) par celle du client.
Un seul moteur à maintenir : la démo.

Usage : python3 build_vof.py config.json clients/<client>/<code>/index.html [moteur.html]
"""
import json, os, re, sys

ici = os.path.dirname(os.path.abspath(__file__))
cfg, out = sys.argv[1:3]
eng = sys.argv[3] if len(sys.argv) > 3 else os.path.join(ici, '..', 'catalogue', 'vrai-ou-fake', 'index.html')

c = json.load(open(cfg, encoding='utf-8'))
s = json.dumps(c, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
h = open(eng, encoding='utf-8').read()
motif = re.compile(r'(<script type="application/json" id="cfg">)(.*?)(</script>)', re.S)
if len(motif.findall(h)) != 1:
    sys.exit('Bloc de config introuvable (ou en double) dans ' + eng)
h = motif.sub(lambda m: m.group(1) + s + m.group(3), h)
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
open(out, 'w', encoding='utf-8').write(h)
print(out, len(h.encode()), 'octets,', len(c.get('items', [])), 'affirmations')
