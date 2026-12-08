"""Génère une version d'un mini-jeu (démo ou client) à partir du moteur du catalogue.

Reprend catalogue/<jeu>/index.html, remplace sa config (bloc <script type="application/json" id="cfg">)
et recale les liens vers /assets selon l'endroit où la page est écrite. Un seul moteur par jeu : la démo.

Usage :
  python3 tools/build_jeu.py <jeu> config.json                       # met à jour la démo du catalogue
  python3 tools/build_jeu.py <jeu> config.json clients/<client>/<code>/index.html
"""
import json, os, re, sys

RACINE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

def build(jeu, cfg_path, out=None):
    eng = os.path.join(RACINE, 'catalogue', jeu, 'index.html')
    out = os.path.abspath(out) if out else eng
    c = json.load(open(cfg_path, encoding='utf-8'))
    s = json.dumps(c, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    h = open(eng, encoding='utf-8').read()
    motif = re.compile(r'(<script type="application/json" id="cfg">)(.*?)(</script>)', re.S)
    if len(motif.findall(h)) != 1:
        sys.exit('Bloc de config introuvable (ou en double) dans ' + eng)
    h = motif.sub(lambda m: m.group(1) + s + m.group(3), h)
    rel = os.path.relpath(os.path.join(RACINE, 'assets'), os.path.dirname(out)).replace(os.sep, '/')
    h = h.replace('../../assets/', rel + '/')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(h)
    print(os.path.relpath(out, RACINE), len(h.encode()), 'octets,', len(c.get('items', [])), 'éléments')

if __name__ == '__main__':
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    build(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
