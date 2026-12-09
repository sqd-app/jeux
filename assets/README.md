# Socle commun des mini-jeux

Tout ce qui est identique d'un jeu à l'autre, codé une seule fois :

- `sqd-core.js` : langue du téléphone (23 langues, anglais sinon), couleurs client, dates d'ouverture, accueil et règles, formulaire, une seule partie qui compte par email, chrono, score, récap de fin, mode fun, envoi du score au collecteur.
- `sqd-core.css` : mise en page commune. Chaque jeu ajoute ses styles dans sa page.
- `sqd-i18n.js` : textes communs en 23 langues, générés par `tools/i18n_core.py` (ne pas modifier à la main).

Une page de jeu contient sa config (`<script id="cfg">`), ses textes propres (`<script id="i18n">`), sa zone de jeu (`<section id="s-play">`) et appelle `SQD.boot({slug, start(G), keys, rules, homeExtra})`. `homeExtra(t)` (facultatif) renvoie du HTML affiché sous les règles de l'accueil, par exemple l'exemple de Mot mystère.
Vrai ou Fake n'utilise pas encore ce socle : il sera migré dessus plus tard, sans changement visible.

Polices : Epilogue et Inter, chargées depuis Google Fonts. Pas de logo dans les jeux : l'habillage client se fait avec 2 couleurs.
