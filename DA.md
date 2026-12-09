# Guide DA des mini-jeux

Pour Félix (DA) et son Claude. Ce guide dit ce que tu peux changer dans le dépôt, comment tester, et comment ta DA arrive en ligne.

## Le principe

- Tu travailles sur la branche `da-felix`. Jamais directement sur `main`.
- `main` est protégée : rien n'y arrive sans pull request (PR). Les démos en ligne (https://sqd-app.github.io/jeux/) ne bougent pas tant que ta PR n'est pas fusionnée.
- Les 11 jeux partagent le même socle dans `/assets`. Une modif dans `assets/sqd-core.css` s'applique aux 11 jeux d'un coup : accueil, formulaire, chrono, score, récap, mode fun.
- Benjamin ne touche plus aux styles pendant ta DA. Il continue sur le contenu et la logique des jeux.

## Ce que tu peux toucher

- `assets/sqd-core.css` : le style commun à tous les jeux. C'est là que se fait l'essentiel de la DA.
- Le bloc `<style>` de chaque page `catalogue/<jeu>/index.html` : ce qui est propre à un jeu (boutons Vrai/Fake, grilles, cartes, bulles…).
- Le pictogramme du jeu : le `<svg class="pic">` en haut de chaque page.
- La favicon : la ligne `<link rel="icon" …>` dans le `<head>` de chaque page.
- La police : la ligne Google Fonts dans le `<head>` (aujourd'hui Epilogue pour les titres, Inter pour le texte). Si tu en changes, change-la dans les 11 pages.

## Ce que tu ne touches pas

- Le bloc `<script id="cfg">` : la config du jeu (contenu, couleurs client, durée, nombre de questions, adresse d'envoi des scores).
- Le bloc `<script id="i18n">` : les textes des 23 langues. Ils sont générés par les scripts de `/tools`. Un texte à changer ? Demande à Benjamin.
- Tout le JavaScript : les autres `<script>` des pages, `assets/sqd-core.js`, `assets/sqd-i18n.js`.
- Les `id` et les `class` utilisés par le JavaScript. Tu peux changer leur apparence dans le CSS, mais pas les renommer, les supprimer ni les déplacer dans le HTML. En cas de doute, ne renomme rien et demande.
- Les dossiers `/clients`, `/tools`, `/collecteur` et le fichier `index.html` à la racine (la vitrine).

## Les couleurs : toujours les variables

Chaque client choisit 2 couleurs. Le jeu les injecte dans 4 variables CSS :

| Variable | Rôle | Par défaut (charte SquadEasy) |
|---|---|---|
| `--c1` | couleur principale du client | `#E9FF60` |
| `--c2` | couleur secondaire du client | `#E1C19E` |
| `--t1` | texte posé sur `--c1` (noir ou blanc, calculé automatiquement) | `#000` |
| `--t2` | texte posé sur `--c2` (noir ou blanc, calculé automatiquement) | `#000` |

Règles :

- Partout où une couleur dépend du client, utilise `var(--c1)` ou `var(--c2)`, jamais une couleur en dur.
- Un texte sur `--c1` prend `color: var(--t1)`. Un texte sur `--c2` prend `color: var(--t2)`. Sinon il devient illisible quand le client choisit une couleur foncée.
- Les autres variables du socle : `--ok` (vert bonne réponse), `--ko` (rouge mauvaise réponse), `--soft` (gris des textes secondaires).
- Pas de logo sur la page : seulement le picto du jeu et la favicon.

## Tester en local

1. Récupère la dernière version : `git checkout da-felix` puis `git pull origin main` (pour avoir les derniers changements de Benjamin).
2. À la racine du dépôt, lance un petit serveur : `python3 -m http.server 8000`
3. Ouvre http://localhost:8000/catalogue/vrai-ou-fake/ (remplace par le dossier du jeu).
4. Dans Chrome, ouvre les outils de développement et passe en vue mobile, largeur 390 px.
5. Pour tester une autre couleur client, change `"colors"` dans le bloc `cfg` de la page **en local seulement**, puis annule ce changement avant de commiter.
6. Une seule partie compte par email : ensuite le jeu passe en mode fun. Pour refaire une partie normale, utilise un autre email (ex. `felix+2@…`). Les démos ne créditent aucun point, tu peux jouer autant que tu veux.

À vérifier sur chaque jeu touché :

- Une partie complète : accueil, formulaire, jeu, score, récap, puis « Rejouer pour le fun ».
- En français, en anglais et en arabe (l'arabe s'affiche de droite à gauche). La langue suit celle du navigateur.
- Avec les couleurs SquadEasy, une couleur claire (ex. `#FFE600`) et une couleur foncée (ex. `#1B2A6B`).
- Sur un petit écran (360 × 640) : rien ne doit déborder ni obliger à faire défiler pendant le jeu.

## Envoyer ta DA : la pull request

1. Commite et pousse sur `da-felix`. Des petits lots, c'est mieux : par exemple le socle d'abord, puis quelques jeux à la fois.
2. Ouvre une PR de `da-felix` vers `main`. Dans la description : ce qui change, les jeux concernés, une capture mobile avant/après.
3. Benjamin teste la PR (mêmes tests que ci-dessus, sur téléphone) puis la fusionne.
4. Une fois fusionnée, la DA est en ligne en 1 à 2 minutes sur les démos.
5. S'il y a un conflit avec `main`, récupère `main` dans `da-felix` (`git pull origin main`) et règle-le avant de redemander une revue.

## Qui teste et fusionne

- En temps normal : Benjamin.
- Pendant ses deux semaines de congés : relève à définir. Tant que personne n'est désigné, les PR attendent son retour, et tu continues à avancer sur `da-felix`.

## Une question ?

Benjamin (CSM, pilote du projet). Les règles produit des jeux sont dans les consignes du projet « Mini-jeux SquadEasy ».
