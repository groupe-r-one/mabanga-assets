#!/usr/bin/env python3
"""Range une chanson Suno dans le dossier Drive d'un profil.

  python3 import_suno.py <url_suno> <elena|sienna|retraites|cinema>

Ouvre la page Suno, attend le MP3 téléchargé avec le bouton officiel (… > Download > MP3),
le nomme suno_<profil>_<slug>.mp3 et le copie dans Drive (audio-erwan-suno/<profil>/).

Pourquoi un clic : les conditions de Suno (3 sept. 2026) interdisent d'extraire le flux, et seule une chanson
téléchargée par le bouton officiel, avec un forfait payant, peut servir commercialement.
Options : --fichier <mp3> (déjà téléchargé), --attente <s> (600), --dossier <chemin> (essais).
"""
import argparse, glob, os, re, shutil, subprocess, sys, time, unicodedata
PROFILS = ('elena', 'sienna', 'retraites', 'cinema')
URL = re.compile(r'https://(www\.)?suno\.com/(song/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}|s/[A-Za-z0-9]+)/?(\?\S*)?')
TEL = os.path.expanduser('~/Downloads')

def slug(t):
    t = unicodedata.normalize('NFD', t).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')[:60].strip('-') or 'sans-titre'

def drive():
    d = glob.glob(os.path.expanduser('~/Library/CloudStorage/GoogleDrive-*/Mon disque/audio-erwan-suno'))
    if len(d) != 1: sys.exit('Dossier Drive audio-erwan-suno introuvable : ouvre Google Drive sur ce Mac.')
    return d[0]

def verifier(f):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a:0', '-show_entries', 'stream=codec_name:format=duration', '-of', 'default=nw=1:nk=1', f], capture_output=True, text=True)
    l = r.stdout.split()
    if r.returncode or len(l) < 2 or l[0] != 'mp3' or float(l[1]) < 5: sys.exit(f'Ce fichier n’est pas un MP3 valide : {f}')
    return float(l[1])

def attendre(url, maxi):
    etat = lambda: {f: os.stat(f).st_mtime for f in glob.glob(TEL + '/*.mp3')}
    avant = etat(); subprocess.run(['open', url], check=True)
    print('Page ouverte. Clique sur « … » > Download > MP3. J’attends le fichier…', flush=True)
    fin = time.time() + maxi
    while time.time() < fin:
        for f, m in etat().items():
            if avant.get(f) != m:
                t = os.path.getsize(f); time.sleep(2)
                if t and os.path.getsize(f) == t: return f
        time.sleep(1)
    sys.exit('Aucun MP3 reçu dans Téléchargements : rien n’a été importé.')

def main():
    a = argparse.ArgumentParser(); a.add_argument('url'); a.add_argument('profil', choices=PROFILS)
    a.add_argument('--fichier'); a.add_argument('--attente', type=int, default=600); a.add_argument('--dossier')
    o = a.parse_args()
    if not URL.fullmatch(o.url): sys.exit('Adresse refusée : il faut https://suno.com/song/… ou https://suno.com/s/…')
    base = o.dossier or drive(); src = o.fichier or attendre(o.url, o.attente); duree = verifier(src)
    nom = re.sub(r'\s*\(\d+\)$', '', os.path.splitext(os.path.basename(src))[0])
    d = os.path.join(base, o.profil); os.makedirs(d, exist_ok=True); dest = os.path.join(d, f'suno_{o.profil}_{slug(nom)}.mp3')
    if os.path.exists(dest): sys.exit(f'Déjà présent, rien d’écrasé : {dest}')
    shutil.copyfile(src, dest); assert os.path.getsize(dest) == os.path.getsize(src)
    print(f'✅ {os.path.basename(dest)} ({duree:.0f} s) → {d}')

if __name__ == '__main__': main()
