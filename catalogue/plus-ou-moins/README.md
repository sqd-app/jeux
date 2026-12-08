# Plus ou Moins

Démo : https://sqd-app.github.io/jeux/catalogue/plus-ou-moins/

Une question (« Le plus haut ? », « Le moins d'habitants ? »), deux choix : le joueur touche le bon. Un flash vert ou rouge, puis le duel suivant arrive (le chrono ne s'arrête pas). Les chiffres ne s'affichent pas pendant le jeu. À la fin : le score, puis « Ce qui t'a piégé » et « Ce que tu as réussi », avec les bonnes réponses et les vrais chiffres.

- Barème : 10 pts par bonne réponse, 0 sinon, sans plafond.
- L'ordre des deux choix est tiré au hasard à chaque partie.
- Contenu de la démo : culture G, « le monde en chiffres », 25 duels FR et EN sourcés (ONU, NASA, NOAA, USDA, CIA World Factbook, Britannica…).
- Fichier de programmation exemple : Drive > 8. Mini-jeux SquadEasy > 0. Catalogue > 03. Plus ou Moins.
- Version client : `tools/sheet_to_config_pm.py` (Réglages + Contenu → config), puis `tools/build_jeu.py plus-ou-moins config.json clients/<client>/<code>/index.html`.
- Textes de l'interface : `tools/i18n_pm.py` (23 langues).
- La démo est en mode démo (scores non enregistrés) tant que l'opé DEMO-PLUSMOINS n'est pas inscrite dans le Registre.
