# Line Up

Démo : https://sqd-app.github.io/jeux/catalogue/line-up/

Un critère (« Du plus ancien au plus récent ») et 4 éléments mélangés. Le joueur les touche dans l'ordre : un numéro s'affiche sur chacun, et toucher un numéro revient en arrière. La série est validée à la 4e touche. Pendant le jeu, un simple flash : vert (10 pts), orange (5 pts), rouge (0), sans aucune valeur. À la fin : « Ce qui t'a piégé » puis « Ce que tu as réussi », avec les points gagnés, l'ordre du joueur, le bon ordre avec les valeurs et l'explication.

- Barème : 10 pts si tout est dans l'ordre, 5 pts si seuls deux éléments sont inversés, 0 sinon. Réglable dans le fichier.
- Partie : 8 séries par défaut (réglable). Chrono de 180 s en filet de sécurité, pas une course : on a le temps de réfléchir.
- Contenu : chaque série est écrite dans le bon ordre, le jeu mélange (jamais déjà rangé). 3 à 5 éléments possibles, 4 conseillés.
- Contenu de la démo : inventions, histoire et records, 14 séries FR et EN sourcées (NASA, ONU, UNESCO, Britannica, FIFA…).
- Fichier de programmation exemple : Drive > 8. Mini-jeux SquadEasy > 0. Catalogue > 07. Remets dans l'ordre.
- Version client : `tools/sheet_to_config_lu.py` (Réglages + Contenu → config), puis `tools/build_jeu.py line-up config.json clients/<client>/<code>/index.html`.
- Textes de l'interface : `tools/i18n_lu.py` (23 langues).
- La démo est en mode démo (scores non enregistrés) tant que l'opé DEMO-LINEUP n'est pas inscrite dans le Registre.
