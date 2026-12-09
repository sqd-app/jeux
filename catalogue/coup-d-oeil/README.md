# Coup d'œil

Démo : https://sqd-app.github.io/jeux/catalogue/coup-d-oeil/

Une image s'affiche quelques secondes (5 par défaut, chrono en pause), puis disparaît. Une question sur un détail arrive, avec 4 réponses. Flash vert ou rouge sur la réponse touchée, image suivante. À la fin : « Ce qui t'a piégé » puis « Ce que tu as réussi », avec l'image en miniature, la réponse du joueur, la bonne réponse et l'explication.

- Barème : 10 pts par bonne réponse, 0 sinon. Pas de malus.
- Chrono : 60 s par défaut, qui ne compte que le temps de réponse. Temps d'affichage de l'image réglable (2 à 10 s).
- Contenu : une image (fichier dans `img/` ou adresse https), une question, la bonne réponse, 3 fausses, une explication.
- Images de la démo : 10 illustrations SVG originales, dessinées par `tools/coup_d_oeil_demo.py` (les bonnes réponses sont calculées à partir du dessin). Aucune photo, aucun droit à gérer.
- Pour un client : ses images (photos de ses locaux, de son équipe…) ou des images libres de droits, copiées dans `clients/<client>/<code>/img/`.
- Fichier de programmation exemple : Drive > 8. Mini-jeux SquadEasy > 0. Catalogue > 12. Coup d'œil (les images de la démo sont dans `img/`).
- Version client : `tools/sheet_to_config_co.py` (Réglages + Contenu → config), puis `tools/build_jeu.py coup-d-oeil config.json clients/<client>/<code>/index.html`, et copier les images.
- Textes de l'interface : `tools/i18n_co.py` (23 langues).
- La démo est en mode démo (scores non enregistrés) tant que l'opé DEMO-COUPDOEIL n'est pas inscrite dans le Registre.
