# Vrai ou Fake (jeu pilote)

Démo : https://sqd-app.github.io/jeux/catalogue/vrai-ou-fake/

## Comment ça se joue

- La langue est celle du téléphone (23 langues d'interface), anglais sinon. Pas d'écran de choix.
- Accueil et règles, puis email du compte SquadEasy, prénom et nom.
- Les affirmations s'enchaînent sans pause. Un flash vert ou rouge très bref sur chaque réponse, le chrono ne s'arrête jamais.
- 10 pts par bonne réponse, 0 pour une mauvaise, sans plafond. La partie s'arrête à la fin du chrono ou des affirmations.
- Écran de fin : score, puis le récap avec les pièges (FAKE) d'abord et les vraies ensuite, chacun avec son explication.
- Une seule partie compte par email et par opé. Un email qui a déjà joué passe en mode fun : habillage neutre, aucun point, rien n'est envoyé.

## Fichiers

- `index.html` contient la mécanique du jeu, ses textes des 23 langues (bloc `<script id="i18n">`) et la config (bloc `<script id="cfg">`). Le reste (accueil, formulaire, chrono, score, récap, mode fun, envoi au collecteur) vient du socle commun dans `/assets`, comme les autres jeux (migration du 9/12/2026, sans changement visible).
- Réglages d'une opé dans la config : `duration` (60 à 180 s), `perGame` (nombre d'affirmations par partie, tirées au hasard, 0 = toutes), `pointsPerGood`, `opens`, `closes`, `colors`, `endpoint` (adresse du collecteur).

## Version client

1. Lire les onglets Réglages + Contenu du fichier de programmation.
2. `tools/sheet_to_config.py` → config JSON.
3. `tools/build_vof.py config.json clients/<client>/<code>/index.html` (reprend cette démo, remplace sa config et recale les liens vers `/assets`).

Pour changer un texte de l'interface : modifier `tools/i18n_vof.py`, puis `python3 tools/i18n_vof.py catalogue/vrai-ou-fake/index.html`.
