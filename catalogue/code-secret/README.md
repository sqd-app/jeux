# Code secret

Démo : https://sqd-app.github.io/jeux/catalogue/code-secret/

Zéro contenu. Le jeu tire un code de 4 couleurs parmi 6, chacune au plus une fois. Le joueur compose sa proposition puis Valider : une pastille s'affiche sous chaque couleur (verte = bien placée, jaune = dans le code mais ailleurs, grise = absente). Une ligne ratée est marquée ✗ et les couleurs absentes sont grisées dans la palette. 6 essais par code, ou Passer. Les codes s'enchaînent jusqu'à la fin du chrono. Code craqué : flash vert. Raté ou passé : flash rouge, sans révéler le code. À la fin : « Ce qui t'a piégé » puis « Ce que tu as réussi », avec chaque code et le nombre d'essais.

- Barème : 10 pts par code craqué, 0 sinon. Un code entamé au moment du gong compte comme raté. Pas de malus.
- Chrono : 120 s par défaut.
- Chaque couleur a son symbole (● ▲ ■ ◆ ★ ✚) pour les daltoniens. Les 6 couleurs du code ne changent pas avec les couleurs client.
- Clavier sur ordinateur : 1 à 6 pour les couleurs, Retour arrière, Entrée.
- Fichier de programmation exemple : Drive > 8. Mini-jeux SquadEasy > 0. Catalogue > 10. Code secret (onglet Réglages seulement).
- Version client : `tools/sheet_to_config_cs.py` (Réglages → config), puis `tools/build_jeu.py code-secret config.json clients/<client>/<code>/index.html`.
- Textes de l'interface : `tools/i18n_cs.py` (23 langues).
- La démo est en mode démo (scores non enregistrés) tant que l'opé DEMO-CODESECRET n'est pas inscrite dans le Registre.
