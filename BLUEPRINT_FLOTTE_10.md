# Plan de la flotte : 10 profils et « La Rue des Érables »

Mis à jour le 1er janvier 2027. Dépôt public : aucun secret ici.
Prêt à cloner. **Aucun profil n'est déployé** : départ prévu après les premières ventes de Sienna et d'Elena.

## Déployer un profil

```bash
python3 clone_persona.py --liste                    # les 10 profils
python3 clone_persona.py la-rue-des-erables         # essai : rien d'écrit, rien de dépensé
python3 clone_persona.py la-rue-des-erables --go    # déploie
```

`--go` crée les portraits (environ 0,03 $ US chacun), les dossiers `characters-<slug>/` et `audio-<slug>/`, et un workflow n8n **inactif**, cloné de `Mabanga_Retraites_Narratif`.

## Les 10 profils ([`personas.json`](personas.json))

| Slug | Profil | Public | Envisagé pour les revenus |
|---|---|---|---|
| `la-rue-des-erables` | Série chorale : 4 voisins, une rue | Familles, 35 ans et plus | Publicité, commandite locale |
| `coach-marco` | Homme, 52 ans, remise en forme douce | Hommes de 45 à 65 ans | Guide PDF, affiliation |
| `chef-amina` | Femme, 41 ans, soupers à petit budget | Parents pressés | Livre de recettes, affiliation |
| `leo-crea` | Jeune créateur, 23 ans, IA et montage | 18 à 30 ans | Modèles numériques |
| `maya-deco` | Femme, 29 ans, petits appartements | Locataires | Affiliation, guide PDF |
| `papa-poule` | Homme, 43 ans, humour familial | Parents | Publicité, livre |
| `biscuit-et-prune` | Chien et chat animés | Enfants de 8 ans | Publicité contextuelle, livre illustré |
| `docteur-jardin` | Homme, 61 ans, potager de balcon | Débutants | Affiliation, calendrier PDF |
| `claire-budget` | Femme, 37 ans, économies du quotidien | 25 à 45 ans | Modèle de budget |
| `noah-route` | Homme, 33 ans, fourgonnette | 25 à 50 ans | Affiliation, cartes PDF |

Noms et épisodes sont des propositions. Les revenus sont des pistes, pas des prévisions.

## La chaîne de production

Horaire ou webhook → réserve Fal.ai vérifiée → épisode et chanson vérifiés → images (portraits en référence) → animation Kling → montage FFmpeg → aperçu Telegram → **bouton Publier** → YouTube (Short) et TikTok.

- Coût au tarif Fal.ai lu le 1er janvier 2027 : environ 0,39 $ US par scène de 5 s, soit 2,35 $ pour 6 scènes.
- Le workflow s'arrête avant toute dépense si le solde Fal.ai passerait sous 45 $ US, ou si la chanson manque.

## Règles

1. Rien n'est publié sans le bouton Telegram. Contenu IA déclaré sur YouTube et TikTok.
2. Profils familiaux : aucun lien vers Fanvue ou un contenu adulte, ni compte croisé avec Elena et Sienna. Le workflow refuse ces liens.
3. `biscuit-et-prune` : `pour_enfants: true`, donc vidéo déclarée « conçue pour les enfants ». Pas d'enfants réalistes générés par IA.
4. Personnages fictifs, tous adultes sauf les animaux animés. Aucune ressemblance voulue avec une personne réelle.
5. Chansons : seulement avec des droits commerciaux acquis.

## À faire par Erwan pour chaque profil

1. Créer la chaîne YouTube et le compte TikTok.
2. Connecter la chaîne dans n8n (identifiant YouTube sur les 2 nœuds YouTube), puis `youtube_pret: true` dans « Réglages ».
3. Fournir la chanson. Suno n'est pas relié : dépôt manuel du MP3.
