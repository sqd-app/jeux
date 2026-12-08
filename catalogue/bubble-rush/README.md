# Bubble Rush

Démo : https://sqd-app.github.io/jeux/catalogue/bubble-rush/

Des bulles montent avec un mot dessus, de plus en plus vite. Le joueur touche celles qui correspondent à la consigne et laisse filer les pièges. Pendant le jeu, un simple flash vert ou rouge. À la fin : « Ce qui t'a piégé » (pièges touchés, bonnes bulles échappées) puis « Ce que tu as réussi », avec les explications.

- Barème : 10 pts par bonne bulle attrapée, sans plafond.
- Pièges : aucun point retiré, mais 3 secondes de chrono en moins (réglable, 0 possible). Sans ça, tout toucher sans lire serait gagnant.
- Contenu de la démo : santé et bien-être au travail, 12 bons réflexes et 13 idées reçues, FR et EN, sourcés (OMS, OSHA, EU-OSHA, CDC, AASM, AAO, EFSA).
- Fichier de programmation exemple : Drive > 8. Mini-jeux SquadEasy > 0. Catalogue > 05. Bubble Rush.
- Version client : `tools/sheet_to_config_bubble.py` (Réglages + Contenu → config), puis `tools/build_jeu.py bubble-rush config.json clients/<client>/<code>/index.html`.
- Textes de l'interface : `tools/i18n_bubble.py` (23 langues).
- La démo est en mode démo (scores non enregistrés) tant que l'opé DEMO-BUBBLE n'est pas inscrite dans le Registre.
