# Vrai ou Fake (jeu pilote)

Démo : https://sqd-app.github.io/jeux/catalogue/vrai-ou-fake/

- `index.html` contient le moteur du jeu **et** sa config (bloc `<script id="cfg" type="application/json">`).
- Pour une version client : lire les onglets Réglages + Contenu du fichier de programmation,
  `tools/sheet_to_config.py` → config JSON, puis `tools/build_vof.py` (reprend cette démo et remplace sa config) → `clients/<client>/<code>/index.html`.
- Les scores partent vers le collecteur Apps Script (`collecteur/Code.gs`, rattaché au Google Sheet « Registre mini-jeux »).
- Barème : 10 pts par bonne réponse, 100 pts max. Chrono de 60 à 180 s, en pause pendant les explications.
