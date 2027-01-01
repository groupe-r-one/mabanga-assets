# Registre de la flotte

Mis à jour le 1er janvier 2027. Personnages virtuels : contenu généré par IA, déclaré comme tel sur YouTube.
Aucun secret dans ce fichier (dépôt public).

## État

| Chaîne | Workflow n8n | État |
|---|---|---|
| Elena Bellini | `SVbO9E94TSerwjvG` | Horaire de 8 h en pause. Le flux propose la vidéo sur Telegram et ne publie plus directement (essai complet réussi le 1er janvier). Kling 3 avec voix native |
| Sienna Valen | `9sTQ3bqjJkBXbUTj` | Même chose : horaire de 10 h en pause, proposition sur Telegram, essai complet réussi |
| Validation Elena et Sienna | `y7ui8C3E5x9vrV68` | Actif : YouTube et Instagram après le bouton. TikTok prêt dans le flux (Zernio), désactivé : il manque la clé et les deux comptes |
| Long format 60 min | `cbQnDYBj5rEhLu4K` | **Arrêté le 1er janvier 2027** (flux et horaire désactivés). La vidéo d'une heure est privée |
| Retraités (Lucette et Armand) | `aYFdpaOLWx4jxIGG` | Construit. Aucune chaîne YouTube ni TikTok branchée, horaire désactivé |
| Flotte 10 | [`BLUEPRINT_FLOTTE_10.md`](BLUEPRINT_FLOTTE_10.md) | Prête à cloner, aucun profil déployé |

## Elena et Sienna

| | Elena Bellini | Sienna Valen |
|---|---|---|
| YouTube | [@elena_bellini_vip](https://www.youtube.com/@elena_bellini_vip) | [@SiennaValen](https://www.youtube.com/@SiennaValen) |
| ID de chaîne YouTube | `UCNwjbDyIQqmt4KXPcRN4m5A` | `UC5XCceQJPfgxBcvFnvjT84w` |
| Instagram | [@elena_bellini.vip](https://www.instagram.com/elena_bellini.vip/) | [@sienna_valen.fit](https://www.instagram.com/sienna_valen.fit/) |
| ID Instagram | `17841412699474832` | `17841412486205554` |
| Portraits | | [`profil-sienna/`](profil-sienna/) |
| Calques vidéo | [`hooks-bas/`](hooks-bas/) | [`calques-sienna-video/`](calques-sienna-video/) |
| Musiques | Drive `audio-erwan-suno/elena/` | Drive `audio-erwan-suno/sienna/` |

Collection de livres IA de Sienna : un premier guide PDF, « Sixty Seconds » (16 pages), est prêt mais pas encore en vente. Les autres titres restent à faire.

## Long format 60 min

- Chaîne : [@Mabanga-DG](https://www.youtube.com/@Mabanga-DG), `UCxqR1Ho5QQ2NO-xkCJ_3vRw`, vidéos longues permises.
- Arrêté. Ses 44 pistes générées sont dans `_ARCHIVE_A_TRIER/audio/` : ne plus les utiliser.

## Retraités : Lucette et Armand

- Un couple fictif proche de la retraite, un moment de vie par chanson. Noms provisoires.
- Portraits et 3 épisodes : [`characters-retraites/`](characters-retraites/). Chansons Suno : [`audio-suno/`](audio-suno/) (à déposer).
- Chanson de secours de l'épisode 1 : MiniMax Music v2, pas Suno.

## Son des vidéos (règle du 1er janvier 2027)

- Par défaut : la vidéo de Kling telle quelle, avec sa voix. Aucune musique, aucun ré-encodage, aucun texte incrusté.
- Si un fichier `suno_*.mp3` est dans le dossier Drive du profil : mixé à -18 dB par [`mixage-suno.yml`](.github/workflows/mixage-suno.yml) (`-c:v copy`, image contrôlée identique). Si le mixage échoue, la voix native reste seule.
- Ranger une chanson : `python3 ~/mabanga-assets/scripts/import_suno.py <url_suno> <elena|sienna|retraites|cinema>`, puis un clic sur Download dans Suno. L'extraction directe du flux est interdite par Suno, et seule une chanson téléchargée par son bouton avec un forfait payant est utilisable commercialement.
- Les pistes générées par script sont dans `_ARCHIVE_A_TRIER/`.
