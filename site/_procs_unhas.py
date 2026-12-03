# Páginas de unhas, hiperidrose e exame de pintas — 03/12/2026.
# Regras CFM: sem preço, sem promessa, sem antes/depois; remédio pelo nome genérico, com avaliação e receita.

_UNHAS_LINKS = [
 ("/servicos/micose-de-unha/", "Micose de unha"),
 ("/servicos/mancha-na-unha/", "Mancha na unha"),
 ("/servicos/unha-fraca-e-quebradica/", "Unha fraca e quebradiça"),
 ("/servicos/psoriase-de-unha/", "Psoríase de unha"),
 ("/servicos/unha-encravada/", "Unha encravada"),
 ("/blog/unha-encravada-o-que-fazer/", "Unha encravada: o que fazer"),
]
_CHIPS = ''.join(f'<a class="btn lined" style="padding:12px 20px;font-size:14px" href="{u}">{n}</a>' for u, n in _UNHAS_LINKS)
HUB_UNHAS = (f'<section class="pad-s cr"><div class="wrap"><span class="kick" data-fade>O que tratamos</span>'
             f'<h2 data-split style="font-size:clamp(30px,3.6vw,44px)">Problemas de unha</h2>'
             f'<p data-fade>Cada problema de unha tem causa e tratamento próprios. Veja cada um:</p>'
             f'<div class="chips" style="margin-top:16px" data-fade>{_CHIPS}</div></div></section>\n\n')
VOLTAR_UNHAS = ('<section class="pad-s"><div class="wrap narrow"><p data-fade><a href="/servicos/saude-das-unhas/" style="color:var(--dour)">'
                '← Saúde das unhas: todos os problemas de unha que avaliamos</a></p></div></section>\n\n')

UNHAS = [
 {
  "slug": "saude-das-unhas", "nome": "Saúde das unhas", "kick": "Unhas das mãos e dos pés", "tipo": "terapia",
  "foto": "/s/img/pes.jpg", "assunto": "unhas (consulta)",
  "title": "Médico para unhas em São José/SC: micose, manchas e unha fraca | Curae Santé",
  "description": "Consulta médica para problemas de unha em São José/SC, perto de Florianópolis: micose, mancha escura, unha fraca, psoríase e unha encravada. Diagnóstico e tratamento.",
  "h1": "Saúde das unhas",
  "lead": "Unha que engrossou, amarelou, descolou, ficou fraca ou ganhou uma mancha escura. Muitos problemas de unha parecem iguais e têm causas diferentes, por isso o tratamento certo começa por um diagnóstico.",
  "oque": "A unha cresce devagar e reflete o que acontece com ela e com o corpo: fungos, traumas repetidos, psoríase, deficiências e até doenças de pele mais sérias, como o melanoma, que pode aparecer como uma faixa escura. Na consulta, a unha é examinada a olho nu e com dermatoscópio (exame com aumento), e, quando preciso, é colhido material para exame de fungos ou feita biópsia. Com o diagnóstico, o tratamento é escolhido: remédios tópicos ou por via oral, cuidados com a unha, procedimentos ou pequena cirurgia.",
  "para": ["Unha grossa, amarelada ou esfarelando", "Mancha ou faixa escura na unha", "Unha fraca, que descama ou quebra fácil", "Unha esburacada ou descolando", "Unha encravada, inflamada ou com pus"],
  "nao_kick": "Na consulta", "nao_titulo": "O que é avaliado",
  "nao": ["Há quanto tempo a alteração existe e se mudou", "Exame da unha a olho nu e com dermatoscópio", "Exame de fungos ou biópsia, quando indicado", "Doenças, remédios e hábitos que afetam a unha"],
  "como": [["História", "Quando começou, quais unhas, traumas, esportes, calçados e doenças."], ["Exame", "Unhas examinadas a olho nu e com dermatoscópio, com fotos para acompanhar."], ["Exames", "Coleta para exame de fungos ou biópsia, quando necessário."], ["Tratamento", "Plano para o diagnóstico, com acompanhamento até a unha nova crescer."]],
  "riscos_titulo": "O que esperar",
  "riscos": "A unha da mão leva cerca de 6 meses para se renovar, e a do pé, de 12 a 18 meses. Por isso a melhora é avaliada no crescimento da unha nova, e não de um dia para o outro.",
  "aviso": "<strong>Resultados variam de pessoa para pessoa.</strong> Procure avaliação logo se surgir uma faixa escura nova, que alarga, ou mancha que passa para a pele ao redor da unha.",
  "faq": [
   {"q": "Qual médico trata unha?", "a": "O médico que cuida da pele também cuida das unhas, que fazem parte da pele. Na Curae Santé, o Dr. Pedro Schmitz (CRM/SC 38229) avalia problemas de unha e faz a cirurgia de unha encravada."},
   {"q": "Unha amarela é sempre micose?", "a": "Não. Psoríase, trauma, esmalte e outras condições podem deixar a unha amarelada ou grossa. Por isso, antes de tratar como micose, o ideal é confirmar."},
   {"q": "Mancha escura na unha é perigoso?", "a": "Na maioria das vezes é sangue de uma pancada ou pigmento benigno, mas uma faixa escura nova ou que muda precisa de avaliação, porque pode ser melanoma."},
   {"q": "Quanto tempo leva para a unha ficar boa?", "a": "Depende do problema e do crescimento da unha: cerca de 6 meses nas mãos e de 12 a 18 meses nos pés."}
  ],
  "evid": ["Revisões sobre micose de unha recomendam confirmar o diagnóstico com exame antes de tratar, porque outras doenças imitam a micose.", "Revisão sobre melanoníquia (faixa escura na unha) orienta avaliar faixas novas, largas, irregulares ou que se estendem à pele ao redor, pela possibilidade de melanoma."],
  "refs": ["Lipner SR, Scher RK. Onychomycosis: treatment and prevention of recurrence. J Am Acad Dermatol, 2019.", "Jefferson J, Rich P. Melanonychia. Dermatol Res Pract, 2012."],
  "secao_extra": HUB_UNHAS, "local": True, "rel": ["mancha-na-pele-quando-avaliar", "unha-encravada-o-que-fazer"]
 },
 {
  "slug": "micose-de-unha", "nome": "Micose de unha", "kick": "Onicomicose", "tipo": "terapia",
  "foto": "/s/img/pes.jpg", "assunto": "micose de unha",
  "title": "Micose de unha (onicomicose): tratamento em São José/SC | Curae Santé",
  "description": "Micose de unha (onicomicose): como reconhecer, se é contagiosa, remédios tópicos e por via oral, quanto tempo leva e como evitar que volte. São José/SC.",
  "h1": "Micose de unha",
  "lead": "Unha grossa, amarelada, esfarelando ou descolando, principalmente no dedão do pé. A micose de unha é comum, tem tratamento, mas pede paciência e diagnóstico certo, porque nem toda unha amarela é fungo.",
  "oque": "A onicomicose é a infecção da unha por fungos. É mais comum nos pés, em quem usa calçado fechado por muitas horas, frequenta piscinas e vestiários, tem diabetes, má circulação ou micose entre os dedos (pé de atleta). O tratamento depende de quantas unhas e de quanto de cada unha está afetada: em casos leves, esmaltes e soluções antifúngicas; nos mais extensos, remédios por via oral, como a terbinafina e o itraconazol, que precisam de avaliação, receita e, às vezes, exames. Como a unha do pé cresce devagar, o resultado é visto ao longo de muitos meses.",
  "para": ["Unha amarelada, esbranquiçada ou acastanhada", "Unha grossa, que esfarela por baixo", "Unha que descolou da pele", "Micose que voltou depois de tratar"],
  "nao_kick": "Antes de tratar", "nao_titulo": "O que confirmar",
  "nao": ["Se é mesmo fungo: psoríase e trauma podem imitar", "Exame micológico da unha, quando indicado", "Doenças do fígado e remédios em uso, antes de remédio por via oral", "Diabetes e circulação, que aumentam o risco"],
  "como": [["Consulta", "Exame das unhas e da pele dos pés, com dermatoscópio."], ["Confirmação", "Coleta de material da unha para exame de fungos quando necessário."], ["Tratamento", "Tópico, por via oral ou combinado, conforme a extensão. Às vezes, desbaste da unha."], ["Prevenção", "Cuidados com calçados, meias e micose entre os dedos para evitar que volte."]],
  "riscos_titulo": "Efeitos e cuidados",
  "riscos": "Remédios por via oral podem causar efeitos no estômago, no fígado e interações com outros remédios, por isso a escolha é individual e, às vezes, com exames de controle. Tratamentos tópicos têm poucos efeitos, mas levam mais tempo e funcionam melhor em casos leves. A micose pode voltar mesmo depois da cura.",
  "aviso": "<strong>Resultados variam de pessoa para pessoa.</strong> Não use remédio por via oral sem orientação médica.",
  "faq": [
   {"q": "Micose de unha é contagiosa?", "a": "Pode passar de uma unha para outra e entre pessoas, principalmente em ambientes úmidos como vestiários e piscinas. Não compartilhe alicates, toalhas e calçados."},
   {"q": "Qual o melhor remédio para micose de unha?", "a": "Depende da extensão. Em casos leves, esmaltes e soluções antifúngicas; nos mais extensos, remédios por via oral, que precisam de receita. A escolha é feita na consulta."},
   {"q": "Quanto tempo dura o tratamento?", "a": "Remédios por via oral costumam ser usados por cerca de 3 meses nas unhas dos pés, mas a unha leva de 12 a 18 meses para crescer sadia por inteiro."},
   {"q": "Remédio caseiro funciona?", "a": "Não há boa evidência para receitas caseiras. Elas podem atrasar o tratamento certo."}
  ],
  "evid": ["Revisão Cochrane concluiu que a terbinafina por via oral é mais eficaz que outros antifúngicos para micose da unha do pé, com efeitos adversos em geral leves.", "Outra revisão Cochrane mostrou que tratamentos tópicos, como esmaltes e soluções antifúngicas, têm efeito menor, mais adequado a casos leves.", "Revisão do Journal of the American Academy of Dermatology destaca a alta taxa de volta da micose e medidas de prevenção."],
  "refs": ["Kreijkamp-Kaspers S et al. Oral antifungal medication for toenail onychomycosis. Cochrane Database Syst Rev, 2017.", "Foley K et al. Topical and device-based treatments for fungal infections of the toenails. Cochrane Database Syst Rev, 2020.", "Lipner SR, Scher RK. Onychomycosis: treatment and prevention of recurrence. J Am Acad Dermatol, 2019."],
  "secao_extra": VOLTAR_UNHAS, "local": True, "rel": []
 },
 {
  "slug": "mancha-na-unha", "nome": "Mancha na unha", "kick": "Faixa escura ou mancha", "tipo": "terapia",
  "foto": "/s/img/maos.jpg", "assunto": "mancha na unha",
  "title": "Mancha escura na unha: o que pode ser? | Curae Santé, São José/SC",
  "description": "Mancha ou faixa escura na unha da mão ou do pé: pancada, pigmento benigno ou melanoma? Sinais de alerta, quando procurar médico e como é a avaliação. São José/SC.",
  "h1": "Mancha na unha",
  "lead": "Na maioria das vezes é sangue de uma pancada ou um pigmento benigno. Mas uma faixa escura nova, que alarga ou que mancha a pele ao redor da unha, precisa ser avaliada: pode ser um melanoma, que na unha costuma ser descoberto tarde.",
  "oque": "A mancha escura na unha pode ter várias origens. O hematoma (sangue preso) depois de uma pancada é o mais comum: costuma ser arroxeado e vai subindo com o crescimento da unha. A melanoníquia é uma faixa marrom ou preta no sentido do comprimento da unha, causada por pigmento; é frequente e benigna em pessoas de pele mais escura e pode surgir por remédios ou trauma. Em uma minoria, a faixa é sinal de melanoma da unha (melanoma subungueal). O exame com dermatoscópio ajuda a diferenciar, e, quando há dúvida, a biópsia confirma.",
  "para": ["Faixa marrom ou preta nova na unha", "Faixa que está ficando mais larga ou mais escura", "Mancha que passou para a pele ao redor da unha", "Mancha escura que não sobe com o crescimento da unha"],
  "nao_kick": "Sinais de alerta", "nao_titulo": "Quando procurar logo",
  "nao": ["Faixa com mais de 3 mm ou que alarga", "Cores irregulares ou bordas borradas", "Pigmento na pele da cutícula ou da ponta do dedo", "Unha que deforma, racha ou sangra sem motivo"],
  "como": [["História", "Quando a mancha apareceu, pancadas, remédios e se ela mudou."], ["Dermatoscopia", "Exame da unha com aumento para ver o padrão do pigmento."], ["Acompanhamento ou biópsia", "Fotos para comparar com o tempo ou biópsia quando há dúvida."], ["Resultado", "Conversa sobre o diagnóstico e o próximo passo."]],
  "riscos_titulo": "Sobre a biópsia",
  "riscos": "Quando indicada, a biópsia da unha é feita com anestesia local. Pode deixar uma alteração no formato da unha, conversada antes. Ela é feita quando o benefício de confirmar o diagnóstico supera esse risco.",
  "aviso": "<strong>Na dúvida, avalie.</strong> O melanoma da unha descoberto cedo tem tratamento muito mais simples.",
  "faq": [
   {"q": "Mancha preta na unha é câncer?", "a": "Na maioria das vezes não: é sangue de pancada ou pigmento benigno. Mas uma faixa nova, que alarga ou mancha a pele ao redor, precisa de avaliação."},
   {"q": "Como saber se é hematoma?", "a": "O hematoma costuma aparecer depois de uma pancada, é arroxeado e sobe à medida que a unha cresce. Se a mancha não sobe em algumas semanas, vale avaliar."},
   {"q": "Mancha na unha do pé é perigoso?", "a": "No pé, o mais comum é trauma do calçado. Mas o melanoma também pode aparecer no dedão do pé, por isso faixas escuras que não somem merecem exame."},
   {"q": "Precisa de biópsia?", "a": "Nem sempre. Muitas manchas são acompanhadas com fotos e dermatoscopia. A biópsia é feita quando há sinais de alerta ou dúvida."}
  ],
  "evid": ["Revisão sobre melanoníquia descreve as causas benignas mais comuns, como pigmento racial, trauma e remédios, e os sinais que sugerem melanoma.", "A regra ABCDEF para melanoma da unha usa idade, cor e largura da faixa, mudança, dedo afetado e extensão do pigmento à pele como sinais de alerta."],
  "refs": ["Jefferson J, Rich P. Melanonychia. Dermatol Res Pract, 2012.", "Levit EK et al. The ABC rule for clinical detection of subungual melanoma. J Am Acad Dermatol, 2000."],
  "secao_extra": VOLTAR_UNHAS, "local": True, "rel": ["mancha-na-pele-quando-avaliar"]
 },
 {
  "slug": "unha-fraca-e-quebradica", "nome": "Unha fraca e quebradiça", "kick": "Unha que descama e quebra", "tipo": "terapia",
  "foto": "/s/img/maos.jpg", "assunto": "unha fraca e quebradiça",
  "title": "Unha fraca e quebradiça: falta de qual vitamina? | Curae Santé, São José/SC",
  "description": "Unha fraca, que descama e quebra fácil: causas mais comuns, quando é falta de vitamina ou ferro, o que ajuda de verdade e quando procurar médico. São José/SC.",
  "h1": "Unha fraca e quebradiça",
  "lead": "Unha que descama em camadas, racha na ponta ou quebra com qualquer coisa. Na maioria das vezes a causa está no dia a dia, como água, produtos de limpeza e acetona, mas às vezes é sinal de deficiência ou de doença.",
  "oque": "A unha fraca, ou onicosquizia (unha que descama em camadas), é muito comum, principalmente em mulheres e com o passar dos anos. O que mais contribui é molhar e secar as mãos muitas vezes, detergentes, removedor de esmalte e unhas em gel ou acrigel, que ressecam a lâmina. Deficiência de ferro, alterações da tireoide, psoríase e algumas outras doenças também podem enfraquecer a unha. O tratamento começa por proteger a unha e hidratar; suplementos só ajudam quando há deficiência comprovada.",
  "para": ["Unha que descama em camadas na ponta", "Unha que quebra ou racha com facilidade", "Unha fraca depois de gel ou acrigel", "Unha fraca junto com queda de cabelo ou cansaço"],
  "nao_kick": "Na investigação", "nao_titulo": "O que é avaliado",
  "nao": ["Hábitos: água, detergentes, acetona, gel e acrigel", "Ferritina e hemograma, quando há sinais de deficiência", "Tireoide, conforme o caso", "Sinais de psoríase ou micose na unha"],
  "como": [["Consulta", "Exame das unhas e da pele das mãos, e conversa sobre hábitos."], ["Exames", "Quando indicados, para deficiências e tireoide."], ["Cuidados", "Luvas para tarefas com água, hidratante nas unhas e pausas no esmalte em gel."], ["Tratamento", "Reposição do que estiver baixo e tratamento de doença associada, se houver."]],
  "riscos_titulo": "Cuidado com suplementos",
  "riscos": "Biotina é muito vendida para unha, mas a evidência é fraca e ela pode alterar exames de sangue, como os da tireoide. Repor ferro ou vitaminas sem deficiência não fortalece a unha. O ideal é decidir com base em exames.",
  "aviso": "<strong>Resultados variam de pessoa para pessoa.</strong> A unha da mão leva cerca de 6 meses para se renovar, então a melhora aparece aos poucos.",
  "faq": [
   {"q": "Unha fraca é falta de qual vitamina?", "a": "A deficiência de ferro é a mais associada. Mas na maioria das pessoas a causa é o ressecamento por água, detergentes e acetona. Só exames dizem se falta alguma coisa."},
   {"q": "Biotina fortalece a unha?", "a": "Há alguns estudos pequenos, mas a evidência é fraca. Além disso, a biotina pode alterar exames de sangue. Converse antes de usar."},
   {"q": "Unha em gel enfraquece a unha?", "a": "O uso repetido de gel e acrigel, a lixa e a remoção com acetona ressecam e afinam a unha. Pausas entre as aplicações ajudam."},
   {"q": "Unha fraca e cabelo caindo têm relação?", "a": "Podem ter, quando a causa é deficiência de ferro ou alteração da tireoide. Nesses casos, vale investigar."}
  ],
  "evid": ["Revisão sobre unhas quebradiças descreve o ressecamento por água, detergentes e solventes como principal causa, e o tratamento baseado em proteção e hidratação.", "A mesma revisão aponta que a evidência para biotina é limitada a estudos pequenos, e que deficiências como a de ferro devem ser investigadas quando há suspeita."],
  "refs": ["Chessa MA et al. Pathogenesis, clinical signs and treatment recommendations in brittle nails: a review. Dermatol Ther (Heidelb), 2020.", "Almohanna HM et al. The role of vitamins and minerals in hair loss: a review. Dermatol Ther (Heidelb), 2019."],
  "secao_extra": VOLTAR_UNHAS, "local": True, "rel": ["deficiencia-ferro-ferritina"]
 },
 {
  "slug": "psoriase-de-unha", "nome": "Psoríase de unha", "kick": "Unha esburacada ou descolando", "tipo": "terapia",
  "foto": "/s/img/maos.jpg", "assunto": "psoríase de unha",
  "title": "Psoríase de unha: sinais e tratamento | Curae Santé, São José/SC",
  "description": "Psoríase de unha: furinhos, unha descolando, manchas amareladas e unha grossa. Como diferenciar de micose, tratamentos e relação com a psoríase das articulações. São José/SC.",
  "h1": "Psoríase de unha",
  "lead": "Pequenos furinhos na superfície, unha descolando da pele, manchas amareladas ou unha grossa. A psoríase de unha é muitas vezes confundida com micose, e tratar como fungo não resolve.",
  "oque": "A psoríase é uma doença inflamatória da pele que pode atingir as unhas, junto com placas na pele ou, às vezes, sozinha. Os sinais mais comuns são pequenos furos na unha (pitting), descolamento da ponta (onicólise), manchas cor de salmão ou amareladas e unha grossa e esfarelando. Quem tem psoríase nas unhas tem mais risco de artrite psoriásica, que afeta as articulações, por isso vale perguntar sobre dores. O tratamento vai de medicações locais e aplicações na região da unha até tratamentos por via oral ou imunobiológicos nos casos mais extensos, sempre com avaliação e receita.",
  "para": ["Furinhos na superfície da unha", "Unha descolando da pele na ponta", "Manchas amareladas ou cor de salmão", "Unha grossa junto com placas de psoríase na pele"],
  "nao_kick": "Na consulta", "nao_titulo": "O que é avaliado",
  "nao": ["Diferenciar de micose, com exame de fungos se preciso", "Psoríase na pele e no couro cabeludo", "Dores ou inchaço nas articulações", "Quantas unhas estão afetadas e o impacto no dia a dia"],
  "como": [["Diagnóstico", "Exame das unhas e da pele, com dermatoscópio, e exame de fungos se houver dúvida."], ["Casos leves", "Medicações locais e cuidados para proteger a unha de traumas."], ["Casos extensos", "Tratamentos por via oral ou imunobiológicos, com exames e acompanhamento."], ["Acompanhamento", "Fotos e reavaliação, porque a unha leva meses para crescer."]],
  "riscos_titulo": "Efeitos e cuidados",
  "riscos": "Corticoide em creme usado por muito tempo pode afinar a pele ao redor. Aplicações na região da unha podem doer. Remédios por via oral e imunobiológicos exigem exames antes e durante o uso. Cada opção é explicada antes de começar.",
  "aviso": "<strong>Resultados variam de pessoa para pessoa.</strong> A psoríase é crônica: o objetivo é controlar e melhorar a unha que cresce.",
  "faq": [
   {"q": "Como diferenciar psoríase de micose de unha?", "a": "Furinhos na unha e placas de psoríase na pele sugerem psoríase. Mas as duas podem se parecer e até acontecer juntas, por isso o exame de fungos ajuda."},
   {"q": "Psoríase de unha tem cura?", "a": "Não tem cura, mas tem controle. Com tratamento, a unha nova pode crescer melhor."},
   {"q": "Psoríase de unha tem relação com as articulações?", "a": "Sim. Quem tem psoríase nas unhas tem mais risco de artrite psoriásica. Dores e inchaço nas articulações devem ser comentados na consulta."},
   {"q": "Esmalte piora?", "a": "Esmalte comum pode disfarçar, mas manicure agressiva, retirada de cutícula e traumas pioram a psoríase de unha."}
  ],
  "evid": ["Recomendações internacionais para psoríase de unha descrevem os sinais clínicos, a avaliação da gravidade e o tratamento escalonado, de medicações locais a tratamentos sistêmicos nos casos extensos ou com artrite."],
  "refs": ["Rigopoulos D et al. Recommendations for the definition, evaluation, and treatment of nail psoriasis in adult patients with no or mild skin psoriasis: a dermatologist and nail expert group consensus. J Am Acad Dermatol, 2019."],
  "secao_extra": VOLTAR_UNHAS, "local": True, "rel": []
 },
 {
  "slug": "hiperidrose", "nome": "Hiperidrose", "kick": "Suor excessivo",
  "foto": "/s/img/pedro-toxina.jpg", "assunto": "hiperidrose (suor excessivo)",
  "title": "Hiperidrose: tratamento do suor excessivo em São José/SC | Curae Santé",
  "description": "Hiperidrose (suor excessivo) nas axilas, mãos e pés: causas, antitranspirantes, toxina botulínica e outros tratamentos, quanto dura e o que esperar. São José/SC.",
  "h1": "Hiperidrose: suor excessivo",
  "lead": "Suor que molha a roupa, pinga das mãos ou atrapalha o trabalho e a vida social, mesmo sem calor ou esforço. A hiperidrose tem tratamento, e a toxina botulínica é uma das opções mais estudadas para as axilas.",
  "oque": "Na hiperidrose primária, as glândulas de suor de algumas regiões, como axilas, mãos, pés e rosto, trabalham além do necessário, sem uma doença por trás. Costuma começar na infância ou adolescência e ter casos na família. Quando o suor é no corpo todo ou começa na vida adulta, é preciso investigar causas como alterações hormonais, infecções e remédios. O tratamento começa com antitranspirantes específicos; quando não basta, a toxina botulínica aplicada na pele bloqueia o sinal para as glândulas e reduz o suor por meses. Há também remédios por via oral e outras técnicas, escolhidos caso a caso.",
  "para": ["Suor nas axilas que marca a roupa", "Mãos que suam a ponto de molhar papel ou celular", "Pés que suam muito, com mau cheiro ou micose", "Quem já tentou antitranspirante sem sucesso"],
  "nao": ["Gestação e amamentação, para a toxina botulínica", "Algumas doenças neuromusculares", "Infecção ativa no local", "Suor no corpo todo sem investigação da causa"],
  "como": [["Avaliação", "História do suor, regiões afetadas e exame. Investigação quando há suspeita de outra causa."], ["Primeira linha", "Antitranspirantes específicos, usados da forma certa."], ["Toxina botulínica", "Pequenas aplicações na pele da região, com agulha fina, em uma sessão."], ["Retorno", "Revisão para avaliar a resposta e planejar a reaplicação."]],
  "riscos": "Na axila, o efeito colateral mais comum é dor no momento das picadas e pequenos roxos. Nas mãos, pode haver perda temporária de força nos dedos. Algumas pessoas notam mais suor em outras regiões. O efeito dura alguns meses e varia entre pessoas.",
  "faq": [
   {"q": "Botox para suor funciona?", "a": "Na axila, estudos mostram redução importante do suor por vários meses. Nas mãos e nos pés também pode ser usado, com mais desconforto na aplicação."},
   {"q": "Quanto tempo dura?", "a": "Em geral de 4 a 9 meses na axila, podendo durar mais em algumas pessoas. Varia de pessoa para pessoa."},
   {"q": "Parar de suar na axila faz mal?", "a": "Não. A axila representa uma pequena parte do suor do corpo, e o resfriamento continua pelas outras regiões."},
   {"q": "Hiperidrose tem cura?", "a": "A hiperidrose primária não tem cura, mas tem controle com os tratamentos, que podem ser repetidos."}
  ],
  "evid": ["Estudo multicêntrico, duplo-cego, de 52 semanas mostrou que a toxina botulínica reduziu de forma importante o suor das axilas em comparação com placebo, com efeito que durou meses.", "Revisão do Journal of the American Academy of Dermatology resume as opções de tratamento, dos antitranspirantes à toxina botulínica, remédios por via oral e outras técnicas."],
  "refs": ["Lowe NJ et al. Botulinum toxin type A in the treatment of primary axillary hyperhidrosis: a 52-week multicenter double-blind, randomized, placebo-controlled study of efficacy and safety. J Am Acad Dermatol, 2007.", "Nawrocki S, Cha J. The etiology, diagnosis, and management of hyperhidrosis: a comprehensive review: therapeutic options. J Am Acad Dermatol, 2019."],
  "local": True, "rel": []
 },
 {
  "slug": "exame-de-pintas", "nome": "Exame de pintas e dermatoscopia", "kick": "Prevenção do câncer de pele",
  "foto": "/s/img/pedro-wood-luz.jpg", "assunto": "exame de pintas (dermatoscopia)",
  "title": "Exame de pintas e dermatoscopia em São José/SC | Curae Santé",
  "description": "Exame de pintas com dermatoscopia em São José/SC, perto de Florianópolis: quem deve fazer, como é, acompanhamento com fotos e quando retirar uma pinta.",
  "h1": "Exame de pintas e dermatoscopia",
  "lead": "Um exame da pele inteira, pinta por pinta, com dermatoscópio. É a forma mais simples de encontrar cedo o câncer de pele, o mais comum do Brasil, e de evitar retirar pintas que não precisam.",
  "oque": "No exame de pintas, a pele do corpo todo é examinada, inclusive couro cabeludo, unhas, plantas dos pés e regiões que a pessoa não vê. As pintas que chamam atenção são analisadas com o dermatoscópio, um aparelho de aumento com luz especial que mostra estruturas invisíveis a olho nu. Pintas que precisam de acompanhamento são fotografadas para comparar nas próximas consultas. Quando há sinais de alerta, a pinta é retirada com anestesia local e enviada para biópsia.",
  "para": ["Muitas pintas (mais de 50) ou pintas grandes e irregulares", "Pinta nova, que mudou, coça ou sangra", "Casos de melanoma na família", "Pele clara, que queima fácil, ou histórico de muitas queimaduras de sol", "Quem já teve câncer de pele"],
  "nao_kick": "Sinais de alerta", "nao_titulo": "O ABCDE das pintas",
  "nao": ["A de assimetria: uma metade diferente da outra", "B de bordas irregulares", "C de cores diferentes na mesma pinta", "D de diâmetro maior que 6 mm", "E de evolução: pinta que mudou"],
  "como": [["Conversa", "História de pintas, sol, queimaduras e casos na família."], ["Exame da pele inteira", "Do couro cabeludo às plantas dos pés, incluindo unhas."], ["Dermatoscopia", "Análise das pintas suspeitas e fotos para acompanhamento."], ["Conduta", "Acompanhar, retirar com biópsia ou orientar o próximo exame."]],
  "riscos_titulo": "O que esperar",
  "riscos": "O exame em si não dói e não tem risco. Se for preciso retirar uma pinta, o procedimento é feito com anestesia local e deixa uma pequena cicatriz. O intervalo entre os exames é definido pelo seu risco.",
  "aviso": "<strong>Nenhum exame substitui a atenção a mudanças.</strong> Procure avaliação se uma pinta mudar entre as consultas.",
  "faq": [
   {"q": "Quem deve fazer exame de pintas?", "a": "Especialmente quem tem muitas pintas, pele clara, histórico de queimaduras de sol, casos de melanoma na família ou já teve câncer de pele. Mas qualquer pinta que mude merece avaliação."},
   {"q": "De quanto em quanto tempo?", "a": "Depende do risco: de uma vez por ano a intervalos menores para quem tem risco alto. É combinado na consulta."},
   {"q": "Dermatoscopia dói?", "a": "Não. O aparelho apenas encosta na pele, como uma lupa com luz."},
   {"q": "Preciso tirar todas as pintas?", "a": "Não. A maioria é benigna. O exame serve justamente para escolher quais acompanhar e quais retirar."}
  ],
  "evid": ["Metanálise mostrou que a dermatoscopia aumenta a precisão do diagnóstico de melanoma em comparação com o exame a olho nu.", "Metanálise de acompanhamento digital de pintas mostrou que comparar fotos ao longo do tempo ajuda a detectar melanomas iniciais que não tinham sinais claros no primeiro exame.", "O câncer de pele é o tipo de câncer mais comum no Brasil, segundo o Instituto Nacional de Câncer."],
  "refs": ["Vestergaard ME et al. Dermoscopy compared with naked eye examination for the diagnosis of primary melanoma: a meta-analysis. Br J Dermatol, 2008.", "Salerni G et al. Meta-analysis of digital dermoscopy follow-up of melanocytic skin lesions: a study on behalf of the International Dermoscopy Society. J Eur Acad Dermatol Venereol, 2013.", "Instituto Nacional de Câncer (INCA). Estimativa 2026-2028: incidência de câncer no Brasil."],
  "local": True, "rel": ["mancha-na-pele-quando-avaliar", "cuidados-pele-verao"]
 },
]

TEMPOS_UNHAS = {
 "saude-das-unhas": ("Depende do diagnóstico. A unha da mão se renova em cerca de 6 meses e a do pé em 12 a 18 meses.", "Retornos em geral a cada 2 a 3 meses, com fotos.", "A unha nova começa a crescer melhor em geral em 1 a 3 meses.", "Avaliado quando a unha nova cresce por inteiro: cerca de 6 meses nas mãos e 12 a 18 meses nos pés."),
 "micose-de-unha": ("Após a cura, a micose pode voltar; a prevenção ajuda a evitar.", "Remédio por via oral em geral por cerca de 3 meses nos pés; tópicos por mais tempo.", "A unha nova sadia começa a aparecer na base em geral em 2 a 3 meses.", "Em geral de 12 a 18 meses nos pés, o tempo da unha crescer por inteiro."),
 "mancha-na-unha": ("Depende da causa. Hematoma sobe e some com o crescimento da unha.", "Acompanhamento com fotos em geral a cada 3 a 6 meses, quando indicado.", "O hematoma costuma subir algumas semanas depois da pancada.", "O diagnóstico é definido no exame ou na biópsia, quando necessária."),
 "unha-fraca-e-quebradica": ("A melhora se mantém com os cuidados diários.", "Retorno em geral em 3 meses.", "Em geral 2 a 3 meses depois de mudar os hábitos ou corrigir deficiências.", "Em geral cerca de 6 meses, o tempo da unha da mão se renovar."),
 "psoriase-de-unha": ("É crônica: o controle se mantém com o tratamento.", "Retornos em geral a cada 2 a 3 meses.", "A unha nova costuma crescer melhor em 3 a 6 meses de tratamento.", "Em geral entre 6 e 12 meses."),
 "hiperidrose": ("Em geral de 4 a 9 meses na axila, podendo durar mais em algumas pessoas.", "Reaplicação quando o suor voltar, em geral 1 a 2 vezes por ano.", "Em geral de 2 a 7 dias.", "Em geral em 2 semanas."),
 "exame-de-pintas": ("O exame vale para aquele momento; as pintas são reavaliadas periodicamente.", "Em geral uma vez por ano, ou em intervalos menores para quem tem risco alto.", "O resultado do exame sai na própria consulta.", "Se houver biópsia, o resultado sai em geral em 2 a 3 semanas."),
}
