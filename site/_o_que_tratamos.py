"""Gera site/pages/o-que-tratamos.html: seletor em leques (área → grupo → tema) com cartões altos de foto + busca.
Rodar: python3 site/_o_que_tratamos.py (depois de criar/alterar páginas proc-*.html)."""
import json, re, glob, os, html, unicodedata
D = os.path.dirname(os.path.abspath(__file__))
E = html.escape
# (chave, nome, médico, regex, imagem, subgrupos[(nome, regex)])
GRUPOS = [
    ('estetica', 'Estética e harmonização', 'pedro', r'harmoniza|toxina|preench|bioestim|skinbooster|rinomodel|papada|contorno|fios|ultrassom|laser|microagulh|peeling|hidratacao-injet|mesoterapia(?!-capilar)|rosto-apos', '/s/img/pedro-toxina.jpg',
     [('Toxina e preenchimentos', r'toxina|preench|rinomodel|harmoniza|contorno|papada|skinbooster|hidratacao'), ('Bioestimuladores e fios', r'bioestim|fios|rosto-apos'), ('Lasers e tecnologias', r'.')]),
    ('cabelo', 'Cabelo e couro cabeludo', 'pedro', r'calvic|queda|alopecia|tricolog|capilar|efluvio|caspa', '/s/img/proc/calvicie-feminina.jpg', []),
    ('pele', 'Doenças e cuidados da pele', 'pedro', r'^(?!.*(unha|lipoma|cisto|lobulopl|acrocord|retirada|pequenas-cir)).', '/s/img/pedro-wood-luz.jpg',
     [('Pintas, manchas e câncer', r'mancha(?!s-brancas)|melasma|pinta(?!s-em)|melanoma|cancer|queratose|xantelasma|vitiligo'), ('Na criança', r'crianca|molusco'),
      ('Acne, oleosidade e rosácea', r'acne|oleosa|rosacea|foliculite|hiperidrose|hidradenite'), ('Alergias e inflamações', r'dermatite|urticaria|psoriase|queloide'),
      ('Infecções e verrugas', r'verruga|micose|herpes|escabiose'), ('Pele madura e outros', r'.')]),
    ('unhas', 'Unhas', 'pedro', r'unha', '/s/img/proc/pes.jpg', []),
    ('cirurgias', 'Pequenas cirurgias', 'pedro', r'lipoma|cisto|lobulopl|acrocord|retirada|pequenas-cir', '/s/img/pedro-cirurgia.jpg', []),
    ('emagrecimento', 'Emagrecimento e metabolismo', 'julia', r'emagrec|obesidade|canetas|insulina|diabetes|sanfona|figado|colesterol|acido-urico|metabol|compulsao|massa-muscular|gordura-e-ganhar|lipedema|cansaco|vitamina-d', '/s/img/proc/emagrecimento.jpg',
     [('Emagrecer', r'emagrec|obesidade|canetas|sanfona|compulsao|massa-muscular|gordura-e-ganhar|lipedema'), ('Metabolismo, cansaço e exames', r'.')]),
    ('mulher', 'Saúde da mulher e hormônios', 'julia', r'menopausa|perimeno|reposicao|ovario|libido|check-up-da-mulher|hipotireo', '/s/img/proc/menopausa.jpg', []),
    ('esporte', 'Esporte e performance', 'julia', r'corred|triatl|esport|musculacao|overtraining|suplement|provas|anabol|ferro', '/s/img/blog/treino-forca-depois-dos-40.jpg', []),
]
SIN = {'lipedema': 'pernas grossas gordura nas pernas dor nas pernas roxos', 'toxina-botulinica': 'botox rugas', 'canetas-para-emagrecer': 'canetinha ozempic mounjaro tirzepatida semaglutida glp-1',
       'tratamento-da-calvicie': 'careca entradas', 'acrocordons': 'verruguinha pescoço', 'escabiose': 'sarna coceira', 'hiperidrose': 'suor excessivo', 'melasma': 'mancha escura rosto',
       'gordura-no-figado': 'esteatose', 'unha-encravada': 'unha inflamada', 'lobuloplastia-lobulo-rasgado': 'orelha rasgada brinco', 'micoses-de-pele': 'pano branco', 'urticaria': 'alergia vergões'}
# fotos dos cartões trocadas à mão (14/12: tirar repetidas e as que não combinam com o tema)
IMG = {k: '/s/img/' + v for k, v in {
 'acido-urico-alto': 'blog/dieta-restritiva-emagrecimento.jpg', 'acompanhamento-para-triatletas': 'blog/resistencia-a-insulina-sintomas-exames.jpg',
 'resistencia-a-insulina': 'blog/medicamentos-emagrecimento-quando-indicar.jpg', 'acrocordons': 'proc/cisto.jpg', 'retirada-de-cisto-lipoma-e-pintas': 'bandeja.jpg',
 'lipoma': 'proc/cirurgias.jpg', 'lobuloplastia-alargador': 'pedro-mesa.jpg', 'lobuloplastia-lobulo-rasgado': 'pedro-sorriso.jpg',
 'alopecia-areata': 'blog/alopecia-areata-sinais.jpg', 'caspa-e-dermatite-seborreica': 'blog/couro-cabeludo-coceira-descamacao.jpg',
 'doencas-de-pele': 'pedro-curae.jpg', 'exame-de-pintas': 'pedro-wood-luz2.jpg', 'melanoma': 'blog/mancha-na-pele-quando-avaliar.jpg',
 'molusco-contagioso': 'pedro-wood-luz.jpg', 'verruga-em-crianca': 'pedro-wood.jpg', 'pintas-em-crianca': 'blog/protetor-solar-com-cor.jpg',
 'escabiose': 'proc/dermatite.jpg', 'urticaria': 'blog/pele-sensivel-erros-comuns.jpg', 'queloide': 'pedro-creme.jpg', 'verrugas': 'pedro-estudo.jpg',
 'tricologia': 'blog/tricologista-e-medico.jpg', 'queda-de-cabelo-e-vitaminas': 'blog/exames-para-queda-de-cabelo.jpg',
 'queda-de-cabelo-pos-parto': 'blog/queda-cabelo-feminina-causas.jpg', 'queda-de-cabelo-apos-emagrecer-com-remedio': 'blog/queda-cabelo-apos-emagrecimento.jpg',
 'emagrecer-depois-dos-40': 'blog/metabolismo-depois-dos-40-investigacao-clinica.jpg', 'obesidade': 'blog/obesidade-falta-forca-vontade.jpg',
 'emagrecer-no-pos-parto': 'blog/saude-hormonal-feminina-e-peso.jpg', 'perimenopausa': 'blog/menopausa-ganho-peso-abdominal.jpg',
 'menopausa-e-insonia': 'blog/sono-e-emagrecimento.jpg', 'libido-baixa-na-mulher': 'blog/cortisol-alto-engorda.jpg', 'programa-de-emagrecimento': 'proc/emagrecimento.jpg',
 'musculacao-e-hipertrofia': 'blog/massa-muscular-emagrecimento.jpg', 'perda-de-massa-muscular': 'blog/plateau-no-emagrecimento-feminino-o-que-fazer.jpg',
 'perder-gordura-e-ganhar-musculo': 'blog/atividade-fisica-emagrecimento.jpg', 'deficit-de-energia-no-esporte': 'blog/manutencao-pos-tirzepatida-como-evitar-reganho.jpg',
 'suplementos-esportivos': 'blog/skin-cycling-funciona.jpg', 'manchas-de-sol': 'blog/envelhecimento-pele-prevencao.jpg', 'manchas-na-pele': 'blog/melasma-o-que-piora-e-como-cuidar.jpg',
 'psoriase': 'blog/isotretinoina-oral-indicacoes-riscos-exames.jpg', 'vitiligo': 'blog/rotina-skincare-basica.jpg', 'xantelasma': 'queratose.jpg',
 'harmonizacao-facial': 'blog/botox-harmonizacao-facial-o-que-faz-de-verdade.jpg', 'preenchimento-acido-hialuronico': 'seringas-pedro.jpg',
 'preenchimento-de-queixo': 'blog/queixo-retraido-como-resolver.jpg', 'contorno-de-mandibula': 'guias/contorno-mandibula-capa.jpg', 'toxina-botulinica': 'proc/toxina.jpg',
 'cicatriz-de-acne': 'blog/cicatrizes-acne-tratamentos.jpg', 'pele-oleosa': 'blog/poros-dilatados-o-que-funciona.jpg', 'micoses-de-pele': 'blog/cuidados-pele-verao.jpg',
 'peelings-quimicos': 'blog/retinol-como-usar.jpg', 'unha-fraca-e-quebradica': 'proc/maos.jpg', 'mancha-na-unha': 'proc/maos.jpg', 'psoriase-de-unha': 'proc/maos.jpg',
 'saude-das-unhas': 'proc/pes.jpg', 'micose-de-unha': 'proc/pes.jpg',
}.items()}
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')
itens = []
for f in sorted(glob.glob(f'{D}/pages/proc-*.html')):
    raw = open(f).read(); m = json.loads(re.search(r'<!--meta(.*?)-->', raw, re.S).group(1))
    slug = m['url'].strip('/').split('/')[-1]; med = m.get('revisor', 'pedro')
    g = next(G for G in GRUPOS if G[2] == med and re.search(G[3], slug))
    sub = next((n for n, rx in g[5] if re.search(rx, slug)), '')
    im = re.search(r'<img[^>]*?src="(/s/img/[^"]+)"', raw); im = IMG.get(slug) or (im.group(1) if im else g[4])
    desc = re.sub(r'\s*(Curae Santé,?\s*)?(Kobrasol,?\s*)?São José/SC\.?$', '', m.get('description', '')).strip()
    nome = m.get('crumb') or m['title'].split(':')[0]
    itens.append(dict(url=m['url'], nome=nome, desc=desc, med=med, g=g[0], sub=sub, img=im, k=norm(' '.join([nome, desc, SIN.get(slug, ''), slug.replace('-', ' ')]))))
def card(i): 
    d = i['desc'][:96] + ('…' if len(i['desc']) > 96 else '')
    return f'<a class="ot-t" href="{i["url"]}" data-k="{E(i["k"])}" data-s="{E(i["sub"])}"><img src="{i["img"]}" alt="" loading="lazy"><div><b>{E(i["nome"])}</b><span>{E(d)}</span></div></a>'
linhas = []
for med, nomeM, rot, foto in [('pedro', 'Dr. Pedro Schmitz', 'Pele, cabelo e estética', '/s/img/dr-pedro.jpg'), ('julia', 'Dra. Júlia Schmitz', 'Emagrecimento, saúde da mulher e esporte', '/s/img/dra-julia.jpg')]:
    areas, paineis = [], []
    for k, nome, md, _, img, subs in GRUPOS:
        if md != med: continue
        its = sorted([i for i in itens if i['g'] == k], key=lambda i: norm(i['nome']))
        if not its: continue
        areas.append(f'<button class="ot-a" type="button" aria-expanded="false" aria-controls="p-{k}" data-a="{k}"><img src="{img}" alt="" loading="lazy"><div><small>{len(its)} temas</small><b>{nome}</b><i>Abrir →</i></div></button>')
        usados = [n for n, _ in subs if any(i['sub'] == n for i in its)]
        chips = ('<div class="ot-sub" role="group" aria-label="Escolha um grupo"><button type="button" aria-pressed="true" data-s="">Todos</button>' + ''.join(f'<button type="button" aria-pressed="false" data-s="{E(n)}">{E(n)}</button>' for n in usados) + '</div>') if len(usados) > 1 else ''
        paineis.append(f'<div class="ot-p" id="p-{k}" hidden><div class="ot-ph"><h2>{nome}</h2><button type="button" class="ot-x" aria-label="Fechar">Fechar ✕</button></div>{chips}<div class="ot-grid">{"".join(card(i) for i in its)}</div></div>')
    linhas.append(f'<section class="ot-l ot-{med}" id="{med}"><div class="wrap ot-hd"><img src="{foto}" alt="{nomeM}"><div><span class="kick">{nomeM}</span><h2>{rot}</h2></div></div><div class="ot-rail">{"".join(areas)}</div><div class="wrap">{"".join(paineis)}</div></section>')
meta = {"url": "/o-que-tratamos/", "nav": "servicos", "title": "O que tratamos: encontre o seu tema | Curae Santé", "description": f"Escolha a área ou busque entre {len(itens)} temas de pele, cabelo, estética, emagrecimento, saúde da mulher e esporte na Curae Santé, em São José/SC.", "crumb": "O que tratamos"}
todos = ''.join(card(i) for i in sorted(itens, key=lambda i: norm(i['nome'])))
body = f'''<!--meta {json.dumps(meta, ensure_ascii=False)} -->
<section class="phead"><div class="wrap">
  <div class="crumbs" data-in><a href="/">Início</a> · O que tratamos</div>
  <span class="kick" data-in>Encontre o seu tema</span>
  <h1>O que <em>tratamos</em></h1>
  <p class="lead" data-in>Escolha uma área para abrir os temas, ou digite o que você sente.</p>
  <div class="ot-busca" data-in><input id="otq" type="search" placeholder="Ex.: lipedema, queda de cabelo, mancha, menopausa…" aria-label="Buscar tema" autocomplete="off"></div>
</div></section>
<div id="ota">{''.join(linhas)}</div>
<section class="pad-s" id="otr" hidden><div class="wrap"><p id="otn" class="ot-n" aria-live="polite"></p><div class="ot-grid">{todos}</div><p id="otv" class="ot-v" hidden>Não achamos esse tema. <a href="{{{{WA:Olá! Queria saber se a Curae Santé trata um tema que não achei no site.}}}}" target="_blank" rel="noopener">Pergunte pelo WhatsApp</a>.</p></div></section>
<style>
.ot-busca input{{width:100%;max-width:720px;font:inherit;font-size:19px;padding:18px 24px;border-radius:99px;border:1px solid var(--linha);background:#fff;color:var(--marrom);margin:22px 0 6px}}
.ot-busca input:focus{{outline:2px solid var(--dour);outline-offset:2px}}
.ot-l{{padding:clamp(48px,7vw,90px) 0 clamp(36px,5vw,60px);scroll-margin-top:70px}} .ot-julia{{background:#3b2c20;color:var(--off)}} .ot-pedro{{background:var(--creme,#efe6d8)}}
.ot-hd{{display:flex;align-items:center;gap:20px;margin-bottom:22px}} .ot-hd img{{width:76px;height:76px;border-radius:50%;object-fit:cover;object-position:50% 20%;border:3px solid var(--dour)}}
.ot-hd .kick{{margin:0}} .ot-hd h2{{font-size:clamp(30px,3.6vw,48px);margin:6px 0 0}} .ot-julia .ot-hd h2{{color:var(--off)}} .ot-julia .ot-p{{color:var(--marrom)}}
.ot-rail{{display:grid;grid-auto-flow:column;grid-auto-columns:calc((100% - 56px)/5);gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;padding:6px 24px 14px;scrollbar-width:none;max-width:1180px;margin:0 auto}}
.ot-rail::-webkit-scrollbar{{display:none}}
.ot-a{{position:relative;aspect-ratio:3/5;border:0;padding:0;border-radius:26px;overflow:hidden;cursor:pointer;scroll-snap-align:start;background:var(--escuro);text-align:left;font:inherit;isolation:isolate;transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s}}
.ot-a img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform 1.2s cubic-bezier(.2,.7,.2,1)}}
.ot-a:after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(30,22,16,.05) 35%,rgba(30,22,16,.55) 62%,rgba(30,22,16,.94));z-index:0}}
.ot-a>div{{position:absolute;left:0;right:0;bottom:0;z-index:1;padding:18px;color:var(--off)}}
.ot-a small{{display:block;font-size:11px;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:var(--dour);margin-bottom:8px}}
.ot-a b{{display:block;font-family:var(--serif,inherit);font-size:clamp(20px,1.75vw,25px);line-height:1.08;font-weight:400;overflow-wrap:anywhere}}
.ot-a i{{display:inline-block;margin-top:12px;font-style:normal;font-weight:700;font-size:14px}}
.ot-a:hover img{{transform:scale(1.06)}} .ot-a[aria-expanded=true]{{box-shadow:0 0 0 3px var(--dour);transform:translateY(-4px)}} .ot-a[aria-expanded=true] i{{color:var(--dour)}}
.ot-p{{margin:18px 0 26px;padding:28px;border-radius:28px;background:#fff;border:1px solid var(--linha);animation:otp .45s cubic-bezier(.2,.7,.2,1)}}
@keyframes otp{{from{{opacity:0;transform:translateY(-10px)}}to{{opacity:1;transform:none}}}}
.ot-ph{{display:flex;justify-content:space-between;align-items:baseline;gap:16px}} .ot-ph h2{{font-size:clamp(28px,3vw,40px);margin:0 0 14px}}
.ot-x{{font:inherit;font-size:14px;font-weight:700;border:0;background:none;color:var(--marrom);cursor:pointer;white-space:nowrap}}
.ot-sub{{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 18px}}
.ot-sub button{{font:inherit;font-size:14.5px;font-weight:600;padding:10px 18px;border-radius:99px;border:1px solid var(--linha);background:#fff;color:var(--marrom);cursor:pointer}}
.ot-sub button[aria-pressed=true]{{background:var(--escuro);color:var(--off);border-color:var(--escuro)}}
.ot-grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px}}
.ot-t{{position:relative;display:block;aspect-ratio:3/4.2;border-radius:20px;overflow:hidden;text-decoration:none;color:var(--off);background:var(--escuro);isolation:isolate;animation:otp .4s both}}
.ot-t img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform 1.2s cubic-bezier(.2,.7,.2,1)}}
.ot-t:after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(30,22,16,0) 30%,rgba(30,22,16,.6) 58%,rgba(30,22,16,.95));z-index:0}}
.ot-t>div{{position:absolute;left:0;right:0;bottom:0;z-index:1;padding:16px}}
.ot-t b{{display:block;font-size:18px;line-height:1.15;margin-bottom:6px;color:var(--off)}} .ot-t span{{display:block;font-size:13px;line-height:1.4;color:var(--creme);opacity:.88}}
.ot-t:hover img{{transform:scale(1.06)}}
.ot-n{{font-size:15px;opacity:.75;margin:0 0 14px}} .ot-v{{font-size:17px}}
@media (max-width:860px){{.ot-rail{{grid-auto-columns:62%;padding-inline:20px}}.ot-sub{{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;margin-inline:-16px;padding-inline:16px}}.ot-sub button{{white-space:nowrap}}.ot-p{{padding:20px 16px;border-radius:22px}}.ot-grid{{grid-template-columns:1fr 1fr;gap:10px}}.ot-t b{{font-size:16px}}.ot-t span{{display:none}}}}
</style>
<script>
(()=>{{const nm=s=>s.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'');
const A=document.getElementById('ota'),R=document.getElementById('otr'),q=document.getElementById('otq'),n=document.getElementById('otn'),v=document.getElementById('otv'),rc=[...R.querySelectorAll('.ot-t')];
function abre(b,rolar){{const p=document.getElementById(b.getAttribute('aria-controls')),ja=b.getAttribute('aria-expanded')==='true';
 document.querySelectorAll('.ot-a').forEach(x=>{{x.setAttribute('aria-expanded','false');document.getElementById(x.getAttribute('aria-controls')).hidden=true;}});
 if(ja)return; b.setAttribute('aria-expanded','true');p.hidden=false;history.replaceState(null,'','#'+b.dataset.a);
 if(rolar)setTimeout(()=>{{const y=p.getBoundingClientRect().top+scrollY-110;(window.__lenis?window.__lenis.scrollTo(y):scrollTo({{top:y,behavior:'smooth'}}));}},60);}}
document.querySelectorAll('.ot-a').forEach(b=>b.addEventListener('click',()=>abre(b,true)));
document.querySelectorAll('.ot-x').forEach(x=>x.addEventListener('click',()=>{{const p=x.closest('.ot-p');p.hidden=true;document.querySelector('[aria-controls='+p.id+']').setAttribute('aria-expanded','false');}}));
document.querySelectorAll('.ot-sub').forEach(g=>g.querySelectorAll('button').forEach(b=>b.addEventListener('click',()=>{{g.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));const s=b.dataset.s;g.parentNode.querySelectorAll('.ot-t').forEach(c=>c.hidden=!!s&&c.dataset.s!==s);}})));
function busca(){{const ws=nm(q.value).split(/\\s+/).filter(Boolean);A.hidden=!!ws.length;R.hidden=!ws.length;if(!ws.length)return;let t=0;rc.forEach(c=>{{const ok=ws.every(w=>c.dataset.k.includes(w));c.hidden=!ok;if(ok)t++;}});v.hidden=t>0;n.textContent=t+(t===1?' tema encontrado':' temas encontrados');}}
q.addEventListener('input',busca);const u=new URLSearchParams(location.search).get('q');if(u){{q.value=u;busca();}}
const h=location.hash.slice(1);const hb=h&&document.querySelector('.ot-a[data-a="'+h+'"]');if(hb)abre(hb,false);}})();
</script>
'''
open(f'{D}/pages/o-que-tratamos.html', 'w').write(body)
import collections
print(len(itens), 'temas', collections.Counter((i['g'], i['sub']) for i in itens))
