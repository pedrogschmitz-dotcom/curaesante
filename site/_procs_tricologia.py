# Páginas de tricologia (cabelo e couro cabeludo) — 03/12/2026.
# Regras: termo técnico + explicação simples; sem promessa, sem preço, sem antes/depois (CFM);
# remédio pelo nome genérico, "precisa de avaliação e receita"; "atendimento em tricologia", nunca "especialista".

_CAPILAR_LINKS = [
 ("/servicos/tratamento-da-calvicie/", "Calvície masculina"),
 ("/servicos/calvicie-feminina/", "Calvície feminina"),
 ("/servicos/efluvio-telogeno/", "Eflúvio telógeno"),
 ("/servicos/queda-de-cabelo-pos-parto/", "Queda pós-parto"),
 ("/servicos/alopecia-areata/", "Alopecia areata"),
 ("/servicos/queda-de-cabelo-e-vitaminas/", "Queda e vitaminas"),
 ("/servicos/caspa-e-dermatite-seborreica/", "Caspa e dermatite seborreica"),
 ("/servicos/queda-de-cabelo-apos-emagrecer-com-remedio/", "Queda com Mounjaro/Ozempic"),
 ("/servicos/mesoterapia-capilar/", "Mesoterapia capilar"),
 ("/servicos/mmp-capilar/", "MMP capilar"),
]
_CHIPS = ''.join(f'<a class="btn lined" style="padding:12px 20px;font-size:14px" href="{u}">{n}</a>' for u, n in _CAPILAR_LINKS)
HUB_SECAO = (f'<section class="pad-s cr"><div class="wrap"><span class="kick" data-fade>O que tratamos</span>'
             f'<h2 data-split style="font-size:clamp(30px,3.6vw,44px)">Queda de cabelo e couro cabeludo</h2>'
             f'<p data-fade>Cada tipo de queda tem causa e tratamento próprios. Veja cada um:</p>'
             f'<div class="chips" style="margin-top:16px" data-fade>{_CHIPS}</div></div></section>\n\n')
VOLTAR_HUB = ('<section class="pad-s"><div class="wrap narrow"><p data-fade><a href="/servicos/tricologia/" style="color:var(--dour)">'
              '← Tricologia: todos os tipos de queda de cabelo que avaliamos</a></p></div></section>\n\n')

TRICO = [
 {
  "slug": "tricologia", "nome": "Tricologia", "kick": "Cabelo e couro cabeludo", "tipo": "terapia",
  "foto": "/s/img/pedro-wood-luz.jpg", "assunto": "queda de cabelo (consulta de tricologia)",
  "title": "Tricologia em São José/SC: consulta para queda de cabelo | Curae Santé",
  "description": "Atendimento em tricologia em São José/SC, perto de Florianópolis: consulta médica para queda de cabelo, calvície e couro cabeludo, com tricoscopia e exames.",
  "h1": "Tricologia: consulta para queda de cabelo",
  "lead": "Tricologia é a área da medicina que cuida do cabelo e do couro cabeludo. Na Curae Santé, a consulta é feita por médico, com tempo para entender a sua queda, examinar o couro cabeludo e montar um plano.",
  "oque": "Queda de cabelo não é uma doença só: pode ser calvície, eflúvio telógeno depois de um estresse, alopecia areata, deficiência de ferro, alteração da tireoide, efeito de remédios ou doenças do couro cabeludo, e muitas vezes duas causas se somam. Por isso a consulta começa pela história, segue com o exame do couro cabeludo com tricoscopia (dermatoscopia do cabelo, que mostra fios e folículos ampliados) e, quando indicado, exames de sangue. Com o diagnóstico, o tratamento é escolhido entre opções com evidência, como minoxidil, bloqueadores hormonais, tratamentos do couro cabeludo e procedimentos complementares.",
  "para": ["Cabelo caindo mais que o normal no banho e na escova", "Entradas, coroa ou risca do cabelo ficando ralas", "Falhas redondas no cabelo ou na barba", "Coceira, descamação ou feridas no couro cabeludo", "Queda depois de parto, emagrecimento, doença ou cirurgia"],
  "nao_kick": "Na consulta", "nao_titulo": "O que é avaliado",
  "nao": ["História da queda: quando começou, quanto cai e o que mudou na sua vida", "Remédios, dieta, perda de peso e doenças", "Exame do couro cabeludo com tricoscopia e fotos padronizadas", "Exames de sangue quando indicados, como ferritina, tireoide e vitaminas"],
  "como": [["História", "Entender a queda, a família, os remédios e o momento de vida."], ["Exame", "Couro cabeludo examinado com tricoscopia, teste de tração e fotos padronizadas."], ["Exames e diagnóstico", "Exames de sangue quando indicados. Em casos selecionados, biópsia do couro cabeludo."], ["Plano e acompanhamento", "Tratamento escolhido para o seu diagnóstico, com reavaliação e fotos a cada poucos meses."]],
  "riscos_titulo": "O que esperar",
  "riscos": "Cabelo cresce devagar, cerca de 1 cm por mês. Por isso a resposta ao tratamento é avaliada em meses, com fotos padronizadas. Algumas quedas são temporárias e melhoram ao corrigir a causa; outras, como a calvície, são crônicas e pedem tratamento contínuo.",
  "aviso": "<strong>Resultados variam de pessoa para pessoa.</strong> Procure avaliação logo se a queda vier em placas, com dor, ardor, feridas ou se for muito rápida.",
  "faq": [
   {"q": "O que faz um tricologista?", "a": "Cuida do cabelo e do couro cabeludo: investiga a causa da queda e trata. Na Curae Santé, o atendimento em tricologia é feito por médico, o Dr. Pedro Schmitz (CRM/SC 38229)."},
   {"q": "Tricologista é médico?", "a": "Nem sempre. O termo é usado por médicos e também por outros profissionais. Só o médico pode diagnosticar doenças, pedir exames e prescrever remédios para a queda. Vale perguntar o CRM de quem vai atender."},
   {"q": "O que é tricoscopia?", "a": "É o exame do couro cabeludo com um aparelho de aumento (dermatoscópio). Mostra a espessura dos fios, os folículos e sinais de inflamação, e ajuda a diferenciar os tipos de queda."},
   {"q": "Preciso levar exames?", "a": "Se tiver exames recentes, leve. Na consulta é decidido o que mais é necessário, sem pedir exames sem motivo."},
   {"q": "Atendem quem é de Florianópolis?", "a": "Sim. A clínica fica no Kobrasol, em São José, a cerca de 15 a 20 minutos do centro de Florianópolis, fora do horário de pico."}
  ],
  "evid": ["A tricoscopia é uma ferramenta de exame reconhecida para o diagnóstico das doenças do cabelo e do couro cabeludo, com achados que ajudam a diferenciar calvície, alopecia areata e alopecias cicatriciais.", "Revisões de tratamento da alopecia androgenética colocam o minoxidil e os bloqueadores hormonais como base, com procedimentos como complemento.", "O eflúvio telógeno, uma das causas mais comuns de queda, costuma aparecer de 2 a 3 meses depois de um evento como febre, parto, cirurgia ou perda de peso, e melhora quando a causa é corrigida."],
  "refs": ["Miteva M, Tosti A. Hair and scalp dermatoscopy. J Am Acad Dermatol, 2012.", "Devjani S et al. Androgenetic alopecia: therapy update. Drugs, 2023.", "Malkud S. Telogen effluvium: a review. J Clin Diagn Res, 2015."],
  "secao_extra": HUB_SECAO, "local": True, "rel": ["queda-de-cabelo-causas-comuns", "exames-para-queda-de-cabelo", "tricologista-e-medico"]
 },
 {
  "slug": "efluvio-telogeno", "nome": "Eflúvio telógeno", "kick": "Queda difusa e temporária", "tipo": "terapia",
  "foto": "/s/img/proc/queda-glp1.jpg", "assunto": "eflúvio telógeno (queda de cabelo)",
  "title": "Eflúvio telógeno: tratamento em São José/SC | Curae Santé",
  "description": "Eflúvio telógeno: queda de cabelo intensa meses depois de febre, parto, cirurgia, estresse ou dieta. Causas, exames, tratamento e quanto tempo dura. São José/SC.",
  "h1": "Eflúvio telógeno",
  "lead": "É aquela queda que assusta: fios saindo em grande quantidade no banho e na escova, de forma espalhada, semanas ou meses depois de algum estresse para o corpo. Na maioria das vezes é temporária, e o mais importante é achar e corrigir a causa.",
  "oque": "O fio de cabelo tem fases: cresce por anos (fase anágena), descansa (fase telógena) e cai. No eflúvio telógeno, um evento empurra muitos fios ao mesmo tempo para a fase de descanso, e eles caem juntos cerca de 2 a 3 meses depois. Os gatilhos mais comuns são febre alta e infecções, parto, cirurgia, perda de peso rápida, dietas restritivas, deficiência de ferro, alterações da tireoide, estresse emocional intenso e alguns remédios. Quando a queda dura mais de 6 meses, fala-se em eflúvio telógeno crônico, que também precisa ser investigado.",
  "para": ["Queda espalhada pela cabeça, sem falhas", "Muitos fios com uma bolinha branca na ponta", "Queda que começou 2 a 3 meses depois de febre, cirurgia, parto ou dieta", "Rabo de cavalo mais fino de uns meses para cá"],
  "nao_kick": "Na investigação", "nao_titulo": "O que é avaliado",
  "nao": ["O que aconteceu nos 3 a 6 meses antes da queda", "Ferritina, hemograma, tireoide e vitaminas, conforme o caso", "Remédios iniciados ou suspensos", "Sinais de calvície que podem estar sendo revelados pela queda"],
  "como": [["Consulta", "História detalhada e exame do couro cabeludo com tricoscopia e teste de tração."], ["Exames", "Quando indicados, para achar deficiências ou alterações hormonais."], ["Tratar a causa", "Corrigir deficiências, ajustar dieta e proteína, rever remédios com o médico que prescreveu."], ["Acompanhamento", "Reavaliação em alguns meses. Em casos selecionados, minoxidil para acelerar a recuperação."]],
  "riscos_titulo": "Quando procurar logo",
  "riscos": "Procure avaliação se a queda durar mais de 6 meses, vier em placas, com coceira, ardor ou feridas, ou se o cabelo estiver afinando aos poucos no alto da cabeça. Esses sinais podem indicar outra causa, como calvície ou alopecia areata.",
  "aviso": "<strong>Resultados variam de pessoa para pessoa.</strong> O cabelo que caiu volta a crescer quando a causa é corrigida, mas leva meses para recuperar o volume.",
  "faq": [
   {"q": "Eflúvio telógeno deixa careca?", "a": "Não. O eflúvio não destrói o folículo, e o cabelo volta a crescer. Mas ele pode revelar uma calvície que já estava começando, por isso vale a avaliação."},
   {"q": "Quanto tempo dura?", "a": "Em geral de 3 a 6 meses depois que a causa é corrigida. A recuperação do volume leva mais tempo, porque o cabelo cresce cerca de 1 cm por mês."},
   {"q": "Vitamina resolve?", "a": "Só se faltar alguma coisa nos exames. Repor o que está normal não faz o cabelo crescer mais."},
   {"q": "Estresse causa queda de cabelo?", "a": "Um estresse emocional intenso pode desencadear eflúvio telógeno. A queda costuma aparecer meses depois do evento."}
  ],
  "evid": ["Revisões descrevem o eflúvio telógeno como uma das causas mais comuns de queda difusa, desencadeada por febre, parto, cirurgia, perda de peso, deficiências e remédios, com início cerca de 2 a 3 meses depois do gatilho.", "O tratamento principal é identificar e corrigir a causa. A forma aguda costuma melhorar em meses; a crônica pede investigação mais ampla."],
  "refs": ["Malkud S. Telogen effluvium: a review. J Clin Diagn Res, 2015.", "Asghar F et al. Telogen effluvium: a review of the literature. Cureus, 2020.", "Hughes EC, Syed HA, Saleh D. Telogen effluvium. StatPearls, 2024."],
  "secao_extra": VOLTAR_HUB, "local": True, "rel": ["efluvio-telogeno", "queda-de-cabelo-causas-comuns"]
 },
 {
  "slug": "queda-de-cabelo-pos-parto", "nome": "Queda de cabelo pós-parto", "kick": "Depois da gestação", "tipo": "terapia",
  "foto": "/s/img/proc/queda-glp1.jpg", "assunto": "queda de cabelo pós-parto",
  "title": "Queda de cabelo pós-parto: quando tratar | Curae Santé, São José/SC",
  "description": "Queda de cabelo depois do parto: por que acontece, quanto tempo dura, o que é normal, quando investigar ferro e tireoide e o que é seguro na amamentação. São José/SC.",
  "h1": "Queda de cabelo pós-parto",
  "lead": "Muitas mães notam o cabelo caindo em grande quantidade 2 a 4 meses depois do parto. Na maioria das vezes é uma queda temporária, mas vale investigar quando ela é intensa, demora a passar ou vem com cansaço.",
  "oque": "Durante a gestação, mais fios ficam na fase de crescimento. Depois do parto, com a queda dos hormônios, muitos deles entram ao mesmo tempo na fase de descanso e caem juntos alguns meses depois: é um eflúvio telógeno pós-parto. Costuma melhorar sozinho em alguns meses. A investigação é importante porque deficiência de ferro e alterações da tireoide são comuns depois do parto e também causam queda. A queda também pode revelar uma calvície feminina que estava começando.",
  "para": ["Queda intensa que começou 2 a 4 meses depois do parto", "Entradas mais abertas e fios curtos nascendo na testa", "Queda que já passa de 6 a 12 meses depois do parto", "Queda com cansaço, palpitação ou sensação de frio"],
  "nao_kick": "Na investigação", "nao_titulo": "O que é avaliado",
  "nao": ["Ferritina e hemograma, já que a anemia é comum depois do parto", "Tireoide, porque a tireoidite pós-parto pode causar queda", "Alimentação e sono", "Sinais de calvície feminina"],
  "como": [["Consulta", "História da gestação e do parto, amamentação e exame do couro cabeludo."], ["Exames", "Ferro e tireoide, principalmente, quando indicados."], ["Plano", "Corrigir deficiências e cuidar do couro cabeludo. Na amamentação, só opções compatíveis."], ["Acompanhamento", "Reavaliação em alguns meses para conferir a recuperação."]],
  "riscos_titulo": "Cuidados na amamentação",
  "riscos": "Muitos remédios para cabelo não são indicados durante a amamentação, e suplementos também precisam de orientação. Por isso, nada de começar remédio por conta própria: a escolha é feita na consulta, considerando o bebê.",
  "aviso": "<strong>Resultados variam de pessoa para pessoa.</strong> Procure avaliação se a queda passar de um ano depois do parto ou se o cabelo estiver afinando no alto da cabeça.",
  "faq": [
   {"q": "Queda de cabelo pós-parto é normal?", "a": "É comum e, na maioria das vezes, temporária. Mesmo assim vale investigar ferro e tireoide quando a queda é intensa ou demora a passar."},
   {"q": "Quanto tempo dura a queda pós-parto?", "a": "Em geral melhora entre 6 e 12 meses depois do parto. Se passar disso, é hora de investigar outras causas."},
   {"q": "Amamentar faz o cabelo cair?", "a": "A amamentação em si não é a causa principal. O que mais pesa é a mudança hormonal do pós-parto, o ferro baixo, o sono e a alimentação."},
   {"q": "Posso usar minoxidil amamentando?", "a": "Em geral não se recomenda sem avaliação. O tratamento é escolhido na consulta, pensando na segurança do bebê."}
  ],
  "evid": ["A queda pós-parto é descrita como um tipo de eflúvio telógeno, ligado à queda dos hormônios depois do parto, que costuma se resolver em meses.", "Uma revisão questiona a ideia de que toda queda pós-parto é 'normal' e reforça investigar outras causas, como deficiência de ferro, tireoide e calvície feminina revelada pela queda."],
  "refs": ["Mirallas O, Grimalt R. The postpartum telogen effluvium fallacy. Skin Appendage Disord, 2016.", "Malkud S. Telogen effluvium: a review. J Clin Diagn Res, 2015.", "Hughes EC, Syed HA, Saleh D. Telogen effluvium. StatPearls, 2024."],
  "secao_extra": VOLTAR_HUB, "local": True, "rel": ["queda-cabelo-feminina-causas", "efluvio-telogeno"]
 },
 {
  "slug": "alopecia-areata", "nome": "Alopecia areata", "kick": "Falhas redondas no cabelo", "tipo": "terapia",
  "foto": "/s/img/pedro-wood-luz2.jpg", "assunto": "alopecia areata",
  "title": "Alopecia areata: tratamento em São José/SC | Curae Santé",
  "description": "Alopecia areata: falhas redondas no cabelo, barba ou sobrancelha. O que é, se tem cura, tratamentos com evidência e quando procurar avaliação. São José/SC.",
  "h1": "Alopecia areata",
  "lead": "Aparece de repente: uma ou mais falhas redondas e lisas no cabelo, na barba ou na sobrancelha. Assusta, mas tem tratamento, e quanto antes for avaliada, mais opções existem.",
  "oque": "A alopecia areata é uma doença autoimune: o sistema de defesa ataca os folículos, que param de produzir o fio sem serem destruídos. Por isso o cabelo pode voltar a crescer. A forma mais comum são placas redondas; em casos mais extensos, a queda pode atingir boa parte do couro cabeludo ou o corpo todo. Pode estar associada a outras doenças autoimunes, como as da tireoide, e a estresse como gatilho. O tratamento depende da extensão: nas placas pequenas, usam-se medicações locais; nas formas extensas, há tratamentos por via oral, incluindo uma classe mais nova de remédios, os inibidores de JAK, que precisam de avaliação, exames e receita.",
  "para": ["Falha redonda e lisa no cabelo", "Falha na barba ou na sobrancelha", "Várias placas aparecendo ou crescendo", "Unhas com pequenos furinhos junto com a queda"],
  "nao_kick": "Na investigação", "nao_titulo": "O que é avaliado",
  "nao": ["Extensão da queda, com fotos para acompanhar", "Tricoscopia para confirmar o diagnóstico e ver a atividade", "Tireoide e outras doenças autoimunes, quando indicado", "Diferenciar de fungos, de arrancar os fios e de alopecias que deixam cicatriz"],
  "como": [["Diagnóstico", "Exame do couro cabeludo com tricoscopia e, se necessário, exames."], ["Placas pequenas", "Medicação no local, como corticoide em creme ou aplicado na placa."], ["Formas extensas", "Tratamentos por via oral escolhidos caso a caso, com exames e acompanhamento."], ["Acompanhamento", "Fotos e reavaliação periódica. A doença pode ir e voltar."]],
  "riscos_titulo": "Efeitos e cuidados",
  "riscos": "Corticoide aplicado na placa pode afinar a pele no local temporariamente. Remédios por via oral, como os inibidores de JAK, exigem exames antes e durante o uso e não servem para todos. Cada opção é explicada antes de começar.",
  "aviso": "<strong>Resultados variam de pessoa para pessoa.</strong> A alopecia areata pode melhorar sozinha, voltar ou se espalhar. O acompanhamento ajuda a agir cedo.",
  "faq": [
   {"q": "Alopecia areata tem cura?", "a": "Não há cura definitiva, mas muitas placas voltam a crescer, sozinhas ou com tratamento. A doença pode ter idas e vindas, e há tratamentos para cada fase."},
   {"q": "Alopecia areata é grave?", "a": "Não afeta a saúde física, mas mexe muito com a autoestima. Formas extensas pedem tratamento mais intenso e acompanhamento próximo."},
   {"q": "É contagioso?", "a": "Não. É uma doença autoimune, não uma infecção."},
   {"q": "Estresse causa alopecia areata?", "a": "O estresse pode ser um gatilho em quem tem predisposição, mas não é a causa única."}
  ],
  "evid": ["Revisão do Journal of the American Academy of Dermatology descreve a alopecia areata como doença autoimune que preserva o folículo, com tratamento escolhido pela extensão da queda.", "Ensaios de fase 3 publicados no New England Journal of Medicine e no Lancet mostraram recrescimento significativo do cabelo com inibidores de JAK em adultos com formas graves, em comparação com placebo."],
  "refs": ["Strazzulla LC et al. Alopecia areata: disease characteristics, clinical evaluation, and new perspectives on pathogenesis. J Am Acad Dermatol, 2018.", "King B et al. Two phase 3 trials of baricitinib for alopecia areata. N Engl J Med, 2022.", "King B et al. Efficacy and safety of ritlecitinib in adults and adolescents with alopecia areata. Lancet, 2023."],
  "secao_extra": VOLTAR_HUB, "local": True, "rel": ["alopecia-areata-sinais"]
 },
 {
  "slug": "queda-de-cabelo-e-vitaminas", "nome": "Queda de cabelo e vitaminas", "kick": "Ferro, ferritina e suplementos", "tipo": "terapia",
  "foto": "/s/img/pedro-wood-luz.jpg", "assunto": "queda de cabelo e vitaminas (exames)",
  "title": "Queda de cabelo: falta de qual vitamina? | Curae Santé, São José/SC",
  "description": "Queda de cabelo por falta de vitamina: o papel da ferritina, vitamina D, B12, zinco e biotina, quais exames fazer e quando suplemento ajuda ou atrapalha. São José/SC.",
  "h1": "Queda de cabelo e vitaminas",
  "lead": "\"Queda de cabelo é falta de qual vitamina?\" é uma das dúvidas mais comuns. A resposta honesta: às vezes é, e quase sempre é o ferro. Mas suplemento sem exame raramente ajuda, e alguns atrapalham.",
  "oque": "O folículo do cabelo trabalha muito e sente quando falta matéria-prima. A deficiência de ferro, medida pela ferritina, é a mais associada à queda, principalmente em mulheres. Vitamina D baixa, deficiência de B12, de zinco e dietas pobres em proteína também aparecem nos estudos. Por outro lado, repor o que já está normal não faz o cabelo crescer mais, e excesso de vitamina A e de selênio pode até causar queda. A biotina é muito vendida para cabelo, mas só ajuda quando há deficiência, que é rara, e pode alterar o resultado de exames de sangue, como os da tireoide e do coração.",
  "para": ["Queda com cansaço, palidez ou unhas fracas", "Dieta restritiva, vegetariana ou com pouca proteína", "Perda de peso recente, cirurgia bariátrica ou uso de remédios para emagrecer", "Menstruação intensa ou gestação recente"],
  "nao_kick": "Quais exames", "nao_titulo": "O que costuma ser pedido",
  "nao": ["Ferritina e hemograma", "Vitamina D e vitamina B12, conforme o caso", "Zinco em situações específicas", "Tireoide, porque altera o cabelo e é comum"],
  "como": [["Consulta", "História da queda, da alimentação e dos remédios, e exame do couro cabeludo."], ["Exames", "Escolhidos conforme o caso, sem pedir tudo por rotina."], ["Repor o que falta", "Reposição só do que estiver baixo, na dose e pelo tempo certos."], ["Tratar a queda", "Se houver outra causa junto, como calvície, ela é tratada ao mesmo tempo."]],
  "riscos_titulo": "Cuidado com suplementos",
  "riscos": "Suplemento também tem risco: excesso de vitamina A e de selênio pode causar queda, e o ferro em excesso faz mal. A biotina pode falsear exames de sangue, por isso avise o médico e o laboratório se estiver tomando. O ideal é repor com base em exames.",
  "aviso": "<strong>Resultados variam de pessoa para pessoa.</strong> Quando a deficiência é a causa, o cabelo melhora em meses depois da correção.",
  "faq": [
   {"q": "Queda de cabelo é falta de qual vitamina?", "a": "O mais comum é a falta de ferro (ferritina baixa). Vitamina D, B12, zinco e proteína também podem influenciar. Só os exames dizem o que falta para você."},
   {"q": "Biotina faz o cabelo crescer?", "a": "Só ajuda quando há deficiência de biotina, o que é raro. Além disso, pode alterar exames de sangue, como os da tireoide e do coração."},
   {"q": "Qual ferritina é boa para o cabelo?", "a": "Não existe um número mágico. Valores baixos se associam à queda, e a meta de reposição é definida pelo médico conforme o seu caso."},
   {"q": "Posso tomar polivitamínico por conta própria?", "a": "Não é recomendado. Vitamina em excesso também faz mal, e algumas pioram a queda."}
  ],
  "evid": ["Revisão sobre vitaminas e minerais na queda de cabelo encontrou associação da queda com deficiência de ferro e vitamina D, e destacou que repor sem deficiência não tem benefício comprovado; excesso de vitamina A e de selênio pode causar queda.", "Análise sobre biotina concluiu que não há evidência de benefício para quem não tem deficiência.", "A agência americana FDA alertou que a biotina pode interferir em exames de laboratório, como os de tireoide e de troponina."],
  "refs": ["Almohanna HM et al. The role of vitamins and minerals in hair loss: a review. Dermatol Ther (Heidelb), 2019.", "Soleymani T, Lo Sicco K, Shapiro J. The infatuation with biotin supplementation: is there truth behind its rising popularity? J Drugs Dermatol, 2017.", "U.S. Food and Drug Administration. Biotin (vitamin B7): safety communication — may interfere with lab tests, 2017/2019."],
  "secao_extra": VOLTAR_HUB, "local": True, "rel": ["exames-para-queda-de-cabelo", "queda-cabelo-apos-emagrecimento"]
 },
 {
  "slug": "caspa-e-dermatite-seborreica", "nome": "Caspa e dermatite seborreica", "kick": "Coceira e descamação no couro cabeludo", "tipo": "terapia",
  "foto": "/s/img/pedro-wood-luz2.jpg", "assunto": "caspa e dermatite seborreica",
  "title": "Caspa e dermatite seborreica: tratamento | Curae Santé, São José/SC",
  "description": "Caspa e dermatite seborreica: coceira, descamação e vermelhidão no couro cabeludo e no rosto. Causas, tratamentos, xampus e quando procurar médico. São José/SC.",
  "h1": "Caspa e dermatite seborreica",
  "lead": "Coceira, flocos brancos ou amarelados e couro cabeludo avermelhado, às vezes também nas sobrancelhas, ao lado do nariz e atrás das orelhas. É muito comum, tem controle, e o tratamento certo depende de confirmar que é isso mesmo.",
  "oque": "A caspa é a forma mais leve da dermatite seborreica, uma inflamação da pele em áreas com mais oleosidade. Está ligada a uma levedura que vive normalmente na pele (Malassezia) e à forma como cada pessoa reage a ela. Piora com estresse, frio, noites mal dormidas e algumas doenças. É crônica, vai e volta, mas responde bem a xampus e loções específicos, com antifúngicos como o cetoconazol e anti-inflamatórios em períodos curtos. Psoríase, dermatite de contato e micose do couro cabeludo podem parecer caspa e têm tratamentos diferentes.",
  "para": ["Flocos brancos ou amarelados no couro cabeludo", "Coceira e vermelhidão que vão e voltam", "Descamação nas sobrancelhas, ao lado do nariz ou atrás das orelhas", "Caspa que não melhora com xampu comum"],
  "nao_kick": "Na consulta", "nao_titulo": "O que diferenciar",
  "nao": ["Psoríase do couro cabeludo, com placas grossas e bem delimitadas", "Dermatite de contato por tintura ou produtos", "Micose do couro cabeludo, principalmente em crianças", "Queda de cabelo associada, que pede investigação própria"],
  "como": [["Consulta", "Exame do couro cabeludo e da pele do rosto, com tricoscopia quando ajuda."], ["Tratamento da crise", "Xampus e loções com antifúngico e, por pouco tempo, anti-inflamatório."], ["Manutenção", "Uso do xampu específico uma ou duas vezes por semana para evitar a volta."], ["Retorno", "Ajuste do tratamento conforme a resposta e as crises."]],
  "riscos_titulo": "Cuidados",
  "riscos": "Corticoide no couro cabeludo é útil por curtos períodos, mas o uso contínuo sem orientação pode afinar a pele. Alguns xampus ressecam o cabelo, o que é ajustado com condicionador nas pontas. Se houver feridas, dor ou queda em placas, a avaliação deve ser antecipada.",
  "aviso": "<strong>Resultados variam de pessoa para pessoa.</strong> A dermatite seborreica é crônica: o objetivo é controlar e espaçar as crises.",
  "faq": [
   {"q": "Caspa faz cair cabelo?", "a": "A caspa em si não costuma causar calvície, mas a inflamação e o hábito de coçar podem piorar a queda. Muitas vezes a pessoa tem as duas coisas juntas, e as duas são tratadas."},
   {"q": "Dermatite seborreica tem cura?", "a": "Não tem cura definitiva, mas tem controle. Com o tratamento de manutenção, as crises ficam mais raras e mais leves."},
   {"q": "Qual o melhor xampu para caspa?", "a": "Os mais estudados têm antifúngicos como cetoconazol, piritionato de zinco ou sulfeto de selênio. A escolha e a frequência dependem do seu couro cabeludo."},
   {"q": "Lavar o cabelo todo dia piora?", "a": "Não. Para quem tem dermatite seborreica, lavar com frequência costuma ajudar a controlar a oleosidade e a descamação."}
  ],
  "evid": ["Revisões descrevem a dermatite seborreica e a caspa como parte de um mesmo espectro, ligado à levedura Malassezia e à resposta inflamatória da pele.", "Revisão Cochrane concluiu que antifúngicos tópicos, como o cetoconazol, são eficazes no controle da dermatite seborreica em curto prazo.", "Diretrizes de atenção primária recomendam antifúngicos tópicos como base e anti-inflamatórios por curtos períodos nas crises."],
  "refs": ["Borda LJ, Wikramanayake TC. Seborrheic dermatitis and dandruff: a comprehensive review. J Clin Investig Dermatol, 2015.", "Okokon EO et al. Topical antifungals for seborrhoeic dermatitis. Cochrane Database Syst Rev, 2015.", "Clark GW, Pope SM, Jaboori KA. Diagnosis and treatment of seborrheic dermatitis. Am Fam Physician, 2015."],
  "secao_extra": VOLTAR_HUB, "local": True, "rel": ["couro-cabeludo-coceira-descamacao", "microbioma-couro-cabeludo"]
 },
]

TEMPOS_TRICO = {
 "tricologia": ("Depende do diagnóstico: algumas quedas são temporárias, outras são crônicas e pedem tratamento contínuo.", "Consultas de acompanhamento em geral a cada 3 a 6 meses, com fotos.", "A queda costuma diminuir em 2 a 3 meses de tratamento, quando a causa é tratável.", "Ganho de densidade avaliado em geral entre 6 e 12 meses."),
 "efluvio-telogeno": ("A queda costuma durar de 3 a 6 meses depois que a causa é corrigida.", "Retorno em geral em 2 a 3 meses, com exames quando necessário.", "A queda diminui em geral 2 a 3 meses depois dos ajustes.", "O volume se recupera em geral entre 6 e 12 meses."),
 "queda-de-cabelo-pos-parto": ("Em geral melhora entre 6 e 12 meses depois do parto.", "Retorno em geral em 2 a 3 meses.", "A queda costuma diminuir alguns meses depois do pico.", "O volume se recupera em geral até 12 meses depois do parto."),
 "alopecia-areata": ("A doença pode ir e voltar. As placas tratadas podem ficar estáveis por longos períodos.", "Retornos em geral a cada 4 a 8 semanas no começo, depois mais espaçados.", "Fios novos aparecem em geral entre 1 e 3 meses de tratamento.", "Recrescimento avaliado em geral entre 3 e 12 meses, conforme a extensão."),
 "queda-de-cabelo-e-vitaminas": ("A melhora se mantém enquanto o nível da vitamina ou do ferro se mantém adequado.", "Novo exame em geral em 2 a 3 meses de reposição.", "A queda costuma diminuir 2 a 3 meses depois da correção.", "O volume se recupera em geral entre 6 e 12 meses."),
 "caspa-e-dermatite-seborreica": ("É crônica: o controle se mantém com o tratamento de manutenção.", "Xampu específico em geral 1 a 2 vezes por semana na manutenção.", "Em geral 1 a 2 semanas depois de começar o tratamento da crise.", "Controle das crises avaliado em 1 a 2 meses."),
 "lobuloplastia-alargador": ("A correção é duradoura.", "Em geral uma cirurgia. Furos muito grandes podem precisar de mais de um tempo. Retirada de pontos em 7 a 14 dias.", "Logo após a cirurgia.", "A cicatriz amadurece em alguns meses. Furar de novo só depois da liberação médica."),
 "lobuloplastia-lobulo-rasgado": ("A correção é duradoura, desde que se evitem brincos pesados.", "Uma única cirurgia. Retirada de pontos em 7 a 14 dias.", "Logo após a cirurgia.", "A cicatriz amadurece em alguns meses. Furar de novo só depois da liberação médica."),
}

LOBULO = [
 {
  "slug": "lobuloplastia-alargador", "nome": "Lobuloplastia de alargador", "kick": "Fechar o furo do alargador",
  "foto": "/s/img/pedro-cirurgia.jpg", "assunto": "lobuloplastia de alargador (fechar o furo da orelha)",
  "title": "Lobuloplastia de alargador: fechar o furo da orelha | Curae Santé, São José/SC",
  "description": "Fechar o furo do alargador na orelha: como é a lobuloplastia com anestesia local, quando o furo não fecha sozinho, recuperação, cicatriz e quando furar de novo. São José/SC.",
  "h1": "Lobuloplastia de alargador",
  "lead": "Tirou o alargador e o furo não fechou? Furos grandes raramente voltam ao normal sozinhos. A correção é feita no consultório, com anestesia local, e devolve o formato do lóbulo.",
  "oque": "O alargador estica a pele do lóbulo aos poucos. Furos pequenos podem diminuir depois que o alargador é retirado, mas, a partir de certo tamanho, a pele fica frouxa e o furo não fecha mais. Na lobuloplastia de alargador, o anel de pele esticada é retirado e o lóbulo é reconstruído com pontos, às vezes com pequenos retalhos para devolver o contorno arredondado. A técnica depende do tamanho do furo e da quantidade de pele que sobrou.",
  "para": ["Furo de alargador que não fechou depois de retirar a peça", "Lóbulo com pele frouxa ou caída", "Quem precisa fechar o furo para trabalho, concurso ou por estética", "Quem quer voltar a usar brinco comum depois"],
  "nao_kick": "Antes de corrigir", "nao_titulo": "Quando avaliar com mais cuidado",
  "nao": ["Furo ainda com alargador ou inflamado: retirar a peça e esperar a pele acalmar", "Infecção ativa no lóbulo: tratar primeiro", "Histórico de queloide: conversar antes, porque muda o cuidado", "Uso de remédio que afina o sangue: avaliar antes"],
  "como": [["Avaliação", "Exame do lóbulo, medida do furo e escolha da técnica."], ["Anestesia", "Anestesia local no lóbulo; o procedimento não dói."], ["Reconstrução", "Retirada do anel de pele esticada e fechamento em camadas, com desenho para o lóbulo ficar arredondado."], ["Cuidados e retorno", "Curativo simples, retirada dos pontos em cerca de 1 a 2 semanas e novo furo só depois que a cicatriz amadurecer."]],
  "riscos_titulo": "Recuperação e riscos",
  "riscos": "O incômodo costuma ser leve. Podem surgir inchaço, roxo, infecção, abertura de pontos e uma pequena irregularidade na borda do lóbulo. O lóbulo pode ficar um pouco menor que o outro, porque a pele esticada é retirada. Em quem tem tendência, pode se formar queloide.",
  "aviso": "<strong>Resultados variam de pessoa para pessoa.</strong> Não use brinco no lado operado até a liberação no retorno. Procure a clínica se houver febre, vermelhidão que aumenta ou secreção.",
  "evid": ["Uma revisão sistemática de técnicas de correção do lóbulo da orelha reuniu diversas abordagens, de corte reto a zigue-zague e retalhos, e considerou todas simples e eficazes, com poucas complicações.", "Nos furos grandes, como os de alargador, a escolha da técnica depende do tamanho do defeito e da pele disponível. Muitos autores recomendam fazer o novo furo depois, em outro ponto."],
  "refs": ["Nassour N, Watfa W. Outcomes and complications of traumatic ear lobe repair techniques: a systematic review. J Cosmet Dermatol, 2022.", "Watson D. Torn earlobe repair. Otolaryngol Clin North Am, 2002."],
  "faq": [
   {"q": "O furo do alargador fecha sozinho?", "a": "Furos pequenos podem diminuir com o tempo depois de retirar o alargador. Furos maiores raramente fecham, porque a pele fica esticada e frouxa. Nesses casos, a correção é cirúrgica."},
   {"q": "Dói?", "a": "A anestesia local tira a dor durante o procedimento. Depois, o incômodo costuma ser leve."},
   {"q": "Fica cicatriz?", "a": "Fica uma cicatriz fina, em geral discreta. Em quem tem tendência a queloide, o risco é maior e é conversado antes."},
   {"q": "Posso usar brinco depois?", "a": "Sim, depois que a cicatriz amadurecer. O novo furo é feito em outro ponto, fora da cicatriz, no tempo combinado no retorno."}
  ],
  "rel": [], "local": True
 },
 {
  "slug": "lobuloplastia-lobulo-rasgado", "nome": "Lobuloplastia de lóbulo rasgado", "kick": "Lóbulo rasgado por brinco",
  "foto": "/s/img/pedro-cirurgia.jpg", "assunto": "lobuloplastia (lóbulo rasgado por brinco)",
  "title": "Lóbulo da orelha rasgado por brinco: lobuloplastia | Curae Santé, São José/SC",
  "description": "Lóbulo da orelha rasgado ou furo alargado pelo peso do brinco: como é a correção com anestesia local, recuperação, cicatriz e quando furar de novo. São José/SC.",
  "h1": "Lóbulo rasgado por brinco",
  "lead": "O furo que foi alargando com o peso do brinco, ou o lóbulo que rasgou de vez num puxão. A correção é feita no consultório, com anestesia local, e em geral leva menos de uma hora.",
  "oque": "Brincos pesados vão alongando o furo com os anos, até ele virar um rasgo parcial, e um puxão pode rasgar o lóbulo por completo. A pele do trajeto rasgado já está cicatrizada e não volta a colar sozinha. Na lobuloplastia, essa pele é retirada e as bordas são unidas com pontos na frente e atrás do lóbulo. Em alguns casos, a borda é desenhada em zigue-zague para a cicatriz não puxar. Também é possível preservar parte do furo, conforme a técnica escolhida.",
  "para": ["Furo alongado, em que o brinco já não para reto", "Lóbulo rasgado por completo", "Rasgo de um puxão de criança, roupa ou acidente", "Quem quer voltar a usar brinco"],
  "nao_kick": "Antes de corrigir", "nao_titulo": "Quando avaliar com mais cuidado",
  "nao": ["Queloide na orelha: é outro tratamento, com retirada e medicação para evitar que volte", "Infecção ativa no furo: tratar primeiro", "Uso de remédio que afina o sangue: avaliar antes", "Histórico de queloide em outras cicatrizes: avisar na consulta"],
  "como": [["Avaliação", "Exame do lóbulo e escolha da técnica pelo tamanho do rasgo e pelo desejo de voltar a usar brinco."], ["Anestesia", "Anestesia local no lóbulo; o procedimento não dói."], ["Correção", "Retirada da pele do trajeto rasgado e pontos na frente e atrás do lóbulo."], ["Cuidados e retorno", "Curativo simples, retirada dos pontos em cerca de 1 a 2 semanas e novo furo só depois que a cicatriz amadurecer."]],
  "riscos_titulo": "Recuperação e riscos",
  "riscos": "O incômodo costuma ser leve, controlado com analgésico comum. Podem surgir inchaço, roxo, infecção e uma pequena depressão na borda do lóbulo, que tende a melhorar com o tempo. Em quem tem tendência, pode se formar queloide.",
  "aviso": "<strong>Resultados variam de pessoa para pessoa.</strong> Para evitar que o problema volte, prefira brincos leves no novo furo e tire os brincos para dormir.",
  "evid": ["Uma revisão sistemática de 26 estudos reuniu seis grupos de técnicas de correção do lóbulo rasgado, de corte reto a zigue-zague e retalhos. Todas foram consideradas simples e eficazes, com poucas complicações.", "A técnica é escolhida pelo tipo de rasgo, parcial ou completo, e pela preferência do paciente. Muitos autores recomendam fazer o novo furo depois, em outro ponto."],
  "refs": ["Nassour N, Watfa W. Outcomes and complications of traumatic ear lobe repair techniques: a systematic review. J Cosmet Dermatol, 2022.", "Watson D. Torn earlobe repair. Otolaryngol Clin North Am, 2002.", "Sharma HK et al. Orifice preserving double opposing Z-plasty for partial split ear lobe repair: 25 cases. Dermatol Surg, 2018."],
  "faq": [
   {"q": "Lóbulo rasgado fecha sozinho?", "a": "Não. A pele do trajeto rasgado já cicatrizou e não volta a colar. A correção é feita com uma pequena cirurgia."},
   {"q": "Quando posso furar de novo?", "a": "Depois que a cicatriz amadurecer. O prazo é combinado no retorno, e o novo furo é feito fora da cicatriz."},
   {"q": "Dói?", "a": "A anestesia local tira a dor durante o procedimento. Depois, o incômodo costuma ser leve."},
   {"q": "Dá para corrigir as duas orelhas no mesmo dia?", "a": "Em geral, sim. A decisão é tomada na avaliação."}
  ],
  "rel": [], "local": True
 },
]
