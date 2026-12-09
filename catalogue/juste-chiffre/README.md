# Le Juste Chiffre

Démo : https://sqd-app.github.io/jeux/catalogue/juste-chiffre/

Une question à réponse chiffrée. Le joueur tape son estimation au clavier du téléphone, puis Valider (ou Passer). Pendant le jeu, un simple flash : vert (10 pts), orange (5 pts), rouge (0). À la fin : « Ce qui t'a piégé » puis « Ce que tu as réussi », avec sa réponse, la bonne réponse et l'explication.

- Barème : 10 pts dans la « marge 10 pts », 5 pts dans la « marge 5 pts », 0 au-delà. Marges réglables question par question (indispensable pour les années), sinon ±10 % / ±25 % arrondis vers le bas. Les marges s'affichent sous chaque question (« +10 à ±2 près · +5 à ±5 près ») : le joueur sait à combien près il doit tomber.
- Chrono : 90 s par défaut (taper un nombre prend plus de temps que toucher un bouton).
- Saisie : virgule ou point décimal selon la langue du téléphone, espaces de milliers et chiffres arabes acceptés.
- Contenu de la démo : culture G (dates, records, distances), 20 questions FR et EN sourcées (ONU, NASA, NOAA, CERN, IUPAC, FIFA…).
- Fichier de programmation exemple : Drive > 8. Mini-jeux SquadEasy > 0. Catalogue > 06. Le Juste Chiffre.
- Version client : `tools/sheet_to_config_jc.py` (Réglages + Contenu → config), puis `tools/build_jeu.py juste-chiffre config.json clients/<client>/<code>/index.html`.
- Textes de l'interface : `tools/i18n_jc.py` (23 langues).
- La démo est en mode démo (scores non enregistrés) tant que l'opé DEMO-JUSTECHIFFRE n'est pas inscrite dans le Registre.
