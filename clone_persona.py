#!/usr/bin/env python3
"""Flotte Mabanga : clone un profil de personas.json en une commande.

  clone_persona.py --liste             les 10 profils
  clone_persona.py <slug>              essai : contrôle tout, n'écrit rien, ne dépense rien
  clone_persona.py <slug> --go         portraits (Fal.ai), dossiers sur GitHub, workflow n8n INACTIF

Le clone ne publie rien : horaire désactivé, aucune chaîne branchée, bouton Telegram obligatoire.
Clés lues dans ~/.groupe-rone/credentials.env (N8N_API_KEY, FAL_KEY). Aucun secret ici : dépôt public.
"""
import argparse, json, os, re, subprocess, sys, tempfile, urllib.request, uuid
ICI = os.path.dirname(os.path.abspath(__file__)); DEPOT = 'groupe-r-one/mabanga-assets'
GABARIT = 'Mabanga_Retraites_Narratif'; N8N = 'https://muphu0-qiwzok-xumviz.app.n8n.cloud/api/v1'
RESERVE = 45.0; PORTRAIT = 0.03   # $ US

def cles():
    e = {}
    for l in open(os.path.expanduser('~/.groupe-rone/credentials.env')):
        m = re.match(r'(?:export )?([A-Z0-9_]+)=(.*)', l.strip())
        if m: e[m[1]] = m[2].strip().strip('"\'')
    return e

def http(methode, url, corps=None, **entetes):
    r = urllib.request.Request(url, method=methode, data=None if corps is None else json.dumps(corps).encode(), headers={'Content-Type': 'application/json', **entetes})
    return json.load(urllib.request.urlopen(r, timeout=200))

def cloner(gabarit, p):
    """Réécrit le gabarit pour un profil. Fonction pure : ni réseau, ni fichier."""
    slug, var = p['slug'], p['slug'].upper().replace('-', '_')
    t = json.dumps({'nodes': gabarit['nodes'], 'connections': gabarit['connections']}, ensure_ascii=False)
    for a, b in (('audio-suno', 'audio-' + slug), ('RETRAITES_', var + '_'), ('RETRAITÉS', p['nom']), ('retraites', slug)): t = t.replace(a, b)
    w = json.loads(t); horaire = None
    for n in w['nodes']:
        n['id'] = str(uuid.uuid4())
        if 'webhookId' in n: n['webhookId'] = str(uuid.uuid4())
        if n['type'].endswith('.scheduleTrigger'):
            n['disabled'] = True; n['parameters'] = {'rule': {'interval': [{'field': 'cronExpression', 'expression': p['cron']}]}}; horaire = n['name']; n['name'] = 'Horaire'
        if n['name'] == 'Réglages':
            c = n['parameters']['jsCode']
            for k, v in (('famille', p['famille']), ('pour_enfants', p['pour_enfants']), ('youtube_pret', False)):
                c, x = re.subn(rf'\b{k}: (true|false)', f'{k}: {str(v).lower()}', c); assert x == 1, k
            n['parameters']['jsCode'] = c
        if 'YouTube' in n['name'] and n['type'].split('.')[-1] in ('youTube', 'httpRequest'): n['disabled'] = True; n.pop('credentials', None)
        if n['name'] in ('TikTok : publier', 'TikTok : état'): n['disabled'] = True
    w['connections']['Horaire'] = w['connections'].pop(horaire)
    noms = {n['name'] for n in w['nodes']}; txt = json.dumps(w, ensure_ascii=False)
    assert not re.search('retraites|RETRAIT|audio-suno', txt), 'reste du gabarit'
    assert all(z['node'] in noms for v in w['connections'].values() for b in v['main'] for z in b), 'lien cassé'
    assert all(len(f'mp:{slug}:oui:{10**9}') <= 64 for _ in [0]), 'slug trop long pour Telegram'
    return {'name': 'Mabanga_' + ''.join(m.capitalize() for m in slug.split('-')), 'nodes': w['nodes'], 'connections': w['connections'], 'settings': {'executionOrder': 'v1', 'timezone': 'America/Toronto'}}

def controler(p):
    assert re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', p['slug']) and p['slug'] not in ('retraites', 'longform'), 'slug'
    assert not (p['pour_enfants'] and not p['famille']), 'un profil pour enfants est toujours familial'
    for e in p['episodes']:
        assert 2 <= len(e['scenes']) <= 12 and all(q in p['personnages'] for s in e['scenes'] for q in s['qui']), e['id']
        if p['famille']: assert not re.search(r'fanvue|onlyfans|\bvip\b', e['titre'] + e['legende'], re.I), 'lien adulte interdit'

def dossier(p, d, cle):
    """Crée characters-<slug>/ et audio-<slug>/ dans le clone git d."""
    c = f'characters-{p["slug"]}'; os.makedirs(f'{d}/{c}'); os.makedirs(f'{d}/audio-{p["slug"]}'); pers = {}
    for k, desc in p['personnages'].items():
        anime = p['pour_enfants']; f = f'{c}/{k}_ref.jpg'
        pr = (('Character design, front view, plain pastel background. ' if anime else 'Photorealistic portrait, 50mm lens, natural window light, real skin texture, plain warm beige wall, chest up, looking at the camera. ') + desc + '. No text.')
        u = http('POST', 'https://fal.run/fal-ai/flux/dev', {'prompt': pr, 'image_size': {'width': 896, 'height': 1152}, 'num_images': 1}, Authorization='Key ' + cle)['images'][0]['url']
        urllib.request.urlretrieve(u, f'{d}/{f}'); pers[k] = {'ref': f, 'description': desc}
    json.dump({'univers': p['niche'], 'personnages': pers, 'style': p['style'], 'episodes': p['episodes']}, open(f'{d}/{c}/episodes.json', 'w'), ensure_ascii=False, indent=1)
    open(f'{d}/audio-{p["slug"]}/README.md', 'w').write(f'# Musiques : {p["nom"]}\n\nUn fichier `<id de l\'épisode>.mp3` par épisode. Paroles et style : `../{c}/episodes.json`. Consignes : `../audio-suno/README.md`.\n')
    return [c, f'audio-{p["slug"]}']

def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('slug', nargs='?'); a.add_argument('--liste', action='store_true'); a.add_argument('--go', action='store_true'); o = a.parse_args()
    P = {p['slug']: p for p in json.load(open(ICI + '/personas.json'))}
    if o.liste or not o.slug:
        for p in P.values(): print(f"{p['slug']:<20} {p['niche']}")
        return
    if o.slug not in P: sys.exit('profil inconnu : ' + o.slug)
    p = P[o.slug]; controler(p); env = cles(); H = {'X-N8N-API-KEY': env['N8N_API_KEY']}
    L = http('GET', N8N + '/workflows?limit=250', **H)['data']; g = [w for w in L if w['name'] == GABARIT]
    if len(g) != 1: sys.exit('gabarit introuvable ou en double : ' + GABARIT)
    w = cloner(http('GET', f"{N8N}/workflows/{g[0]['id']}", **H), p)
    if any(x['name'] == w['name'] for x in L): sys.exit('déjà déployé : ' + w['name'])
    vus = {x['path'] for x in json.loads(subprocess.check_output(['gh', 'api', f'repos/{DEPOT}/git/trees/main?recursive=1']))['tree']}
    if f"characters-{o.slug}" in vus: sys.exit(f'dossier déjà présent sur GitHub : characters-{o.slug}')
    solde = float(http('GET', 'https://rest.alpha.fal.ai/billing/user_balance', Authorization='Key ' + env['FAL_KEY'])); cout = PORTRAIT * len(p['personnages'])
    print(f"{w['name']} : {len(w['nodes'])} nœuds, {len(p['personnages'])} portrait(s) ≈ {cout:.2f} $, solde Fal {solde:.2f} $")
    if solde - cout < RESERVE: sys.exit(f'réserve de {RESERVE:.0f} $ protégée : arrêt')
    if not o.go: print('ESSAI réussi : rien écrit. Ajouter --go pour déployer.'); return
    with tempfile.TemporaryDirectory() as t:
        d = t + '/m'; subprocess.run(['gh', 'repo', 'clone', DEPOT, d, '--', '--depth=1', '--filter=blob:none', '--no-checkout', '-q'], check=True)
        git = lambda *c: subprocess.run(['git', '-C', d, *c], check=True)
        git('sparse-checkout', 'set', '--no-cone', '/personas.json'); git('checkout', '-q', 'main')
        ch = dossier(p, d, env['FAL_KEY']); git('add', '--sparse', *ch); git('commit', '-qm', f'Flotte : profil {o.slug}'); git('push', '-q', 'origin', 'main')
    i = http('POST', N8N + '/workflows', w, **H)['id']; r = http('GET', f'{N8N}/workflows/{i}', **H)
    print(f"CRÉÉ : {i} ({r['name']}), actif : {r['active']}")
    print(f"Reste : 1) chaîne YouTube + identifiant n8n sur les 2 nœuds YouTube, les activer, youtube_pret: true ; 2) chanson audio-{o.slug}/{p['episodes'][0]['id']}.mp3 ; 3) activer le workflow, puis l'horaire.")
if __name__ == '__main__': main()
