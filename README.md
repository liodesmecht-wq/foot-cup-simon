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

## Installer sur le téléphone

- **Android (Chrome)** : ouvrir l'adresse, puis le bouton *INSTALLER LE JEU* sur l'écran d'accueil du jeu, ou le menu ⋮ → *Installer l'application*.
- **iPhone (Safari)** : bouton *Partager* → *Sur l'écran d'accueil*.

## Publier une mise à jour

Modifier les fichiers, puis augmenter `VERSION` dans `sw.js` (par exemple `foot-cup-v2`). Les téléphones récupèrent la nouvelle version au lancement suivant.

La progression (points, achats, carrière) est gardée dans le navigateur du téléphone (`localStorage`).
