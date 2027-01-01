# Chansons de la chaîne narrative (Lucette et Armand)

Une chanson par épisode, au nom de l'épisode : `audio-suno/<id>.mp3`. Exemple : `audio-suno/01-le-dernier-lundi.mp3`.
Les paroles et le style à donner à Suno sont dans [`../characters-retraites/episodes.json`](../characters-retraites/episodes.json).

- Le chant commence dès la première seconde. La vidéo coupe la musique à la fin des images (6 scènes de 5 s = 30 s).
- Pour couper et finir en douceur : `ffmpeg -i chanson.mp3 -t 30 -af "afade=t=out:st=28:d=2,loudnorm=I=-14:TP=-1.5" -b:a 192k 01-le-dernier-lundi.mp3`
- Dépôt public : seulement des chansons dont les droits commerciaux sont acquis (à vérifier dans le forfait Suno utilisé).
- Sans fichier ici, le workflow prend `characters-retraites/audio-secours/<id>.mp3` (MiniMax Music v2), sinon il s'arrête avant toute dépense.
