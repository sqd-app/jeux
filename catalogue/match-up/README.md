# Match Up

Démo : https://sqd-app.github.io/jeux/catalogue/match-up/

12 cartes face cachée (6 paires) par tableau. Le joueur retourne deux cartes : si elles vont ensemble (carte A et sa carte B), elles restent ouvertes ; sinon, elles se retournent. Tableau vide : le suivant arrive, jusqu'à la fin du chrono ou des paires. À la fin : « Ce qui t'a piégé » (les paires du dernier tableau pas trouvées) puis « Ce que tu as réussi », avec l'explication de chaque paire.

- Barème : 10 pts par paire trouvée. Pas de malus.
- Chrono : 90 s par défaut.
- Contenu : des paires carte A / carte B (30 caractères max), avec une explication. Au moins 6 paires.
- Les mots longs passent en plus petit au lieu d'être coupés. Les paires ne se lisent pas dans le code de la page.
- Contenu de la démo : « merci » en 18 langues, FR et EN, sourcé (ONU, UNESCO, Ethnologue, Britannica).
- Fichier de programmation exemple : Drive > 8. Mini-jeux SquadEasy > 0. Catalogue > 11. Match Up.
- Version client : `tools/sheet_to_config_mu.py` (Réglages + Contenu → config), puis `tools/build_jeu.py match-up config.json clients/<client>/<code>/index.html`.
- Textes de l'interface : `tools/i18n_mu.py` (23 langues).
- La démo est en mode démo (scores non enregistrés) tant que l'opé DEMO-MATCHUP n'est pas inscrite dans le Registre.
