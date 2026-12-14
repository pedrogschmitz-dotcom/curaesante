"""Gera site/pages/o-que-tratamos.html: todos os temas das páginas proc-*.html, com busca e filtro por médico.
Rodar: python3 site/_o_que_tratamos.py (depois de criar/alterar páginas de tratamento)."""
import json, re, glob, os, html, unicodedata
D = os.path.dirname(os.path.abspath(__file__))
GRUPOS = [  # (chave, nome, médico, regex na url)
    ('estetica', 'Estética e harmonização', 'pedro', r'harmoniza|toxina|preench|bioestim|skinbooster|rinomodel|papada|contorno|fios|ultrassom|laser|microagulh|peeling|hidratacao-injet|mesoterapia(?!-capilar)|rosto-apos'),
    ('cabelo', 'Cabelo e couro cabeludo', 'pedro', r'calvic|queda|alopecia|tricolog|capilar|efluvio|caspa'),
    ('unhas', 'Unhas', 'pedro', r'unha'),
    ('cirurgias', 'Pequenas cirurgias', 'pedro', r'lipoma|cisto|lobulopl|acrocord|retirada|pequenas-cir'),
    ('pele', 'Doenças e cuidados da pele', 'pedro', r'.'),
    ('emagrecimento', 'Emagrecimento e metabolismo', 'julia', r'emagrec|obesidade|canetas|insulina|diabetes|sanfona|figado|colesterol|acido-urico|metabol|compulsao|massa-muscular|gordura-e-ganhar|lipedema'),
    ('mulher', 'Saúde da mulher e hormônios', 'julia', r'menopausa|perimeno|reposicao|ovario|libido|check-up-da-mulher|hipotireo'),
    ('esporte', 'Esporte e performance', 'julia', r'corred|triatl|esport|musculacao|overtraining|suplement|provas|anabol|ferro'),
    ('clinica', 'Clínica e check-up', 'julia', r'.'),
]
SIN = {'lipedema': 'pernas grossas gordura nas pernas dor nas pernas roxos', 'toxina-botulinica': 'botox rugas', 'canetas-para-emagrecer': 'canetinha ozempic mounjaro tirzepatida semaglutida glp-1',
       'tratamento-da-calvicie': 'careca entradas', 'acrocordons': 'verruguinha pescoço', 'escabiose': 'sarna coceira', 'hiperidrose': 'suor excessivo', 'melasma': 'mancha escura rosto',
       'gordura-no-figado': 'esteatose', 'unha-encravada': 'unha inflamada', 'lobuloplastia-lobulo-rasgado': 'orelha rasgada brinco', 'micoses-de-pele': 'pano branco', 'urticaria': 'alergia vergões'}
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')
itens = []
for f in sorted(glob.glob(f'{D}/pages/proc-*.html')):
    m = json.loads(re.search(r'<!--meta(.*?)-->', open(f).read(), re.S).group(1))
    slug = m['url'].strip('/').split('/')[-1]; med = m.get('revisor', 'pedro')
    g = next(k for k, _, md, rx in GRUPOS if md == med and re.search(rx, slug))
    desc = re.sub(r'\s*São José/SC\.?$', '', m.get('description', '')).strip()
    nome = m.get('crumb') or m['title'].split(':')[0]
    itens.append(dict(url=m['url'], nome=nome, desc=desc, med=med, g=g, k=norm(' '.join([nome, desc, SIN.get(slug, ''), slug.replace('-', ' ')]))))
blocos = []
for k, nome, med, _ in GRUPOS:
    its = sorted([i for i in itens if i['g'] == k], key=lambda i: norm(i['nome']))
    if not its: continue
    cards = ''.join(f'<a class="ot-c" href="{i["url"]}" data-k="{html.escape(i["k"])}" data-m="{i["med"]}"><b>{html.escape(i["nome"])}</b><span>{html.escape(i["desc"][:120] + ("…" if len(i["desc"]) > 120 else ""))}</span></a>' for i in its)
    quem = 'Dr. Pedro Schmitz' if med == 'pedro' else 'Dra. Júlia Schmitz'
    blocos.append(f'<div class="ot-g" data-m="{med}"><h2>{nome} <small>{quem}</small></h2><div class="ot-grid">{cards}</div></div>')
npe = sum(i['med'] == 'pedro' for i in itens); nju = len(itens) - npe
meta = {"url": "/o-que-tratamos/", "nav": "servicos", "title": "O que tratamos: encontre o seu tema | Curae Santé", "description": f"Busque entre {len(itens)} temas de pele, cabelo, estética, emagrecimento, saúde da mulher e esporte e veja com qual médico da Curae Santé, em São José/SC, cada um é tratado.", "crumb": "O que tratamos"}
body = f'''<!--meta {json.dumps(meta, ensure_ascii=False)} -->
<section class="phead"><div class="wrap">
  <div class="crumbs" data-in><a href="/">Início</a> · O que tratamos</div>
  <span class="kick" data-in>Encontre o seu tema</span>
  <h1>O que <em>tratamos</em></h1>
  <p class="lead" data-in>{len(itens)} temas, cada um com uma página explicando causas, avaliação, tratamento e artigos do blog. Digite o que você sente ou procura.</p>
  <div class="ot-busca" data-in><input id="otq" type="search" placeholder="Ex.: lipedema, queda de cabelo, mancha, menopausa…" aria-label="Buscar tema" autocomplete="off"></div>
  <div class="chips" role="group" aria-label="Filtrar por médico"><button aria-pressed="true" data-f="">Todos</button><button aria-pressed="false" data-f="pedro">Dr. Pedro · pele e estética ({npe})</button><button aria-pressed="false" data-f="julia">Dra. Júlia · peso, mulher e esporte ({nju})</button></div>
  <p id="otn" class="ot-n" aria-live="polite"></p>
</div></section>
<section class="pad-s"><div class="wrap" id="otl">{''.join(blocos)}<p id="otv" class="ot-v" hidden>Não achamos esse tema. <a href="{{{{WA:Olá! Queria saber se a Curae Santé trata um tema que não achei no site.}}}}" target="_blank" rel="noopener">Pergunte pelo WhatsApp</a>.</p></div></section>
<style>
.ot-busca input{{width:100%;max-width:720px;font:inherit;font-size:19px;padding:18px 24px;border-radius:99px;border:1px solid var(--linha);background:#fff;color:var(--marrom);margin:22px 0 6px}}
.ot-busca input:focus{{outline:2px solid var(--dour);outline-offset:2px}}
.ot-n{{font-size:14.5px;opacity:.75;margin:0}}
.ot-g{{margin:0 0 46px}} .ot-g h2{{font-size:clamp(26px,3vw,36px);margin:0 0 16px}} .ot-g h2 small{{display:inline-block;font-family:inherit;font-size:13px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--dour);margin-left:10px;vertical-align:middle}}
.ot-grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:12px}}
.ot-c{{display:block;padding:18px 20px;border-radius:18px;border:1px solid var(--linha);background:#fff;text-decoration:none;color:var(--marrom);transition:transform .25s,box-shadow .25s}}
.ot-c:hover{{transform:translateY(-2px);box-shadow:0 10px 28px rgba(40,28,18,.10)}}
.ot-c b{{display:block;font-size:17px;margin-bottom:6px}} .ot-c span{{display:block;font-size:14px;line-height:1.45;opacity:.8}}
.ot-v{{font-size:17px}}
</style>
<script>
(()=>{{const q=document.getElementById('otq'),bt=[...document.querySelectorAll('[data-f]')],cs=[...document.querySelectorAll('.ot-c')],gs=[...document.querySelectorAll('.ot-g')],n=document.getElementById('otn'),v=document.getElementById('otv');let f='';
const nm=s=>s.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'');
function go(){{const ws=nm(q.value).split(/\\s+/).filter(Boolean);let t=0;cs.forEach(c=>{{const ok=(!f||c.dataset.m===f)&&ws.every(w=>c.dataset.k.includes(w));c.hidden=!ok;if(ok)t++;}});gs.forEach(g=>g.hidden=!g.querySelector('.ot-c:not([hidden])'));v.hidden=t>0;n.textContent=(ws.length||f)?t+(t===1?' tema encontrado':' temas encontrados'):'';}}
q.addEventListener('input',go);bt.forEach(b=>b.addEventListener('click',()=>{{f=b.dataset.f;bt.forEach(x=>x.setAttribute('aria-pressed',x===b));go();}}));
const u=new URLSearchParams(location.search).get('q');if(u){{q.value=u;}}go();}})();
</script>
'''
open(f'{D}/pages/o-que-tratamos.html', 'w').write(body)
print(len(itens), 'temas', {k: sum(i['g'] == k for i in itens) for k, *_ in GRUPOS})
