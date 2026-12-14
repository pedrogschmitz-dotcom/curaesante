"""Gera a seção 'Conheça quem cuida de você' da home (entre <!--medicos:ini--> e <!--medicos:fim--> em pages/inicio.html).
Dois cartões altos com foto (zoom no rosto ao passar o mouse); clique abre o universo do médico:
busca, doenças e queixas por área, procedimentos/programas, artigos do blog, 'me surpreenda'.
Rodar: python3 site/_medicos_home.py (depois de criar páginas proc-* ou posts no blog)."""
import os, re, glob, json, html, runpy, random
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(D)
E = html.escape
OT = runpy.run_path(f'{D}/_o_que_tratamos.py')  # também regrava o-que-tratamos.html (idempotente)
itens, GRUPOS, norm = OT['itens'], OT['GRUPOS'], OT['norm']
NOME_G = {g[0]: g[1] for g in GRUPOS}

# blog
posts = []
for f in glob.glob(f'{R}/content/blog/*.md'):
    t = open(f).read(); fm = t.split('---')[1]
    def g(k):
        m = re.search(rf'^{k}:\s*"?(.*?)"?\s*$', fm, re.M); return m.group(1) if m else ''
    if g('published') == 'false': continue
    slug = g('slug') or os.path.basename(f)[:-3]; aut = 'julia' if re.search('j[uú]lia', g('autor'), re.I) else 'pedro' if re.search('pedro', g('autor'), re.I) else ''
    if not aut: continue
    capa = f'/s/img/blog/{slug}.jpg' if os.path.exists(f'{D}/img/blog/{slug}.jpg') else ''
    tit = re.sub(r'\s*\(série.*?\)\s*$', '', g('title'))
    posts.append(dict(slug=slug, tit=tit, res=g('resumo'), aut=aut, data=g('data')[:10], capa=capa, k=norm(' '.join([tit, g('resumo'), g('tags')]))))
posts.sort(key=lambda p: p['data'], reverse=True)

PROC = {'pedro': lambda i: i['g'] in ('estetica', 'cirurgias'),
        'julia': lambda i: bool(re.search(r'check-up|investigacao|acompanhamento|programa', i['url']))}
MED = [
    ('pedro', 'Dr. Pedro Schmitz', 'Médico · CRM/SC 38229', 'Pele, cabelo e estética', '/s/img/pedro-jaleco-mesa.jpg', '46% 24%',
     'Pintas e manchas, acne, queda de cabelo, unhas, harmonização facial e pequenas cirurgias de pele.', '/equipe/dr-pedro-schmitz/', 'Procedimentos'),
    ('julia', 'Dra. Júlia Schmitz', 'Médica · CRM/SC 34242', 'Emagrecimento e saúde da mulher', '/s/img/dra-julia.jpg', '52% 17%',
     'Emagrecimento, metabolismo, lipedema, menopausa e hormônios, esporte e performance, com investigação e acompanhamento próximo.', '/equipe/dra-julia-schmitz/', 'Programas e check-ups'),
]

def tcard(i, extra=''):
    d = i['desc'][:90] + ('…' if len(i['desc']) > 90 else '')
    return f'<a class="mx-t" href="{i["url"]}" data-k="{E(i["k"])}" data-g="{i["g"]}"{extra}><img src="{i["img"]}" alt="" loading="lazy"><div><small>{E(NOME_G[i["g"]])}</small><b>{E(i["nome"])}</b><span>{E(d)}</span></div></a>'
def pcard(p):
    cv = f'<img src="{p["capa"]}" alt="" loading="lazy">' if p['capa'] else f'<span class="ini">{E(p["tit"][0])}</span>'
    return f'<a class="mx-b" href="/blog/{p["slug"]}/" data-k="{E(p["k"])}">{cv}<div><b>{E(p["tit"])}</b><span>{E(p["res"][:110])}{"…" if len(p["res"]) > 110 else ""}</span></div></a>'

cartoes, paineis = [], []
for med, nome, crm, area, foto, rosto, bio, perfil, rotP in MED:
    its = sorted([i for i in itens if i['med'] == med], key=lambda i: norm(i['nome']))
    procs = [i for i in its if PROC[med](i)]; doen = [i for i in its if not PROC[med](i)]
    pp = [p for p in posts if p['aut'] == med]
    gs = [g[0] for g in GRUPOS if g[2] == med and any(i['g'] == g[0] for i in doen)]
    chips = '<div class="mx-ch" role="group" aria-label="Filtrar por área"><button type="button" aria-pressed="true" data-g="">Tudo</button>' + ''.join(
        f'<button type="button" aria-pressed="false" data-g="{g}">{E(NOME_G[g])}</button>' for g in gs) + '</div>'
    cartoes.append(f'''<button class="mx-c" type="button" id="mxc-{med}" aria-expanded="false" aria-controls="mx-{med}" data-m="{med}">
  <span class="mx-f"><img src="{foto}" alt="{E(nome)}" loading="lazy" style="object-position:{rosto};transform-origin:{rosto}"></span>
  <span class="mx-tx"><small>{crm}</small><span class="mx-n">{E(nome)}</span><em>{E(area)}</em>
  <span class="mx-num"><i>{len(doen)} temas</i><i>{len(procs)} {E(rotP.split()[0].lower())}</i><i>{len(pp)} artigos</i></span>
  <span class="mx-go">Abrir o universo {"do Dr. Pedro" if med == "pedro" else "da Dra. Júlia"} <b>↓</b></span></span></button>''')
    COMECE = {'pedro': ['melasma', 'exame-de-pintas', 'acne', 'tratamento-da-calvicie', 'toxina-botulinica', 'queda-de-cabelo-e-vitaminas'],
              'julia': ['lipedema', 'menopausa-e-insonia', 'canetas-para-emagrecer', 'colesterol-e-triglicerides-altos', 'resistencia-a-insulina', 'vitamina-d']}[med]
    porslug = {i['url'].strip('/').split('/')[-1]: i for i in its}
    sug = [porslug[k] for k in COMECE if k in porslug]
    paineis.append(f'''<div class="mx-p mx-{med}" id="mx-{med}" role="region" aria-labelledby="mxc-{med}" hidden>
 <div class="mx-ph"><img src="{foto}" alt="" loading="lazy" style="object-position:{rosto}"><div><small>{crm}</small><h3>{E(nome)}</h3><p>{E(bio)}</p>
  <div class="mx-bt"><a class="mh-btn lt-solid" href="{{{{WA:Olá! Gostaria de agendar uma consulta com {"o Dr. Pedro" if med == "pedro" else "a Dra. Júlia"}.}}}}" target="_blank" rel="noopener">{{{{ICO_WA}}}} Agendar com {"o Dr. Pedro" if med == "pedro" else "a Dra. Júlia"}</a><a class="mx-lk" href="{perfil}">Perfil completo →</a></div></div>
  <button type="button" class="mx-x" aria-label="Fechar">✕</button></div>
 <div class="mx-q"><input type="search" placeholder="{"Buscar: ex. mancha" if med == "pedro" else "Buscar: ex. lipedema"}" aria-label="Buscar" autocomplete="off"><button type="button" class="mx-s">🎲 Me surpreenda</button></div>
 <p class="mx-sg">Comece por aqui: {" ".join(f'<a href="{i["url"]}">{E(i["nome"])}</a>' for i in sug)}</p>
 <div class="mx-tabs" role="tablist"><button role="tab" aria-selected="true" data-t="d">Doenças e queixas <i>{len(doen)}</i></button><button role="tab" aria-selected="false" data-t="p">{E(rotP)} <i>{len(procs)}</i></button><button role="tab" aria-selected="false" data-t="b">Blog <i>{len(pp)}</i></button></div>
 <div class="mx-tp" data-t="d">{chips}<div class="mx-g">{"".join(tcard(i) for i in doen)}</div></div>
 <div class="mx-tp" data-t="p" hidden><div class="mx-g">{"".join(tcard(i) for i in procs)}</div></div>
 <div class="mx-tp" data-t="b" hidden><div class="mx-g mx-gb">{"".join(pcard(p) for p in pp)}</div></div>
 <p class="mx-vz" hidden>Nada com essa palavra aqui. <a href="/o-que-tratamos/">Buscar em todos os temas →</a></p>
 <button type="button" class="mx-mais" hidden>Ver mais</button>
</div>''')

bloco = f'''<!--medicos:ini-->
<section class="mx" id="equipe" aria-label="Conheça quem cuida de você">
 <div class="mh-wrap mx-hd"><span class="mh-kick">Equipe médica</span><h2>Conheça quem cuida de você</h2><p>Toque no nome para ver tudo o que cada um trata, os procedimentos e os artigos do blog.</p></div>
 <div class="mx-cs">{"".join(cartoes)}</div>
 <div class="mx-ps">{"".join(paineis)}</div>
</section>
<style>
.mx{{padding:clamp(56px,8vw,110px) 0 clamp(40px,6vw,80px);background:var(--off)}}
.mx-hd{{text-align:center;max-width:760px;margin:0 auto 28px}} .mx-hd h2{{font-size:clamp(34px,4.2vw,58px);margin:10px 0 12px}} .mx-hd p{{font-size:18px;opacity:.8;margin:0}}
.mx-cs{{display:grid;grid-template-columns:1fr 1fr;gap:clamp(12px,2vw,24px);max-width:1180px;margin:0 auto;padding-inline:var(--mpad)}}
.mx-c{{position:relative;display:block;aspect-ratio:4/4.4;max-height:80svh;width:100%;border:0;padding:0;border-radius:30px;overflow:hidden;cursor:pointer;background:var(--escuro);text-align:left;font:inherit;color:var(--off);isolation:isolate;transition:transform .5s cubic-bezier(.2,.7,.2,1),box-shadow .5s,filter .6s}}
.mx-f{{position:absolute;inset:0;z-index:-2}} .mx-f img{{width:100%;height:100%;object-fit:cover;transition:transform 1.4s cubic-bezier(.2,.7,.2,1)}}
.mx-c:after{{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(180deg,rgba(30,22,16,0) 40%,rgba(30,22,16,.6) 66%,rgba(30,22,16,.95));transition:opacity .8s}}
.mx-tx{{position:absolute;left:0;right:0;bottom:0;padding:clamp(18px,2.6vw,36px);display:block}}
.mx-tx small{{display:block;font-size:12px;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:var(--dour)}}
.mx-n{{display:inline-block;font-family:"Gloock",Georgia,serif;font-size:clamp(30px,3.6vw,54px);line-height:1.02;margin:8px 0 4px;background:linear-gradient(currentColor,currentColor) 0 100%/0 2px no-repeat;transition:background-size .6s cubic-bezier(.2,.7,.2,1)}}
.mx-tx em{{display:block;font-style:normal;font-size:clamp(15px,1.4vw,19px);opacity:.9}}
.mx-num{{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px}} .mx-num i{{font-style:normal;font-size:13px;font-weight:700;padding:7px 13px;border-radius:99px;background:rgba(255,255,255,.14);backdrop-filter:blur(6px)}}
.mx-go{{display:inline-block;margin-top:18px;font-weight:700;font-size:15px;color:var(--dour)}} .mx-go b{{display:inline-block;transition:transform .4s}}
@media (hover:hover){{.mx-c:hover .mx-f img{{transform:scale(1.9)}} .mx-c:hover .mx-n{{background-size:100% 2px}} .mx-c:hover:after{{opacity:.85}} .mx-c:hover .mx-go b{{transform:translateY(4px)}}}}
.mx-c:focus-visible{{outline:3px solid var(--dour);outline-offset:4px}}
.mx-c[aria-expanded=true]{{box-shadow:0 0 0 3px var(--dour);transform:translateY(-6px)}} .mx-c[aria-expanded=true] .mx-f img{{transform:scale(1.9)}}
.mx.ab .mx-c[aria-expanded=false]{{filter:grayscale(.7) brightness(.75)}}
.mx-ps{{max-width:1180px;margin:0 auto;padding-inline:var(--mpad)}}
.mx-p{{margin-top:22px;padding:clamp(20px,3vw,40px);border-radius:30px;background:#fff;border:1px solid var(--linha);animation:mxo .5s cubic-bezier(.2,.7,.2,1);transform-origin:var(--ox,50%) 0;scroll-margin-top:90px}}
.mx-p.mx-julia{{background:#3b2c20;color:var(--off);border-color:#3b2c20}}
@keyframes mxp{{from{{opacity:0;transform:translateY(-14px)}}to{{opacity:1;transform:none}}}}
@keyframes mxo{{from{{opacity:0;transform:scale(.9)}}to{{opacity:1;transform:none}}}}
.mx-p.calmo .mx-t,.mx-p.calmo .mx-b{{animation:none}}
@media (prefers-reduced-motion:reduce){{.mx-p,.mx-t,.mx-b{{animation:none!important}}}}
.mx-ph{{position:relative;display:flex;gap:22px;align-items:center;padding-right:44px}} .mx-ph img{{width:110px!important;height:110px!important;flex:none;border-radius:50%!important;object-fit:cover;border:3px solid var(--dour)}}
.mx-ph small{{font-size:12px;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:var(--dour)}} .mx-ph h3{{font-size:clamp(28px,3vw,42px);margin:4px 0 6px}} .mx-julia .mx-ph h3{{color:var(--off)}}
.mx-ph p{{margin:0 0 14px;max-width:62ch;opacity:.85}} .mx-bt{{display:flex;flex-wrap:wrap;gap:14px;align-items:center}} .mx-lk{{font-weight:700;color:inherit}}
.mx-x{{position:absolute;right:0;top:0;width:40px;height:40px;border-radius:50%;border:1px solid var(--linha);background:none;color:inherit;font-size:16px;cursor:pointer}}
.mx-q{{display:flex;gap:10px;margin:26px 0 10px}} .mx-q input{{flex:1;min-width:0;font:inherit;font-size:18px;padding:15px 22px;border-radius:99px;border:1px solid var(--linha);background:#fff;color:var(--marrom)}}
.mx-s{{font:inherit;font-weight:700;font-size:15px;padding:0 20px;border-radius:99px;border:0;background:var(--dour);color:var(--escuro);cursor:pointer;white-space:nowrap}}
.mx-sg{{font-size:14.5px;margin:0 0 20px;line-height:2}} .mx-sg a{{display:inline-block;margin:0 4px 0 0;padding:2px 12px;border-radius:99px;border:1px solid var(--linha);color:inherit;text-decoration:none}} .mx-julia .mx-sg a{{border-color:rgba(255,255,255,.25)}}
.mx-tabs{{display:flex;gap:6px;border-bottom:1px solid var(--linha);margin-bottom:18px;overflow-x:auto;scrollbar-width:none}} .mx-julia .mx-tabs{{border-color:rgba(255,255,255,.2)}}
.mx-tabs button{{font:inherit;font-weight:700;font-size:16px;padding:12px 16px;border:0;background:none;color:inherit;opacity:.6;cursor:pointer;white-space:nowrap;border-bottom:3px solid transparent;margin-bottom:-1px}}
.mx-tabs button i{{font-style:normal;font-size:12px;padding:2px 8px;border-radius:99px;background:var(--creme);color:var(--marrom);margin-left:4px}}
.mx-tabs button[aria-selected=true]{{opacity:1;border-color:var(--dour)}}
.mx-ch{{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 16px}} .mx-ch button{{font:inherit;font-size:14px;font-weight:600;padding:9px 16px;border-radius:99px;border:1px solid var(--linha);background:#fff;color:var(--marrom);cursor:pointer}}
.mx-ch button[aria-pressed=true]{{background:var(--escuro);color:var(--off);border-color:var(--escuro)}} .mx-julia .mx-ch button[aria-pressed=true]{{background:var(--dour);color:var(--escuro);border-color:var(--dour)}}
.mx-g{{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:12px}}
.mx-t{{position:relative;display:block;aspect-ratio:3/4;border-radius:20px;overflow:hidden;text-decoration:none;color:var(--off);background:var(--escuro);isolation:isolate;animation:mxp .4s both}}
.mx-t img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-2;transition:transform 1.2s cubic-bezier(.2,.7,.2,1)}}
.mx-t:after{{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(180deg,rgba(30,22,16,0) 28%,rgba(30,22,16,.62) 56%,rgba(30,22,16,.95))}}
.mx-t>div{{position:absolute;left:0;right:0;bottom:0;padding:15px}} .mx-t small{{display:block;font-size:10.5px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--dour);margin-bottom:6px}}
.mx-t b{{display:block;font-size:17px;line-height:1.15;margin-bottom:5px}} .mx-t span{{display:block;font-size:12.5px;line-height:1.4;opacity:.85}} .mx-t:hover img{{transform:scale(1.07)}}
.mx-gb{{grid-template-columns:repeat(auto-fill,minmax(260px,1fr))}}
.mx-b{{display:block;border-radius:20px;overflow:hidden;background:var(--off);color:var(--marrom);text-decoration:none;border:1px solid var(--linha);animation:mxp .4s both}}
.mx .mx-b img,.mx-b .ini{{display:block;width:100%;height:auto!important;aspect-ratio:16/10!important;object-fit:cover;transition:transform 1.2s}} .mx-b .ini{{display:grid;place-items:center;font-size:56px;background:var(--creme)}}
.mx-b>div{{padding:14px 16px 18px}} .mx-b b{{display:block;font-size:17px;line-height:1.2;margin-bottom:6px}} .mx-b span{{display:block;font-size:13.5px;line-height:1.45;opacity:.8}} .mx-b:hover img{{transform:scale(1.05)}}
.mx-mais{{display:block;margin:20px auto 0;font:inherit;font-weight:700;padding:13px 30px;border-radius:99px;border:1px solid currentColor;background:none;color:inherit;cursor:pointer}}
.mx-vz{{font-size:17px}} .mx-vz a{{color:inherit;font-weight:700}}
.mx-t.hl{{box-shadow:0 0 0 4px var(--dour)}}
@media (max-width:760px){{.mx-c{{aspect-ratio:3/5;border-radius:22px}}.mx-num,.mx-tx em{{display:none}}.mx-go{{font-size:13px;margin-top:10px}}.mx-n{{font-size:clamp(21px,6vw,28px)}}
 .mx-tx small{{font-size:9.5px;letter-spacing:.12em}}.mx-ph{{flex-direction:column;align-items:flex-start;gap:12px}}.mx-ph img{{width:84px!important;height:84px!important}}.mx-sg a:nth-of-type(n+5){{display:none}}.mx-q{{flex-direction:column}}.mx-s{{padding:13px}}.mx-g{{grid-template-columns:1fr 1fr}}.mx-ch{{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none}}.mx-ch button{{white-space:nowrap}}}}
@media (prefers-reduced-motion:reduce){{.mx-f img,.mx-t img{{transition:none}}.mx-c:hover .mx-f img{{transform:none}}}}
</style>
<script>
(()=>{{const S=document.getElementById('equipe');if(!S)return;const nm=s=>s.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'');const LIM=12;
function vis(p){{const tp=p.querySelector('.mx-tp:not([hidden])'),q=nm(p.querySelector('.mx-q input').value).split(/\\s+/).filter(Boolean),ch=tp.querySelector('.mx-ch [aria-pressed=true]'),g=ch?ch.dataset.g:'';
 const cs=[...tp.querySelectorAll('.mx-g>a')];let n=0,ok=0;const tudo=p.dataset.tudo==='1'||q.length;
 cs.forEach(c=>{{const m=q.every(w=>c.dataset.k.includes(w))&&(!g||c.dataset.g===g);if(m)ok++;const mostra=m&&(tudo||n<LIM);if(mostra)n++;c.hidden=!mostra;}});
 p.querySelector('.mx-mais').hidden=tudo||ok<=LIM;p.querySelector('.mx-vz').hidden=ok>0;
 if(q.length)p.querySelectorAll('.mx-tabs button').forEach(b=>{{const t=p.querySelector('.mx-tp[data-t='+b.dataset.t+']');const k=[...t.querySelectorAll('.mx-g>a')].filter(c=>q.every(w=>c.dataset.k.includes(w))).length;b.querySelector('i').textContent=k;}});}}
function abre(c){{const p=document.getElementById(c.getAttribute('aria-controls')),ja=c.getAttribute('aria-expanded')==='true';
 S.querySelectorAll('.mx-c').forEach(x=>{{x.setAttribute('aria-expanded','false');document.getElementById(x.getAttribute('aria-controls')).hidden=true;}});S.classList.remove('ab');
 if(ja)return;c.setAttribute('aria-expanded','true');p.classList.remove('calmo');p.hidden=false;const rc=c.getBoundingClientRect(),rp=p.getBoundingClientRect();p.style.setProperty('--ox',Math.round((rc.left+rc.width/2-rp.left)/rp.width*100)+'%');S.classList.add('ab');vis(p);
 setTimeout(()=>{{const y=p.getBoundingClientRect().top+scrollY-90;window.__lenis?window.__lenis.scrollTo(y):scrollTo({{top:y,behavior:'smooth'}});}},80);}}
S.querySelectorAll('.mx-c').forEach(c=>c.addEventListener('click',()=>abre(c)));
S.querySelectorAll('.mx-p').forEach(p=>{{
 p.querySelector('.mx-x').addEventListener('click',()=>abre(document.querySelector('[aria-controls='+p.id+']')));
 p.querySelectorAll('.mx-tabs button').forEach(b=>b.addEventListener('click',()=>{{p.querySelectorAll('.mx-tabs button').forEach(x=>x.setAttribute('aria-selected',x===b));p.querySelectorAll('.mx-tp').forEach(t=>t.hidden=t.dataset.t!==b.dataset.t);p.dataset.tudo='';vis(p);}}));
 p.querySelectorAll('.mx-ch button').forEach(b=>b.addEventListener('click',()=>{{p.classList.add('calmo');p.querySelectorAll('.mx-ch button').forEach(x=>x.setAttribute('aria-pressed',x===b));vis(p);}}));
 p.querySelector('.mx-q input').addEventListener('input',()=>{{p.classList.add('calmo');vis(p);}});
 p.querySelector('.mx-mais').addEventListener('click',()=>{{p.dataset.tudo='1';vis(p);}});
 p.querySelector('.mx-s').addEventListener('click',()=>{{p.querySelector('.mx-tabs button').click();p.querySelector('.mx-q input').value='';p.dataset.tudo='1';
  p.querySelectorAll('.mx-ch button')[0]&&p.querySelectorAll('.mx-ch button')[0].click();vis(p);const cs=[...p.querySelectorAll('.mx-tp[data-t=d] .mx-g>a')];const c=cs[Math.floor(Math.random()*cs.length)];
  cs.forEach(x=>x.classList.remove('hl'));c.classList.add('hl');c.scrollIntoView({{behavior:'smooth',block:'center'}});}});}});
const h=location.hash.match(/^#(pedro|julia)$/);if(h)abre(document.getElementById('mxc-'+h[1]));}})();
</script>
<!--medicos:fim-->'''

P = f'{D}/pages/inicio.html'; s = open(P).read()
if '<!--medicos:ini-->' in s:
    s = re.sub(r'<!--medicos:ini-->.*?<!--medicos:fim-->', lambda m: bloco, s, flags=re.S)
else:
    s = re.sub(r'\n<section class="mh-sec" id="equipe">.*?</section>\n', '\n', s, flags=re.S)  # tira a seção antiga
    i = s.index('</style>', s.index('class="mh-split"')) + len('</style>')
    s = s[:i] + '\n\n' + bloco + s[i:]
open(P, 'w').write(s)
print('pedro', sum(1 for i in itens if i['med'] == 'pedro'), 'julia', sum(1 for i in itens if i['med'] == 'julia'), 'posts', len(posts))
