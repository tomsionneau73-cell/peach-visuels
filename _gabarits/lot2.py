import os, asyncio
from playwright.async_api import async_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out2'); os.makedirs(OUT, exist_ok=True)
P = []
def page(name, w, h, body):
    html = f'<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="base.css"><style>:root{{--w:{w}px;--h:{h}px}} .emo{{font-family:"Noto Color Emoji"}}</style></head><body>{body}</body></html>'
    open(os.path.join(HERE, name + '.html'), 'w').write(html); P.append((name, w, h))

# ---------- H. Dans la boîte à concepts N°02 : Crazy Bingo ----------
TAG = '<div style="display:inline-block;background:var(--peach);color:var(--navy);font-weight:800;font-size:22px;letter-spacing:3px;padding:10px 20px;border-radius:40px">DANS LA BOÎTE À CONCEPTS · N°02</div>'
page('H1_bingo', 1080, 1350, f"""
<div class="abs" style="inset:0;background:var(--navy)"></div>
<div class="abs" style="left:70px;top:70px">{TAG}</div>
<div class="abs" style="left:70px;top:150px;right:70px;height:760px;border-radius:44px;overflow:hidden">
  <img class="cover" src="img/tom_neon.jpg" style="object-position:50% 28%">
</div>
<img src="img/PEACH_ORANGE.svg" class="abs" style="left:820px;top:820px;width:200px;transform:rotate(-10deg)">
<div class="abs" style="left:70px;top:950px;color:var(--cream);font-weight:900;font-size:150px;letter-spacing:-6px;line-height:.82">CRAZY<br><span style="color:var(--peach)">BINGO</span></div>
<div class="abs" style="right:70px;bottom:80px;color:var(--cream);font-weight:600;font-size:26px;text-align:right;line-height:1.3">Comment on le joue<br>chez Peach <span style="color:var(--peach)">→</span></div>
""")
page('H2_bingo', 1080, 1350, """
<div class="abs" style="inset:0;background:var(--peach)"></div>
<div class="abs" style="left:80px;top:100px;right:80px;color:var(--navy)">
  <div style="font-weight:900;font-size:112px;letter-spacing:-4px;line-height:.9">UN BINGO.<br>MAIS PAR<br>ÉQUIPES.</div>
  <div style="font-family:Serif;font-style:italic;font-size:56px;line-height:1.1;margin-top:46px;max-width:900px">Pour cocher une case de la grille, il faut réussir une épreuve. La première équipe qui la remplit crie…</div>
</div>
<div class="abs" style="left:80px;bottom:110px;background:var(--navy);color:var(--peach);font-weight:900;font-size:150px;letter-spacing:-5px;line-height:1;padding:10px 40px 24px;border-radius:30px;transform:rotate(-3deg)">BINGO !</div>
""")
EP = [('01','TAPIS ROUGE','le défilé'),('02','LE MAX','un max de mots, un minimum de temps'),('03','LA CHORÉE DE L’ANNÉE','tout le monde danse'),
      ('04','LES ARTISTES','à vos crayons'),('05','C’EST QUEL FILM ?','le blind test des musiques de films'),('06','QUESTIONS POUR UN VAINQUEUR','la culture G')]
cells = ''.join(f'<div style="background:#fff;border:3px solid var(--navy);border-radius:26px;padding:26px 26px 22px;display:flex;flex-direction:column;justify-content:space-between"><div style="font-weight:900;font-size:64px;color:var(--peach);-webkit-text-stroke:2px var(--navy);line-height:.9">{n}</div><div><div style="font-weight:900;font-size:34px;color:var(--navy);line-height:1;letter-spacing:-1px">{t}</div><div style="font-family:Serif;font-style:italic;font-size:28px;color:var(--rust);margin-top:8px;line-height:1.05">{d}</div></div></div>' for n,t,d in EP)
page('H3_bingo', 1080, 1350, f"""
<div class="abs" style="inset:0;background:var(--cream)"></div>
<div class="abs" style="left:70px;top:80px;right:70px;color:var(--navy);font-weight:900;font-size:58px;letter-spacing:-2px;line-height:.95">6 ÉPREUVES<br>POUR REMPLIR LA GRILLE</div>
<div class="abs" style="left:70px;right:70px;top:300px;bottom:80px;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr);gap:22px">{cells}</div>
""")
page('H4_bingo', 1080, 1350, """
<div class="abs" style="inset:0;background:var(--navy)"></div>
<div class="abs" style="left:80px;top:100px;right:80px;color:var(--cream)">
  <div style="font-weight:900;font-size:88px;letter-spacing:-3px;line-height:.92">Pour qui ?<br><span style="color:var(--peach)">Pour tout le monde.</span></div>
  <div style="font-family:Serif;font-style:italic;font-size:44px;line-height:1.15;margin-top:30px;color:var(--butter)">Bars, soirées privées, entreprises : on arrive avec la grille, les épreuves, le micro et la sono.</div>
</div>
<div class="abs" style="left:80px;right:80px;top:640px;display:flex;flex-direction:column;gap:26px">
 <div style="flex:1;background:var(--peach);color:var(--navy);border-radius:28px;padding:30px 28px"><div style="font-weight:900;font-size:110px;line-height:1;letter-spacing:-3px">1h30 → 3h</div><div style="font-weight:700;font-size:32px;margin-top:6px">de jeu</div></div>
 <div style="flex:1;background:var(--peach);color:var(--navy);border-radius:28px;padding:30px 28px"><div style="font-weight:900;font-size:110px;line-height:1;letter-spacing:-3px">20 → 200</div><div style="font-weight:700;font-size:32px;margin-top:6px">participants</div></div>
</div>
<div class="abs" style="left:80px;right:80px;bottom:90px;display:flex;justify-content:space-between;align-items:flex-end;color:var(--cream)">
 <div style="font-weight:800;font-size:32px;line-height:1.3">Prochaine partie :<br><span style="color:var(--peach)">jeudi 17/12 à l’UCPA Sport Station 🎄</span></div>
 <img src="img/LOGO_ORANGE_PEACH_PROD.svg" style="height:64px">
</div>
""")

# ---------- I. Joue avec nous : blind test emoji (carrousel) ----------
Q = [('👁️🐯','Chanson n°1'),('💃👑','Chanson n°2'),('🦁💀🌙','Chanson n°3'),('☂️☔','Chanson n°4')]
page('I1_emoji', 1080, 1350, """
<div class="abs" style="inset:0;background:var(--peach)"></div>
<div class="abs" style="left:70px;top:80px;display:inline-block;background:var(--navy);color:var(--peach);font-weight:800;font-size:26px;letter-spacing:4px;padding:12px 24px;border-radius:40px">JOUE AVEC NOUS</div>
<div class="abs" style="left:70px;right:70px;top:230px;color:var(--navy)">
  <div style="font-weight:900;font-size:150px;letter-spacing:-6px;line-height:.86">BLIND<br>TEST<br>EMOJI</div>
  <div style="font-family:Serif;font-style:italic;font-size:60px;line-height:1.05;margin-top:40px">4 chansons cachées en emojis.<br>Tu les trouves toutes ?</div>
</div>
<div class="abs emo" style="right:80px;top:300px;font-size:150px;transform:rotate(10deg)">🎧</div>
<div class="abs" style="left:70px;bottom:80px;color:var(--navy);font-weight:800;font-size:30px">Réponds en commentaire, la solution est à la fin →</div>
""")
for i,(e,t) in enumerate(Q, start=2):
    page(f'I{i}_emoji', 1080, 1350, f"""
<div class="abs" style="inset:0;background:{'var(--cream)' if i%2 else 'var(--butter)'}"></div>
<div class="abs" style="left:70px;top:80px;color:var(--navy);font-weight:900;font-size:44px;letter-spacing:2px">{t.upper()}</div>
<div class="abs" style="right:70px;top:80px;color:var(--rust);font-weight:800;font-size:30px;letter-spacing:3px">{i-1}/4</div>
<div class="abs emo" style="left:0;right:0;top:470px;text-align:center;font-size:200px;letter-spacing:40px;white-space:nowrap;padding-left:40px">{e}</div>
<div class="abs hand" style="left:0;right:0;bottom:150px;text-align:center;font-size:64px;color:var(--rust)">titre + artiste, en commentaire</div>
<img src="img/PEACH_ORANGE.svg" class="abs" style="left:490px;bottom:50px;width:100px">
""")
ANS = [('Eye of the Tiger','Survivor'),('Dancing Queen','ABBA'),('Le lion est mort ce soir','Henri Salvador'),('Umbrella','Rihanna')]
rows = ''.join(f'<div style="display:flex;align-items:baseline;gap:30px;border-top:2px solid rgba(255,169,127,.5);padding:26px 0"><div style="font-weight:900;font-size:56px;color:var(--peach);width:70px">{k}</div><div><div style="font-weight:900;font-size:58px;color:var(--cream);letter-spacing:-1px;line-height:1">{t}</div><div style="font-family:Serif;font-style:italic;font-size:38px;color:var(--butter);margin-top:6px">{a}</div></div></div>' for k,(t,a) in enumerate(ANS,1))
page('I6_emoji', 1080, 1350, f"""
<div class="abs" style="inset:0;background:var(--navy)"></div>
<div class="abs" style="left:80px;top:90px;color:var(--peach);font-weight:900;font-size:96px;letter-spacing:-3px;line-height:.9">LES RÉPONSES</div>
<div class="abs" style="left:80px;right:80px;top:260px">{rows}</div>
<div class="abs" style="left:80px;right:80px;bottom:80px;display:flex;justify-content:space-between;align-items:center;color:var(--cream)"><div style="font-weight:800;font-size:30px">Score parfait ? Viens le prouver en soirée 🍑</div><img src="img/LOGO_ORANGE_PEACH_PROD.svg" style="height:56px"></div>
""")

# ---------- J. Stories ----------
page('J1_story_jtp', 1080, 1920, """
<div class="abs" style="inset:0;background:var(--peach)"></div>
<div class="abs" style="left:70px;top:150px;display:inline-block;background:var(--navy);color:var(--peach);font-weight:800;font-size:28px;letter-spacing:4px;padding:12px 24px;border-radius:40px">JOUE AVEC NOUS</div>
<div class="abs" style="left:70px;right:70px;top:330px;color:var(--navy)">
  <div style="font-family:Serif;font-style:italic;font-size:64px;line-height:1">Juge tes potes, épisode 2 :</div>
  <div style="font-weight:900;font-size:112px;letter-spacing:-4px;line-height:.9;margin-top:40px">LEQUEL DE<br>TES POTES<br>CHANTE FAUX<br>AU KARAOKÉ…<br>MAIS TRÈS<br>FORT ?</div>
</div>
<div class="abs" style="left:70px;right:70px;bottom:260px;height:150px;border:5px dashed var(--navy);border-radius:30px;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:34px;color:var(--navy);letter-spacing:2px">IDENTIFIE-LE 🎤</div>
<img src="img/PEACH_BLEU.svg" class="abs" style="right:80px;top:130px;width:120px;transform:rotate(10deg)">
""")
page('J2_story_choix', 1080, 1920, """
<div class="abs" style="inset:0;background:var(--navy)"></div>
<div class="abs" style="left:70px;top:160px;color:var(--peach);font-weight:800;font-size:30px;letter-spacing:4px">TEAM QUOI ?</div>
<div class="abs" style="left:70px;right:70px;top:240px;color:var(--cream);font-weight:900;font-size:120px;letter-spacing:-4px;line-height:.9">T’ES PLUTÔT…</div>
<div class="abs" style="left:70px;right:70px;top:520px;height:480px;background:var(--peach);border-radius:40px;display:flex;flex-direction:column;align-items:center;justify-content:center;color:var(--navy)"><div class="emo" style="font-size:150px">🎧</div><div style="font-weight:900;font-size:90px;letter-spacing:-3px">BLIND TEST</div></div>
<div class="abs" style="left:0;right:0;top:1040px;text-align:center;font-family:Serif;font-style:italic;font-size:80px;color:var(--butter)">ou</div>
<div class="abs" style="left:70px;right:70px;top:1160px;height:480px;background:var(--cream);border-radius:40px;display:flex;flex-direction:column;align-items:center;justify-content:center;color:var(--navy)"><div class="emo" style="font-size:150px">🧠</div><div style="font-weight:900;font-size:90px;letter-spacing:-3px">QUIZ</div></div>
<div class="abs" style="left:0;right:0;bottom:130px;text-align:center;color:var(--cream);font-weight:700;font-size:32px">Réponds avec 🎧 ou 🧠 en message</div>
""")
page('J3_story_teaser', 1080, 1920, """
<div class="abs paper grain" style="inset:0"></div>
<div class="abs" style="left:70px;top:150px;transform:rotate(-3deg)"><div style="background:var(--navy);color:var(--cream);font-weight:900;font-size:100px;letter-spacing:-4px;padding:6px 26px 14px;line-height:1">NOUVEAU POST</div></div>
<div class="polaroid" style="left:140px;top:420px;width:800px;height:1060px;transform:rotate(3deg)"><img src="out2/H1_bingo.jpg" style="object-position:50% 50%"></div>
<div class="tape" style="left:420px;top:398px;width:240px;transform:rotate(-6deg)"></div>
<div class="hand abs" style="left:110px;bottom:200px;font-size:72px;color:var(--rust);transform:rotate(-2deg)">le Crazy Bingo, expliqué 👀</div>
<div class="abs" style="left:110px;bottom:120px;font-weight:700;font-size:30px;color:var(--navy)">Va voir sur notre profil →</div>
""")

# ---------- L. LinkedIn N°02 ----------
page('L2_linkedin', 1080, 1350, """
<div class="abs" style="inset:0;background:var(--cream)"></div>
<div class="abs" style="left:70px;top:70px;right:70px;display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid var(--navy);padding-bottom:16px">
  <div style="font-weight:800;font-size:22px;letter-spacing:4px;color:var(--navy)">CE QUE LA SALLE NOUS A APPRIS</div>
  <div style="font-weight:800;font-size:22px;letter-spacing:4px;color:var(--rust)">N°02</div>
</div>
<div class="abs" style="right:0;top:150px;width:450px;height:1060px;overflow:hidden"><img class="cover" src="img/tom_think.jpg" style="object-position:55% 30%"></div>
<div class="abs" style="left:70px;top:230px;width:520px;color:var(--navy)">
  <div style="font-family:Serif;font-size:120px;line-height:.6;color:var(--peach)">“</div>
  <div style="font-family:Serif;font-size:60px;line-height:1.03;letter-spacing:-1px">Une salle ne se lance pas avec la première bonne réponse, mais avec la première <em style="color:var(--rust)">réponse fausse.</em></div>
  <div style="font-weight:600;font-size:24px;line-height:1.4;margin-top:40px;color:var(--ink)">Celle qui fait rire tout le monde, et qui donne aux plus timides le droit de se tromper à leur tour.</div>
</div>
<div class="abs" style="left:70px;bottom:150px;font-weight:600;font-size:20px;line-height:1.5;letter-spacing:3px;color:var(--rust)">ANIMATION · TEAM BUILDING<br>SPECTACLES · TECHNIQUE</div>
<div class="abs" style="left:70px;bottom:70px"><img src="img/LOGO_BLEU_PEACH_PROD.svg" style="height:58px"></div>
""")

async def render():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        for name, w, h in P:
            pg = await b.new_page(viewport={'width': w, 'height': h})
            await pg.goto('file://' + os.path.join(HERE, name + '.html'))
            await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
            await pg.screenshot(path=os.path.join(OUT, name + '.jpg'), type='jpeg', quality=92)
            await pg.close()
        await b.close()
asyncio.run(render())
print([p[0] for p in P])
