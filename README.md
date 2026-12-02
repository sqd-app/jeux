# Mini-jeux SquadEasy

Le catalogue des mini-jeux SquadEasy : des jeux de 60 secondes max qui rapportent des points bonus à l'équipe. Jouables à distance (lien dans le fil, message in-app, push) ou en présentiel (QR code).

Page vitrine : https://sqd-app.github.io/jeux/

## Le principe

Chaque jeu = un moteur codé une seule fois + un fichier de contenu à côté.
Pour un client, on ne change que le contenu et l'habillage (logo + 2 couleurs).

## Arborescence

```
/index.html                          page vitrine qui liste les jeux
/catalogue/<nom-du-jeu>/index.html   démo du jeu
/catalogue/<nom-du-jeu>/content.json contenu de la démo
/clients/<client>/<code>/            versions clients
/assets/                             polices et logos communs
```

Les colonnes du template Sheet (Drive CSM > 5. Projets > Mini-jeux SquadEasy) correspondent exactement aux champs de `content.json`.

## Les jeux

| # | Jeu | Famille | Statut |
|---|---|---|---|
| 01 | Vrai ou Fake | Rapidité | POC fait, à migrer ici |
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
| 14 | Qui a dit ça ? | Cohésion | Vague 2 |

Vague 1 = premiers jeux montrés à Félix pour valider la DA. Vague 2 = le reste, sur le même modèle une fois la DA validée.
