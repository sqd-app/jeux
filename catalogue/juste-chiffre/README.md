# Le Juste Chiffre

Démo : https://sqd-app.github.io/jeux/catalogue/juste-chiffre/

## En cours : passage au format séries (décidé le 10/12/2026)

Proposition de Félix, validée par Benjamin. Le jeu en ligne est encore l'ancienne version (20 questions, marges question par question). Le nouveau moteur sera branché au portage de la DA de Félix (proto : `proto/juste-chiffre.html` sur la branche `da-felix`).

- Une partie = 5 séries de 4 questions, tirées au hasard. Une série = un même ordre de grandeur et une même marge, fixe (« à 2 ans près ») ou en % (« à 10 % près », calculée sur la bonne réponse), annoncés sur un écran d'intro.
- Barème : +10 dans la marge +10, +5 dans la marge +5, 0 au-delà. Chiffre exact : 15 (10 + 5 de bonus). +10 de bonus toutes les 3 réponses dans la marge +10 d'affilée.
- Chrono : 180 s pour toute la partie, en pause pendant les écrans d'intro.

Déjà prêt pour le portage :
- Fichier de programmation exemple : Drive > 8. Mini-jeux SquadEasy > 0. Catalogue > 06. Le Juste Chiffre (onglets Lisez-moi, Réglages, Séries, Questions). Contenu repris du proto de Félix.
- Convertisseur : `tools/sheet_to_config_jc.py reglages.json series.json questions.json > config.json`. Il produit `series: [{n, t, k, m10, m5, mu, qs}]` (en %, m10 et m5 sont des fractions) et signale les séries incomplètes, les réponses sous 10 dans une série en %, les questions sans FR ou EN.
- Textes de l'interface : `tools/i18n_jc.py`, clés `serieN`, `within`, `pctN`, `nSeries`, `precision`, `perfect`, `sPerfect`, `sOk`, `sNear`, `sKo`, `endGood`, `exactW`, `closeW` (23 langues). Le bonus d'affilée et les encouragements communs iront dans le socle (`tools/i18n_core.py`) au portage.

## Ancienne version (en ligne)

- Barème : 10 pts dans la « marge 10 pts », 5 pts dans la « marge 5 pts », 0 au-delà, marges réglables question par question, sinon ±10 % / ±25 %.
- Chrono : 90 s. Saisie : virgule ou point décimal, espaces de milliers et chiffres arabes acceptés.
- Le convertisseur ne produit plus ce format : pour une opé d'ici le portage, partir de la config de la démo.
- La démo est en mode démo (scores non enregistrés) tant que l'opé DEMO-JUSTECHIFFRE n'est pas inscrite dans le Registre.
