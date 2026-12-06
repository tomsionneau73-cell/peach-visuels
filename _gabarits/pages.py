import os, asyncio
from playwright.async_api import async_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)

def page(name, w, h, body, extra_css=''):
    html = f"""<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="base.css">
<style>:root{{--w:{w}px;--h:{h}px}} {extra_css}</style></head><body>{body}</body></html>"""
    p = os.path.join(HERE, name + '.html'); open(p, 'w').write(html); return name, w, h

P = []
ARROW = '<svg width="{w}" height="{h}" viewBox="0 0 100 60" style="position:absolute;{pos}"><path d="{d}" fill="none" stroke="{c}" stroke-width="4" stroke-linecap="round"/><path d="{hd}" fill="none" stroke="{c}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>'

# ---------- A. L'équipe 1/3 — Tom (éditorial magazine) ----------
P.append(page('A_equipe_tom', 1080, 1350, """
<div class="abs" style="inset:0;background:var(--cream)"></div>
<div class="abs" style="left:48px;top:150px;width:984px;height:1000px;overflow:hidden">
  <img class="cover" src="img/tom_portrait.jpg" style="object-position:50% 25%;filter:saturate(1.05) contrast(1.04)">
  <div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(3,34,76,0) 45%,rgba(3,34,76,.85) 100%)"></div>
</div>
<div class="abs" style="left:48px;right:48px;top:44px;display:flex;justify-content:space-between;align-items:flex-end;border-bottom:3px solid var(--navy);padding-bottom:14px">
  <div style="font-weight:900;font-size:64px;letter-spacing:-2px;color:var(--navy);line-height:.8">L’ÉQUIPE</div>
  <div style="text-align:right;font-weight:600;font-size:19px;letter-spacing:3px;color:var(--navy);line-height:1.35">ILS SONT TROIS<br><span style="color:var(--peach-d,#E8875A)">PORTRAIT 1/3</span></div>
</div>
<div class="abs" style="left:96px;bottom:200px;width:900px;color:var(--cream)">
  <div style="font-family:Serif;font-style:italic;font-size:46px;line-height:1;color:var(--peach);margin-bottom:6px">Au micro depuis 2016.</div>
  <div style="font-weight:900;font-size:170px;line-height:.85;letter-spacing:-6px">TOM</div>
  <div style="font-weight:600;font-size:26px;letter-spacing:3px;margin-top:14px">DIRECTEUR EXÉCUTIF · RELATION CLIENT</div>
</div>
<div class="abs" style="left:48px;right:48px;bottom:44px;display:flex;justify-content:space-between;align-items:center;color:var(--navy)">
  <div style="font-weight:600;font-size:20px;letter-spacing:3px">PEACH PRODUCTION · BORDEAUX</div>
  <img src="img/LOGO_BLEU_PEACH_PROD.svg" style="height:58px">
</div>
<div class="abs" style="right:84px;top:182px;width:170px;height:170px;border-radius:50%;background:var(--peach);display:flex;align-items:center;justify-content:center;transform:rotate(12deg);text-align:center;font-weight:900;font-size:23px;line-height:1.1;color:var(--navy);box-shadow:0 6px 18px rgba(0,0,0,.25)">C’EST LUI<br>QUI VOUS<br>RÉPOND</div>
"""))

# ---------- B. En chantier — collage / scrapbook (carrousel) ----------
P.append(page('B1_chantier', 1080, 1350, f"""
<div class="abs paper grain" style="inset:0"></div>
<div class="abs" style="left:70px;top:70px;transform:rotate(-3deg)">
  <div style="background:var(--navy);color:var(--cream);font-weight:900;font-size:118px;letter-spacing:-4px;padding:6px 26px 14px;line-height:1">EN CHANTIER</div>
  <div class="hand" style="font-size:52px;color:var(--rust);margin:10px 0 0 18px">avant le show, côté coulisses</div>
</div>
<div class="polaroid" style="left:60px;top:400px;width:520px;height:700px;transform:rotate(-5deg)"><img src="img/projo.jpg" style="object-position:50% 40%"><div class="hand" style="position:absolute;bottom:14px;left:22px;font-size:40px">projos : on vise juste</div></div>
<div class="polaroid" style="left:520px;top:470px;width:500px;height:640px;transform:rotate(4deg)"><img src="img/fogfill.jpg" style="object-position:35% 50%"><div class="hand" style="position:absolute;bottom:14px;left:22px;font-size:40px">le plein de fumée, fait.</div></div>
<div class="tape" style="left:200px;top:378px;width:200px;transform:rotate(-12deg)"></div>
<div class="tape" style="left:680px;top:448px;width:180px;transform:rotate(6deg)"></div>
<img src="img/PEACH_ORANGE.svg" class="abs" style="right:60px;top:70px;width:120px;transform:rotate(14deg)">
<div class="hand abs" style="left:110px;bottom:60px;font-size:46px">glisse pour voir l'envers du décor →</div>
"""))
for i,(img,pos,cap,rot) in enumerate([('spark2','50% 45%','Quelques secondes d’étincelles…<br>et beaucoup de réglages avant.',-3),('fogred','50% 30%','La fumée, c’est comme le sel :<br>la bonne dose ou rien.',2),('show_blue','50% 30%','Et le soir venu…<br>place au spectacle.',-2)]):
    w,h=(860,980) if img!='show_blue' else (860,980)
    top=150
    P.append(page(f'B{i+2}_chantier',1080,1350,f"""
<div class="abs paper grain" style="inset:0"></div>
<div class="polaroid" style="left:{(1080-w)//2}px;top:{top}px;width:{w}px;height:{h}px;transform:rotate({rot}deg)"><img src="img/{img}.jpg" style="object-position:{pos}"></div>
<div class="tape" style="left:{(1080-w)//2+60}px;top:{top-22}px;width:230px;transform:rotate(-9deg)"></div>
<div class="tape" style="right:{(1080-w)//2+50}px;top:{top-18}px;width:200px;transform:rotate(7deg)"></div>
<div class="hand abs" style="left:110px;bottom:90px;font-size:58px;transform:rotate(-1.5deg)">{cap}</div>
<div class="abs" style="right:70px;bottom:70px;font-weight:900;font-size:22px;letter-spacing:4px;color:var(--rust)">EN CHANTIER · {i+2}/4</div>
"""))

# ---------- C. Dans la boîte à concepts — Blind Test (graphique Peach) ----------
TAG = '<div style="display:inline-block;background:var(--peach);color:var(--navy);font-weight:800;font-size:22px;letter-spacing:3px;padding:10px 20px;border-radius:40px">DANS LA BOÎTE À CONCEPTS · N°01</div>'
P.append(page('C1_concept', 1080, 1350, f"""
<div class="abs" style="inset:0;background:var(--navy)"></div>
<div class="abs" style="left:70px;top:70px">{TAG}</div>
<div class="abs" style="left:70px;top:150px;right:70px;height:760px;border-radius:44px;overflow:hidden">
  <img class="cover" src="img/tom_laugh.jpg" style="object-position:50% 30%">
</div>
<img src="img/PEACH_ORANGE.svg" class="abs" style="left:820px;top:820px;width:200px;transform:rotate(-10deg)">
<div class="abs" style="left:70px;top:950px;color:var(--cream);font-weight:900;font-size:150px;letter-spacing:-6px;line-height:.82">BLIND<br><span style="color:var(--peach)">TEST</span></div>
<div class="abs" style="right:70px;bottom:80px;color:var(--cream);font-weight:600;font-size:26px;text-align:right;line-height:1.3">Comment on le joue<br>chez Peach <span style="color:var(--peach)">→</span></div>
"""))
P.append(page('C2_concept', 1080, 1350, f"""
<div class="abs" style="inset:0;background:var(--peach)"></div>
<div class="abs" style="left:80px;top:90px;right:80px;color:var(--navy)">
  <div style="font-weight:900;font-size:104px;letter-spacing:-4px;line-height:.9">PAS JUSTE<br>DES EXTRAITS<br>À DEVINER.</div>
  <div style="font-family:Serif;font-style:italic;font-size:54px;line-height:1.1;margin-top:40px;max-width:860px">Un vrai show musical, rythmé, où les équipes s'affrontent à coups de refrains et de souvenirs.</div>
</div>
<div class="abs" style="left:80px;right:80px;bottom:100px;display:flex;gap:24px">
  {''.join(f'<div style="flex:1;background:var(--navy);color:var(--cream);border-radius:28px;padding:30px 28px"><div style="font-weight:900;font-size:58px;color:var(--peach);line-height:1">{a}</div><div style="font-weight:600;font-size:24px;margin-top:10px;line-height:1.25">{b}</div></div>' for a,b in [('30 min','à 2 h de jeu'),('15 → 500','participants (ou plus)'),('0','matériel à prévoir : on arrive avec tout')])}
</div>
"""))
P.append(page('C3_concept', 1080, 1350, f"""
<div class="abs" style="inset:0;background:var(--cream)"></div>
<div class="abs" style="left:80px;top:90px;color:var(--navy);font-weight:900;font-size:40px;letter-spacing:4px">LES MANCHES QUI<br>CHANGENT TOUT</div>
{''.join(f'<div class="abs" style="left:80px;right:80px;top:{y}px;display:flex;align-items:center;gap:36px;border-top:3px solid var(--navy);padding-top:28px"><div style="font-weight:900;font-size:120px;color:var(--peach);width:150px;line-height:.8;-webkit-text-stroke:3px var(--navy)">{n}</div><div><div style="font-weight:900;font-size:64px;color:var(--navy);letter-spacing:-2px;line-height:1">{t}</div><div style="font-family:Serif;font-style:italic;font-size:38px;color:var(--rust);margin-top:6px">{d}</div></div></div>' for y,n,t,d in [(300,'01','REVERSE','les morceaux joués à l’envers'),(620,'02','CONNU / PAS CONNU','tout le monde a son avis'),(940,'03','IA STORY','on vous laisse la surprise')])}
"""))
P.append(page('C4_concept', 1080, 1350, f"""
<div class="abs" style="inset:0;background:var(--navy)"></div>
<div class="abs" style="left:0;top:0;width:540px;height:1350px;overflow:hidden"><img class="cover" src="img/laptop.jpg" style="object-position:40% 50%"></div>
<div class="abs" style="left:610px;top:120px;right:70px;color:var(--cream)">
  <div style="font-weight:900;font-size:76px;line-height:.92;letter-spacing:-2px">On arrive<br>avec <span style="color:var(--peach)">tout.</span></div>
  <div style="font-family:Serif;font-style:italic;font-size:40px;line-height:1.15;margin-top:34px;color:var(--butter)">Animateur, sono, micro et questions. Vous, vous ouvrez les portes.</div>
</div>
<div class="abs" style="left:610px;right:70px;bottom:90px;color:var(--cream)">
  <div style="font-weight:600;font-size:22px;letter-spacing:3px;color:var(--peach)">POUR QUI ?</div>
  <div style="font-weight:800;font-size:36px;line-height:1.3;margin-top:12px">Bars, restaurants,<br>soirées privées,<br>entreprises.</div>
  <div style="font-weight:600;font-size:22px;margin-top:40px;opacity:.85">Bordeaux · Gironde · Landes</div>
  <img src="img/LOGO_ORANGE_PEACH_PROD.svg" style="height:64px;margin-top:40px">
</div>
"""))

# ---------- D. Story Avant / Après (collage) ----------
P.append(page('D_story_avantapres', 1080, 1920, """
<div class="abs paper grain" style="inset:0"></div>
<div class="abs" style="left:70px;top:150px;font-weight:900;font-size:120px;letter-spacing:-4px;color:var(--navy);line-height:.85">AVANT<br><span style="color:var(--rust)">/ PENDANT</span></div>
<div class="polaroid" style="left:90px;top:470px;width:900px;height:600px;transform:rotate(-3deg)"><img src="img/salon.jpg" style="object-position:40% 55%"></div>
<div class="polaroid" style="left:90px;top:1120px;width:900px;height:600px;transform:rotate(2deg)"><img src="img/spectacle_salon2.jpg" style="object-position:40% 35%"></div>
<div class="tape" style="left:420px;top:448px;width:240px;transform:rotate(-6deg)"></div>
<div class="tape" style="left:430px;top:1098px;width:240px;transform:rotate(5deg)"></div>
<div class="hand abs" style="left:150px;top:1000px;font-size:64px;transform:rotate(-3deg)">le décor, vide</div>
<div class="hand abs" style="left:150px;top:1650px;font-size:64px;color:var(--rust);transform:rotate(2deg)">le spectacle ✨</div>
<img src="img/PEACH_ORANGE.svg" class="abs" style="right:80px;top:150px;width:150px;transform:rotate(12deg)">
<div class="abs" style="left:90px;right:90px;bottom:70px;background:var(--navy);color:var(--cream);border-radius:26px;padding:22px 30px;font-weight:800;font-size:30px;line-height:1.25">La réponse : on le retrouve dans <span style="color:var(--peach)">Nous</span> et dans <span style="color:var(--peach)">Mes Amours, Mes Amis, Mes Écrits</span>.</div>
"""))

# ---------- E. Story Devine ce qu'on prépare (collage) ----------
P.append(page('E_story_devine', 1080, 1920, """
<div class="abs" style="inset:0;background:var(--navy)"></div>
<div class="abs" style="left:60px;right:60px;top:540px;height:820px;overflow:hidden;transform:rotate(-2deg);clip-path:polygon(0 3%,8% 0,20% 2%,33% 0,47% 3%,60% 0,74% 2%,88% 0,100% 3%,98% 50%,100% 97%,86% 100%,72% 97%,58% 100%,44% 97%,30% 100%,16% 98%,0 100%,2% 50%)">
  <img class="cover" src="img/decor3.jpg" style="object-position:55% 45%;filter:saturate(.95) contrast(1.05)">
</div>
<div class="abs" style="left:70px;top:170px;color:var(--cream);font-weight:900;font-size:112px;letter-spacing:-4px;line-height:.86">DANS QUEL<br>SPECTACLE<br><span style="color:var(--peach)">EST CE SALON ?</span></div>
<div class="hand abs" style="left:90px;top:1420px;font-size:70px;color:var(--butter);transform:rotate(-2deg)">indice : il y en a deux 👀</div>
<div class="abs" style="left:90px;bottom:200px;color:var(--cream);font-weight:600;font-size:30px;letter-spacing:2px;opacity:.85">RÉPONSE EN STORY DANS 2 JOURS</div>
"""))

# ---------- F. Story Joue avec nous (graphique) ----------
P.append(page('F_story_joue', 1080, 1920, """
<div class="abs" style="inset:0;background:var(--peach)"></div>
<div class="abs" style="left:70px;top:150px;display:inline-block;background:var(--navy);color:var(--peach);font-weight:800;font-size:28px;letter-spacing:4px;padding:12px 24px;border-radius:40px">JOUE AVEC NOUS</div>
<div class="abs" style="left:70px;right:70px;top:330px;color:var(--navy)">
  <div style="font-family:Serif;font-style:italic;font-size:64px;line-height:1">Juge tes potes, version story :</div>
  <div style="font-weight:900;font-size:118px;letter-spacing:-4px;line-height:.9;margin-top:40px">LEQUEL DE<br>TES POTES<br>EST LE PLUS<br>SUSCEPTIBLE<br>DE PLEURER<br>À UN MARIAGE ?</div>
</div>
<div class="abs" style="left:70px;right:70px;bottom:260px;height:150px;border:5px dashed var(--navy);border-radius:30px;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:34px;color:var(--navy);letter-spacing:2px">ENVOIE-LUI CETTE STORY 👀</div>
<img src="img/PEACH_BLEU.svg" class="abs" style="right:80px;top:130px;width:120px;transform:rotate(10deg)">
"""))

# ---------- G. LinkedIn — éditorial ----------
P.append(page('G_linkedin', 1080, 1350, """
<div class="abs" style="inset:0;background:var(--cream)"></div>
<div class="abs" style="left:70px;top:70px;right:70px;display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid var(--navy);padding-bottom:16px">
  <div style="font-weight:800;font-size:22px;letter-spacing:4px;color:var(--navy)">CE QUE LA SALLE NOUS A APPRIS</div>
  <div style="font-weight:800;font-size:22px;letter-spacing:4px;color:var(--rust)">N°01</div>
</div>
<div class="abs" style="right:0;top:150px;width:450px;height:1060px;overflow:hidden;background:var(--peach)">
  <img src="img/tom_talk_cut.png" style="position:absolute;left:-90px;bottom:0;width:620px">
</div>
<div class="abs" style="left:70px;top:230px;width:500px;color:var(--navy)">
  <div style="font-family:Serif;font-size:120px;line-height:.6;color:var(--peach)">“</div>
  <div style="font-family:Serif;font-size:62px;line-height:1.03;letter-spacing:-1px">Le meilleur moment d'une soirée n'est presque jamais celui qu'on avait <em style="color:var(--rust)">prévu.</em></div>
  <div style="font-weight:600;font-size:24px;line-height:1.4;margin-top:40px;color:var(--ink)">C'est celui où quelqu'un qui n'avait rien dit éclate de rire — et où toute la table se retourne.</div>
</div>
<div class="abs" style="left:70px;bottom:70px;display:flex;align-items:center;gap:24px">
  <img src="img/LOGO_BLEU_PEACH_PROD.svg" style="height:58px">
</div>
<div class="abs" style="left:70px;bottom:150px;font-weight:600;font-size:20px;line-height:1.5;letter-spacing:3px;color:var(--rust)">ANIMATION · TEAM BUILDING<br>SPECTACLES · TECHNIQUE</div>
"""))

async def render():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        for name, w, h in P:
            pg = await b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=1)
            await pg.goto('file://' + os.path.join(HERE, name + '.html'))
            await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
            await pg.screenshot(path=os.path.join(OUT, name + '.jpg'), type='jpeg', quality=92)
            await pg.close()
        await b.close()
asyncio.run(render())
print([p[0] for p in P])
