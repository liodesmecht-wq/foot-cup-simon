# Foot Cup de Simon

Un jeu de foot en 3D pour téléphone, inspiré de Mini Soccer Star, fait pour (et avec) Simon.

- Match à 11 contre 11 en 3D, caméra derrière le joueur
- Création de son joueur (nom, numéro, couleurs) et bonus ×2 sur ses buts
- Tacles glissés, arbitre, cartons jaunes et rouges, penalties
- Trois stades (Madrid, New York, Bruxelles) qui grandissent avec les points gagnés
- Boutique d'améliorations (frappe, vitesse, dribble, précision, crampons et ballon dorés)
- Mode carrière : championnat, coupes à élimination directe avec prolongations et tirs au but, transferts, équipe de Belgique et coupe du monde

Les clubs, les stades et les joueurs sont inventés.

## Une PWA

Le jeu tient dans `index.html`. Les autres fichiers en font une application installable :

| Fichier | Rôle |
| --- | --- |
| `manifest.webmanifest` | Nom, icônes, couleurs, plein écran en mode portrait |
| `sw.js` | Service worker : met tout le jeu en cache à l'installation |
| `icons/` | Icônes de l'application (Android, iPhone, navigateur) |
| `vendor/three.min.js` | Bibliothèque 3D three.js r128 (licence MIT, `vendor/three-LICENSE.txt`) |
| `vendor/fonts/` | Polices Lilita One et Nunito (licence SIL OFL, fichiers `*-OFL.txt`) |

**Tout reste sur l'appareil.** Le jeu ne charge rien depuis internet : la bibliothèque 3D et les polices sont dans le dépôt. Après la première ouverture, le jeu fonctionne entièrement hors ligne (mode avion compris).

## Mettre le jeu en ligne avec GitHub Pages

1. Dans le dépôt : **Settings → Pages**.
2. **Source** : *Deploy from a branch*, branche `main`, dossier `/ (root)`.
3. Après une minute, le jeu est disponible à l'adresse `https://<compte>.github.io/<dépôt>/`.

GitHub Pages sur un dépôt **privé** demande un abonnement GitHub payant (Pro). Ce dépôt est public, donc c'est gratuit.

## Déploiement sur OVH

Chaque modification poussée sur `main` est envoyée automatiquement sur l'hébergement OVH
(GitHub Action `Déploiement OVH`, la même que pour le jeu de Maël). Secrets à créer une fois dans
Settings → Secrets and variables → Actions :

- `FTP_SERVER` : ex. `ftp.cluster0XX.hosting.ovh.net`
- `FTP_USERNAME` : identifiant FTP OVH
- `FTP_PASSWORD` : mot de passe FTP
- `FTP_DIR` : dossier cible, `www/jeux/foot-cup/` (adresse : https://www.celineetlionel.be/jeux/foot-cup/)

Après avoir ajouté les secrets : onglet Actions → « Déploiement OVH » → « Run workflow ».

### Protection par mot de passe

Avec les secrets `APP_USER` et `APP_PASSWORD`, le déploiement ajoute une protection Apache (comme pour la
Coupe de la Conjugaison) : un fichier `.htpasswd` chiffré et les règles d'accès dans le `.htaccess`.
Le navigateur demande l'identifiant et le mot de passe à la première ouverture, puis s'en souvient.
La dernière étape du déploiement vérifie que le site répond 401 sans mot de passe et 200 avec.
`robots.txt` demande aux moteurs de recherche de ne pas référencer le jeu.
Le fichier `.htaccess` force le HTTPS (indispensable pour l'installation et le hors ligne) et évite
que les téléphones gardent une vieille version en cache.

## Sauvegarde et déménagement

- Bouton **SAUVEGARDE** sur l'accueil : affiche un code qui contient toute la partie, à copier, et un champ pour coller un code et récupérer une partie.
- Quand `NEW_HOME` (dans `index.html`) contient l'adresse OVH, l'ancienne adresse GitHub affiche un bandeau
  « Le jeu déménage » : un bouton ouvre la nouvelle adresse avec la partie dans le lien, et elle y est récupérée.

## Installer sur le téléphone

- **Android (Chrome)** : ouvrir l'adresse, puis le bouton *INSTALLER LE JEU* sur l'écran d'accueil du jeu, ou le menu ⋮ → *Installer l'application*.
- **iPhone (Safari)** : bouton *Partager* → *Sur l'écran d'accueil*.

## Publier une mise à jour

Modifier les fichiers, puis augmenter `VERSION` dans `sw.js` (par exemple `foot-cup-v2`). Les téléphones récupèrent la nouvelle version au lancement suivant.

La progression (points, achats, carrière) est gardée dans le navigateur du téléphone (`localStorage`).
