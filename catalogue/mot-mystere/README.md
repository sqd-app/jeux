# Mot mystère

Démo : https://sqd-app.github.io/jeux/catalogue/mot-mystere/

Un indice en haut (« Course où l'on se passe le témoin »), un mot caché à trouver en 6 essais. Sur l'accueil, un exemple montre une ligne colorée et sa légende. Au début de chaque mot, une consigne s'affiche (« Tape un mot de 5 lettres, puis Valider »). Le joueur tape sur le clavier à l'écran puis touche le gros bouton Valider sous le clavier : vert = lettre bien placée, jaune = dans le mot mais ailleurs, gris = absente. Il peut aussi passer. Mot trouvé : flash vert, mot suivant. Mot raté ou passé : flash rouge, sans révéler le mot. À la fin : « Ce qui t'a piégé » puis « Ce que tu as réussi », avec le mot, le nombre d'essais et l'explication.

- Barème : 10 pts par mot trouvé, 0 sinon. Pas de malus.
- Chrono : 120 s par défaut. 6 essais par mot (fixe, annoncé sur l'accueil).
- Contenu : un mot (4 à 8 lettres, accents ignorés), un indice, une explication. Le mot de chaque langue est indépendant.
- Clavier : AZERTY pour un mot français, QWERTZ en allemand, QWERTY sinon. Alphabet latin uniquement. Pas de dictionnaire : toute combinaison est acceptée. Clavier physique accepté sur ordinateur.
- Les cases rétrécissent si l'écran est petit, pour que tout tienne sans défiler.
- Contenu de la démo : sport et mouvement, 12 mots FR et EN sourcés (OMS, ONU, CIO, World Athletics, FIFA…).
- Fichier de programmation exemple : Drive > 8. Mini-jeux SquadEasy > 0. Catalogue > 09. Mot mystère.
- Version client : `tools/sheet_to_config_mm.py` (Réglages + Contenu → config), puis `tools/build_jeu.py mot-mystere config.json clients/<client>/<code>/index.html`.
- Textes de l'interface : `tools/i18n_mm.py` (23 langues).
- La démo est en mode démo (scores non enregistrés) tant que l'opé DEMO-MOTMYSTERE n'est pas inscrite dans le Registre.
