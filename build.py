"""Générateur de la maquette Les Glycines (bar restaurant, Neuville-les-Dames). Usage : python build.py <dossier-du-projet>
Contenus relevés le 03/12/2026 : page Facebook (logo, carte nov.-janv., vins, jeudis, horaires, e-mail), fiche Google (logo, photos du propriétaire depuis la reprise d'octobre 2025, avis), Dombes Tourisme (couverts).
Rien d'inventé."""
import os
import sys
OUT = sys.argv[1] if len(sys.argv) > 1 else "."
A = 'assets/'
PH = A + 'ph/'
V = 4  # cache : incrémenter à chaque changement de CSS ou JS
TEL, TELH = '04 74 45 10 46', 'tel:0474451046'
MAIL = 'sarl.lesglycines@gmail.com'
ADR = ('6 place de l’Ancienne Gare', '01400 Neuville-les-Dames')
FB = 'https://www.facebook.com/les.glycines.neuville/'
MAPS = 'https://www.google.com/maps/search/?api=1&query=Restaurant+Les+Glycines+Neuville-les-Dames'
HOR = [('Mardi, mercredi', '8 h 30 – 20 h'), ('Jeudi, vendredi', '8 h 30 – 15 h et 17 h – 23 h'), ('Samedi', '9 h – 23 h'), ('Dimanche, lundi', 'fermé')]
NAV = [('carte.html', 'La carte'), ('jeudis.html', 'Les jeudis'), ('venir.html', 'Réserver')]


def pill(t, href, cls='', arrow='↗', ext=False):
    x = ' target="_blank" rel="noopener"' if ext else ''
    return f'<a class="pill {cls}" href="{href}"{x}><span class="r"><span>{t}</span><span>{t}</span></span><b>{arrow}</b></a>'


def tile(src, cls='', style='', alt='', par=None, lazy=True):
    p = f' data-par="{par}" style="height:118%;width:100%"' if par else ''
    return f'<figure class="tile {cls}" style="{style}"><img src="{src}" alt="{alt}"{p}{" loading=lazy" if lazy else ""}></figure>'


def k(t, m='1.4rem'):
    return f'<span class="micro mute" style="display:block;margin-bottom:{m}">{t}</span>'


def logo(cls=''):
    return f'<span class="lgo {cls}" aria-hidden="true"><img src="{A}logo.png" alt=""><span><span class="wm">Les Glycines</span><small>Bar Restaurant</small></span></span>'


def head(title, desc, cur):
    def a(h, t, cls=''):
        return f'<a href="{h}"{" class="+cls if cls else ""}{" aria-current=page" if h == cur else ""}>{t}</a>'
    items = a('index.html', 'Accueil') + ''.join(a(h, t) for h, t in NAV) + a(TELH, 'Appeler', 'hl')
    return f'''<!doctype html>
<html lang="fr"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website">
<meta name="theme-color" content="#1b1a1d">
<meta name="robots" content="noindex, nofollow">
<link rel="icon" href="{A}logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;600;700&family=Montserrat:wght@600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{A}style.css?v={V}">
</head><body>
<div id="bar"></div>
<header class="top">
<a class="logo" href="index.html" aria-label="Les Glycines, accueil">{logo()}</a>
<nav class="nav" aria-label="Navigation principale"><button class="stop" type="button" aria-label="Fermer le menu"><span>MENU</span></button>{items}</nav>
<span class="side"><span class="open micro" data-open aria-live="polite"></span><a class="tel" href="{TELH}" aria-label="Appeler le {TEL}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z" fill="currentColor"/></svg><span>{TEL}</span></a></span>
<button class="burger" aria-label="Menu" aria-expanded="false"><i></i><i></i></button>
</header>
<main><div class="gly" aria-hidden="true"></div>'''


def foot():
    return f'''</main>
<footer><div class="wrap"><div class="fg">
<div>{logo('big')}<p>Bar restaurant dans le quartier de l’ancienne gare, à Neuville-les-Dames. Tout est fait maison.</p></div>
<div><h4 class="micro">Le restaurant</h4><ul><li><a href="carte.html">La carte</a></li><li><a href="carte.html#vins">Les vins</a></li><li><a href="jeudis.html">Les jeudis soir</a></li><li><a href="venir.html">Horaires et accès</a></li></ul></div>
<div><h4 class="micro">Contact</h4><ul><li><a href="{TELH}">{TEL}</a></li><li><a href="mailto:{MAIL}">{MAIL}</a></li><li><a href="{FB}" target="_blank" rel="noopener">Facebook</a></li></ul></div>
<div><h4 class="micro">Nous trouver</h4><ul><li>{ADR[0]}</li><li>{ADR[1]}</li><li>Du mardi au samedi</li></ul></div>
</div></div>
<div class="fw" aria-hidden="true">LES GLYCINES</div>
<div class="fb micro"><span class="pad">© Les Glycines</span><span class="pad">Maquette de site · Le Génie Numérique</span></div></footer>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"></script>
<script src="https://unpkg.com/lenis@1.1.13/dist/lenis.min.js"></script>
<script src="{A}main.js?v={V}"></script></body></html>'''


def cta(t='Une table <em>aux Glycines</em> ?'):
    return f'''<section class="sec cta"><div class="wrap">{k('Réservation conseillée', '1.6rem')}<h2 class="sp">{t}</h2>
<div class="row rv">{pill('Réserver par téléphone', TELH, 'blue')}{pill('Voir la carte', 'carte.html', 'ghost')}</div></div></section>'''


def pagehead(crumb, h1, lead, img, img2):
    return f'''<section class="ph"><div class="wrap"><div class="crumb micro"><a href="index.html">Accueil</a> / {crumb}</div><h1 class="sp">{h1}</h1><p class="lead rv">{lead}</p></div>{tile(PH + img + '.webp', lazy=False)}{tile(PH + img2 + '.webp', 'small', lazy=False)}</section>'''


def hours():
    return ''.join(f'<span><b>{j}</b> · {h}</span>' for j, h in HOR)


# carte novembre, décembre et janvier (Facebook, 19/11/2026)
MENUS = [
    ('Menu des Glycines', '26 €', [('Entrée', ['Salade de chèvre chaud et noix (végétarien)', 'Velouté de potimarrons, crème de chorizo']),
                                   ('Plat', ['Joues de porc au vin rouge, légumes oubliés', 'Fricassée de champignons des bois, œuf parfait et émulsion herbacée (végétarien)']),
                                   ('Dessert', ['Crème brûlée à la vanille de Madagascar', 'Nougat glacé'])]),
    ('Menu gourmand', '36 €', [('Entrée', ['Foie gras, chutney figues et mesclun (+ 4 €)', 'Fricassée de champignons des bois, œuf parfait et émulsion herbacée']),
                               ('Plat', ['Noix d’entrecôte, jus et légumes oubliés', 'Saint-jacques rôties, purée de panais et émulsion chorizo']),
                               ('Dessert', ['Crème brûlée à la vanille de Madagascar', 'Entremets poire et chocolat', 'Nougat glacé'])]),
    ('Menu grenouilles', '39 €', [('Entrée', ['Foie gras, chutney figues et mesclun (+ 4 €)', 'Saint-jacques rôties, purée de panais', 'Salade de chèvre chaud et noix', 'Fricassée de champignons des bois, œuf parfait et émulsion herbacée']),
                                  ('Plat', ['Cuisses de grenouilles à la persillade, mousseline de pomme de terre']),
                                  ('Dessert', ['Crème brûlée à la vanille de Madagascar', 'Entremets poire et chocolat', 'Nougat glacé'])]),
]
CARTE = [
    ('Entrées', [('Foie gras, chutney figue et brioche dorée', '18 €'), ('Salade de chèvre chaud (en plat : 17 €)', '9 €'), ('Fricassée de champignons des bois, œuf', '12 €'), ('Saint-jacques rôties, purée de panais', '15 €')]),
    ('Plats', [('Joue de porc au vin rouge, légumes oubliés', '18 €'), ('Fricassée de champignons des bois, œuf parfait et émulsion herbacée', '18 €'), ('Noix d’entrecôte, jus et légumes oubliés', '26 €'),
               ('Saint-jacques rôties, purée de panais et émulsion chorizo', '22 €'), ('Cuisses de grenouilles à la persillade, mousseline de pomme de terre', '26 €')]),
    ('Desserts', [('Nougat glacé', '7 €'), ('Crème brûlée à la vanille de Madagascar', '7 €'), ('Entremets chocolat et poire', '9 €')]),
]
VINS = [
    ('Rouges', [('Côtes du Rhône, 12 cl · 50 cl', '3 € · 12 €'), ('La Borie Blanche, Minervois', '22 €'), ('Côtes du Rhône, J. Denuzière 2023', '27 €'), ('Bordeaux, Graves d’Ardonneau 2020', '29 €'), ('Saint-Amour, Domaine Berthier 2023', '30 €'),
                ('Pinot noir Bourgogne, Nuiton-Beaunoy', '32 €'), ('Vacqueyras, Domaine de la Verde', '35 €'), ('Manicle 2024, Cuvée des Rocailles', '35 €')]),
    ('Blancs', [('Chardonnay, 12 cl · 50 cl', '3 € · 12 €'), ('Viognier, Pennautier', '26 €'), ('Chardonnay du Bugey, Caveau Bugiste', '24 €'), ('Saint-Véran', '27 €'), ('Chablis, La Chablisienne', '31 €'), ('Manicle 2024, Cuvée des Éboulis', '35 €')]),
    ('Rosés et bulles', [('Rosé d’été', '19 €'), ('Gamay rosé, Caveau Bugiste', '23 €'), ('Champagne Cheurlin-Dangin, 12 cl · 75 cl', '9 € · 50 €')]),
]
JEUDIS = [('3 décembre', 'Couscous du chef, dessert au choix', '19 €'), ('26 novembre', 'Soirée burger', '17 €'), ('19 novembre', 'Soirée beaujolais', '19 €'), ('12 novembre', 'Tête de veau', '23 €'),
          ('29 octobre', 'Burger raclette ou burger des Glycines', '17 €'), ('22 octobre', 'Couscous des Glycines, 4 viandes', '18,50 €'), ('15 octobre', 'Choucroute au champagne', '18,50 €'), ('8 octobre', 'Bréchets à la persillade', '23 €'), ('10 septembre', 'Paëlla du chef', '18 €')]
AVIS = [('Mininouper S', 'Mai 2026', 'Une terrasse ombragée par une magnifique glycine… […] L’endroit est clair, moderne et chaleureux.'),
        ('François', 'Mai 2026', 'Nous sommes issus du milieu hôtelier et nous pouvons dire que le rapport qualité-prix est bien au dessus de la moyenne.'),
        ('Sandrine', 'Septembre 2026', 'Cuisine très bonne et copieuse. […] Le serveur très sympa. Merci. Je recommande cette adresse'),
        ('Nej ifer', 'Octobre 2025', 'Nouveau souffle pour ce restaurant de village avec ses nouveaux propriétaires et quel plaisir !'),
        ('Michel', '2026', 'Un endroit très agréable où l’on mange avec gourmandise et les menus sont très abordables'),
        ('Christian, Paulette', 'Mai 2026', 'Très bon accueil et les cuisses de grenouilles super')]


def menus():
    r = ''
    for n, p, parts in MENUS:
        r += f'<div class="menu rv"><h3>{n}</h3><b>{p}</b><p class="mute">Mise en bouche</p>' + ''.join(f'<h4>{t}</h4><ul>' + ''.join(f'<li>{x}</li>' for x in its) + '</ul>' for t, its in parts) + '</div>'
    return f'<div class="menus m3">{r}</div>'


def dishes(data, cls):
    tabs = ''.join(f'<button{" class=on" if i == 0 else ""} data-f="{c}">{c}</button>' for i, (c, _) in enumerate(data))
    rows = ''.join(f'<div class="dish {cls}{"" if c == data[0][0] else " hide"}" data-c="{c}"><h3>{n}</h3><b>{p}</b></div>' for c, its in data for n, p in its)
    return f'<div class="flt" data-t=".{cls}">{tabs}</div><div class="dishes">{rows}</div>'


def pages():
    P = {}
    ht = ''.join(f'<figure class="tile {c}"><div class="fl"><div class="in"><img src="{PH}{f}.webp" alt=""></div></div></figure>' for c, f in
                 [('t1', 'tataki'), ('t2', 'poisson'), ('t3', 'tarte-fraises'), ('t4', 'saint-jacques'), ('t5', 'viande-rosee'), ('t6', 'volaille'), ('t7', 'champignons')])
    stack = ''.join(tile(f'{PH}{f}.webp') for f in ['assiette-chef', 'tataki', 'poisson', 'saint-jacques', 'volaille', 'asperges', 'tarte-fraises', 'meringue'])
    wi = ['tataki', 'viande-rosee', 'tarte-fraises', 'poisson', 'asperges', 'saint-jacques', 'champignons', 'volaille', 'tartare', 'betterave', 'meringue', 'assiette-chef']
    wall = ''.join(tile(f'{PH}{wi[(i * 5) % len(wi)]}.webp') for i in range(54))
    items = [('carte.html', '01', 'Grenouilles', 'À la persillade, mousseline de pomme de terre.', 'assiette-chef', 'Menu 39 €'),
             ('carte.html', '02', 'Les menus', 'Menu des Glycines, menu gourmand.', 'viande-rosee', '26 € et 36 €'),
             ('jeudis.html', '03', 'Les jeudis', 'Un plat à thème, chaque jeudi soir.', 'tartare', 'dès 17 €'),
             ('venir.html', '04', 'Le bar', 'Un café le matin, un verre le soir.', 'verrine', 'Du mardi au samedi')]
    pl = ''.join(f'<a href="{h}"><span class="micro mute">{n}</span><span class="nm">{t}</span><span class="d">{d}<b>{b}</b></span></a>' for h, n, t, d, _, b in items)
    prev = ''.join(tile(f'{PH}{it[4]}.webp', 'on' if i == 0 else '') for i, it in enumerate(items))
    track = ''.join(f'<figure class="tile"><img src="{PH}{f}.webp" alt="{l}" loading="lazy"><span class="tag">{l}</span></figure>' for f, l in
                    [('tataki', 'Tataki'), ('volaille', 'Volaille'), ('asperges', 'Asperges'), ('tartare', 'Tartare, frites maison'), ('tarte-fraises', 'Tarte aux fraises'), ('champignons', 'Champignons')])
    mq = ''.join(f'<span>{x}</span>' for x in ['Fait maison', 'Grenouilles', 'Terrasse', 'Menu du jour', 'Jeudis à thème', 'Bar'] * 2)
    avis = '<div class="avis">' + ''.join(f'<blockquote class="rv"><p>« {t} »</p><cite class="micro mute">{n} · avis Google · {d}</cite></blockquote>' for n, d, t in AVIS) + '</div>'
    P['index.html'] = head('Les Glycines — Bar restaurant à Neuville-les-Dames', f'Les Glycines, bar restaurant fait maison à Neuville-les-Dames : grenouilles, menus de saison, jeudis à thème, terrasse. Réservation au {TEL}.', 'index.html') + f'''
<section class="hero">
<div class="cap micro c1"><b>Bar restaurant</b>tout est fait maison</div>
<div class="cap micro c2"><b>Neuville-les-Dames</b>quartier de l’ancienne gare</div>
<div class="cap micro c3"><b>Du mardi</b>au samedi</div>
<div class="go">{pill('Réserver', TELH)}</div>
{ht}
<p class="para">Les grenouilles, la terrasse et le chef Flo en cuisine.</p>
<h1 class="word">LES GLYCINES</h1>
</section>
<div class="mq" aria-hidden="true"><div>{mq}</div></div>
<section class="sec"><div class="wrap fin"><div>{k('En ce moment')}<h2 class="sp">La carte <em>d’hiver</em></h2>
<p class="lead rv" style="margin:1.4rem 0 2rem">Saint-jacques rôties, joues de porc au vin rouge, champignons des bois, nougat glacé : la carte de novembre, décembre et janvier est là.</p>
<ul class="checks rv" style="margin-bottom:2rem"><li><span><b>Le midi, du mardi au vendredi</b> : menu du jour.</span></li><li><span><b>Vendredi soir, samedi midi et soir</b> : la carte.</span></li><li><span><b>En semaine</b> : la carte aussi, sur réservation 2 jours à l’avance.</span></li></ul>{pill('Voir la carte', 'carte.html', 'blue')}</div>{tile(PH + 'saint-jacques.webp', '', par=8, alt='Assiette du chef, dressée sur une assiette noire')}</div></section>
<section class="story"><span class="micro mute m3">Par le chef Flo</span>
<h2><span class="w">Tout</span> <span class="w">est</span> <span class="w"><em>fait</em></span> <span class="w"><em>maison</em></span></h2>
<div class="stack">{stack}</div>
<p class="micro mute m1">De la mise en bouche au dessert.</p></section>
<section class="wall"><div class="grid">{wall}</div><div class="mid"><span class="micro mute">Entrées · plats · desserts</span><h2>Les <em>assiettes</em></h2>{pill('Voir la carte', 'carte.html', 'blue')}</div></section>
<section class="sec" id="services"><div class="wrap">{k('Midi et soir')}<h2 class="sp" style="margin-bottom:clamp(2rem,5vw,4rem)">Vous venez <em>pour quoi ?</em></h2>
<div class="plist">{pl}</div></div><div class="prev">{prev}</div></section>
<section class="hz"><div class="pin"><div class="wrap top2"><div>{k('À table', '1.2rem')}<h2>Dans <em>vos assiettes</em></h2></div>{pill('La carte', 'carte.html')}</div>
<div class="track">{track}</div></div></section>
<section class="sec"><div class="wrap">{k('Ce qu’en disent nos clients')}<h2 class="sp">Un nouveau <em>souffle</em></h2>
<div class="cnt rv"><div><b data-to="209">0</b><span>avis Google, note de 4,4 sur 5</span></div><div><b data-to="50">0</b><span>couverts, dans 2 salles</span></div><div><b data-to="30">0</b><span>couverts en terrasse</span></div></div>
<p class="note" style="margin:1.4rem 0 3rem">Chiffres relevés le 03/12/2026 (Google, Dombes Tourisme), à confirmer avec le restaurant.</p>{avis}<p class="note">Extraits d’avis Google publiés.</p></div></section>
{cta()}''' + foot()

    P['carte.html'] = head('La carte — Les Glycines, Neuville-les-Dames', 'Menus à 26, 36 et 39 €, grenouilles à la persillade, carte et vins : la carte d’hiver des Glycines, à Neuville-les-Dames.', 'carte.html') + pagehead('La carte', 'La carte <em>d’hiver</em>', 'Novembre, décembre et janvier. Servie le vendredi soir, le samedi midi et soir, et en semaine sur réservation 2 jours à l’avance.', 'viande-rosee', 'saint-jacques') + f'''
<section class="sec"><div class="wrap">{k('Les menus', '1.2rem')}<h2 class="sp" style="margin-bottom:clamp(2.6rem,5vw,4rem)">Trois <em>menus</em></h2>{menus()}<p class="note">Supplément fromage blanc ou sec : 3 €.</p></div></section>
<section class="sec" style="padding-top:0"><div class="wrap">{k('À la carte', '1.2rem')}<h2 class="sp">Choisissez <em>votre plat</em></h2>{dishes(CARTE, 'dp')}</div></section>
<section class="sec" id="vins" style="padding-top:0"><div class="wrap">{k('La cave', '1.2rem')}<h2 class="sp">Les <em>vins</em></h2>{dishes(VINS, 'dv')}
<p class="note">Carte et prix publiés par le restaurant le 19/11/2026, à confirmer. L’abus d’alcool est dangereux pour la santé, à consommer avec modération.</p></div></section>''' + cta() + foot()

    jl = ''.join(f'<div class="rv"><span class="micro mute">Jeudi {d}</span><h3>{t}</h3><b>{p}</b></div>' for d, t, p in JEUDIS)
    P['jeudis.html'] = head('Les jeudis à thème — Les Glycines, Neuville-les-Dames', 'Couscous, burger, tête de veau, paëlla : chaque jeudi soir, un menu à thème aux Glycines, à Neuville-les-Dames.', 'jeudis.html') + pagehead('Les jeudis', 'Jeudi soir, <em>on change</em>', 'Chaque jeudi soir, le chef prépare un menu à thème. Pensez à réserver.', 'tartare', 'tarte-fraises') + f'''
<section class="sec"><div class="wrap">{k('Automne 2026', '1.2rem')}<h2 class="sp" style="margin-bottom:clamp(2rem,5vw,3.4rem)">Au <em>menu</em></h2><div class="jeu">{jl}</div><p class="note">Menus publiés par le restaurant sur Facebook. Les prochaines dates s’ajoutent ici.</p></div></section>''' + cta('On réserve <em>jeudi ?</em>') + foot()

    P['venir.html'] = head('Réserver, horaires et accès — Les Glycines', f'Les Glycines, {ADR[0]}, {ADR[1]}. Ouvert du mardi au samedi. Réservation au {TEL}.', 'venir.html') + pagehead('Réserver', 'On vous <em>attend</em>', 'Place de l’Ancienne Gare, à Neuville-les-Dames. Parking gratuit, terrasse, chiens acceptés.', 'asperges', 'tataki') + f'''
<section class="sec"><div class="wrap split"><div>{k('Réserver', '1.2rem')}<h2 class="sp">Un appel <em>suffit</em></h2>
<div class="contactline rv" style="margin-top:2rem"><a href="{TELH}">{TEL}</a><a href="mailto:{MAIL}">{MAIL}</a></div>
<p class="lead rv" style="margin-top:1.6rem">{ADR[0]}<br>{ADR[1]}</p>
<div class="row rv" style="display:flex;gap:10px;flex-wrap:wrap;margin-top:2rem">{pill('Itinéraire', MAPS, 'blue', ext=True)}{pill('Facebook', FB, 'ghost', ext=True)}</div></div>
<div class="rv">{k('Horaires', '1.2rem')}<div class="hor big">{hours()}<span class="open micro" data-open></span></div><p class="note">Horaires publiés par le restaurant le 28/08/2026, à confirmer.</p></div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap split"><div>{k('Bon à savoir', '1.2rem')}<h2 class="sp">On vous <em>accueille</em></h2></div>
<ul class="checks rv"><li><span><b>Terrasse</b> de 30 couverts.</span></li><li><span><b>Accès en fauteuil roulant</b> : entrée, tables et toilettes.</span></li><li><span><b>Menu enfant</b> et plats végétariens.</span></li><li><span><b>Titres restaurant</b> et cartes bancaires acceptés.</span></li></ul></div></section>''' + cta() + foot()
    return P


for n, v in pages().items():
    open(os.path.join(OUT, n), 'w', encoding='utf-8').write(v)
print('ok')
