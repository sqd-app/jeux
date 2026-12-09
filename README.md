# Mini-jeux SquadEasy

Le catalogue des mini-jeux SquadEasy : des parties de 1 à 3 minutes qui rapportent des points bonus au joueur et à son équipe. Jouables à distance (lien dans le fil, message in-app, push) ou en présentiel (QR code).

Page vitrine : https://sqd-app.github.io/jeux/

## Le principe

Chaque jeu = un moteur codé une seule fois, avec sa config intégrée dans la page.
Pour un client, on ne change que le contenu et l'habillage : 2 couleurs, sans logo.

## Arborescence

```
/index.html                          page vitrine qui liste les jeux
/catalogue/<nom-du-jeu>/index.html   démo du jeu (moteur + config dans le bloc <script id="cfg">)
/clients/<client>/<code>/            versions clients
/collecteur/Code.gs                  collecteur des scores (Apps Script du Registre mini-jeux)
/tools/                              scripts de génération des versions clients
/assets/                             socle commun des jeux (sqd-core.js, sqd-core.css, sqd-i18n.js)
```

Le contenu vient du fichier de programmation du client (onglets Réglages + Contenu), rangé dans le Drive : 2. Documents > 8. Mini-jeux SquadEasy.

## Collecteur

`collecteur/Code.gs` reçoit les scores des jeux et les écrit dans l'onglet Résultats du fichier de programmation du client. Il refuse les opés inconnues, inactives ou hors dates, n'enregistre qu'une partie par email et par opé, et neutralise les formules saisies dans les champs. Il est rattaché au Google Sheet « Registre mini-jeux » (onglet Opés).

## Outils

- `tools/sheet_to_config.py` : onglets Réglages + Contenu → config JSON.
- `tools/build_vof.py` : reprend la démo Vrai ou Fake, y remplace la config et écrit la version client.
- `tools/i18n_vof.py` : les textes de l'interface Vrai ou Fake dans les 23 langues, réinjectés dans la démo.
- `tools/i18n_core.py` : textes communs à tous les jeux (formulaire, score, mode fun), 23 langues → `assets/sqd-i18n.js`.
- `tools/build_jeu.py <jeu> config.json [sortie]` : version démo ou client de n'importe quel jeu bâti sur le socle commun.
- Un jeu bâti sur le socle a son `tools/i18n_<jeu>.py` (ses textes propres, 23 langues) et son `tools/sheet_to_config_<jeu>.py`.

## Règles communes à tous les jeux

- Langue : celle du téléphone si l'interface est traduite (23 langues), sinon anglais. Pas d'écran de choix.
- Contenu : dans la langue du joueur si le client l'a traduit, sinon en anglais.
- Parcours : accueil et règles > email du compte SquadEasy, prénom, nom > jeu > score et récap.
- Points : 10 pts par bonne réponse, 0 pour une mauvaise, sans plafond. Durée et nombre de questions réglables par opé.
- Une seule partie compte par email et par opé. Ensuite, le joueur peut rejouer en mode fun : habillage neutre, aucun point, rien d'enregistré.

## Les jeux

| # | Jeu | Famille | Statut |
|---|---|---|---|
| 01 | Vrai ou Fake | Rapidité | Pilote en ligne |
| 02 | Swipe Express | Rapidité | Prototype en ligne |
| 03 | Plus ou Moins | Rapidité | Prototype en ligne |
| 04 | Réflexe | Rapidité, zéro contenu | Vague 2 |
| 05 | Bubble Rush | Rapidité | Prototype en ligne |
| 06 | Le Juste Chiffre | Culture | Prototype en ligne |
| 07 | Line Up | Logique | Prototype en ligne |
| 08 | L'Intrus | Logique | Prototype en ligne |
| 09 | Mot mystère | Logique | Prototype en ligne |
| 10 | Code secret | Logique, zéro contenu | Prototype en ligne |
| 11 | Match Up | Mémoire | Prototype en ligne |
| 12 | Coup d'œil | Mémoire | Prototype en ligne |
| 13 | Taquin | Logique, zéro contenu | Vague 2 |

Vague 1 = après validation du pilote Vrai ou Fake. Vague 2 = le reste, sur le même modèle.
