"""Génère une version client de Vrai ou Fake.

Vrai ou Fake est bâti sur le socle commun depuis le 9/12/2026 : ce script appelle simplement
tools/build_jeu.py (remplace la config de la démo et recale les liens vers /assets).

Usage : python3 tools/build_vof.py config.json clients/<client>/<code>/index.html
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_jeu import build

if __name__ == '__main__':
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    build('vrai-ou-fake', sys.argv[1], sys.argv[2])
