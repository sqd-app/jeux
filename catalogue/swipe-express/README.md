# Swipe Express

Démo : https://sqd-app.github.io/jeux/catalogue/swipe-express/

Une carte arrive, le joueur la glisse à gauche ou à droite selon sa catégorie (ou touche le bouton). Les cartes s'enchaînent sans pause pendant le chrono. À la fin : le score, puis les cartes mal triées et les bien triées, avec leur explication.

- Barème : 10 pts par carte bien triée, 0 sinon, sans plafond.
- Contenu de la démo : cybersécurité, « Sûr ou Risqué ? », 24 cartes FR et EN sourcées (CISA, FTC, FBI IC3, NCSC, ENISA).
- Fichier de programmation exemple : Drive > 8. Mini-jeux SquadEasy > 0. Catalogue > 02. Swipe Express.
- Version client : `tools/sheet_to_config_swipe.py` (Réglages + Contenu → config), puis `tools/build_jeu.py swipe-express config.json clients/<client>/<code>/index.html`.
- Textes de l'interface : `tools/i18n_swipe.py` (23 langues).
- La démo est en mode démo (scores non enregistrés) tant que l'opé DEMO-SWIPE n'est pas inscrite dans le Registre.
