# Mini-jeux SquadEasy

Le catalogue des mini-jeux SquadEasy : des parties de 1 à 3 minutes qui rapportent des points bonus à l'équipe (100 pts max). Jouables à distance (lien dans le fil, message in-app, push) ou en présentiel (QR code).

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
/assets/                             éléments communs
```

Le contenu vient du fichier de programmation du client (onglets Réglages + Contenu), rangé dans le Drive : 2. Documents > 8. Mini-jeux SquadEasy.

## Collecteur

`collecteur/Code.gs` reçoit les scores des jeux et les écrit dans l'onglet Résultats du fichier de programmation du client. Il refuse les opés inconnues, inactives ou hors dates, repère les doublons et neutralise les formules saisies dans les champs. Il est rattaché au Google Sheet « Registre mini-jeux » (onglet Opés).

## Outils

- `tools/sheet_to_config.py` : onglets Réglages + Contenu → config JSON.
- `tools/build_vof.py` : reprend la démo Vrai ou Fake, y remplace la config et écrit la version client.

## Les jeux

| # | Jeu | Famille | Statut |
|---|---|---|---|
| 01 | Vrai ou Fake | Rapidité | Pilote en ligne |
| 02 | Swipe Express | Rapidité | Vague 1 |
| 03 | Plus ou Moins | Rapidité | Vague 1 |
| 04 | Réflexe | Rapidité, zéro contenu | Vague 2 |
| 05 | Attrape-les | Rapidité | Vague 2 |
| 06 | Le Juste Chiffre | Culture | Vague 2 |
| 07 | Remets dans l'ordre | Logique | Vague 2 |
| 08 | L'Intrus | Logique | Vague 2 |
| 09 | Mot mystère | Logique | Vague 2 |
| 10 | Code secret | Logique, zéro contenu | Vague 2 |
| 11 | Memory | Mémoire | Vague 1 |
| 12 | Coup d'œil | Mémoire | Vague 2 |
| 13 | Taquin | Logique, zéro contenu | Vague 2 |

Vague 1 = après validation du pilote Vrai ou Fake. Vague 2 = le reste, sur le même modèle.
