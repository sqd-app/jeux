# L'Intrus

Démo : https://sqd-app.github.io/jeux/catalogue/l-intrus/

Quatre éléments en grille, un seul n'a rien à faire là : le joueur le touche. Un indice facultatif s'affiche en haut (« Ça vole »), sinon « Qui est l'intrus ? ». Pendant le jeu, un simple flash vert ou rouge sur l'élément touché : l'intrus n'est jamais révélé. À la fin : « Ce qui t'a piégé » puis « Ce que tu as réussi », avec le choix du joueur, l'intrus, les 3 autres et l'explication.

- Barème : 10 pts par intrus trouvé, 0 sinon. Pas de malus.
- Chrono : 60 s par défaut.
- Contenu : l'intrus, 3 autres éléments, un indice et une explication. Le jeu mélange les 4.
- Contenu de la démo : nature et animaux, 16 séries FR et EN sourcées (NOAA, FAO, Kew, Britannica).
- Fichier de programmation exemple : Drive > 8. Mini-jeux SquadEasy > 0. Catalogue > 08. L'Intrus.
- Version client : `tools/sheet_to_config_li.py` (Réglages + Contenu → config), puis `tools/build_jeu.py l-intrus config.json clients/<client>/<code>/index.html`.
- Textes de l'interface : `tools/i18n_li.py` (23 langues).
- La démo est en mode démo (scores non enregistrés) tant que l'opé DEMO-INTRUS n'est pas inscrite dans le Registre.
