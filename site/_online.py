"""Páginas de consulta online (Pedro, 11/12/2026): uma por médico e uma por tema, cada uma com texto próprio.
Gera site/pages/online-*.html. Rodar: python3 site/_online.py && npm run build.
Regras: CFM (sem preço, sem promessa, sem 'dermatologista' para o Pedro), remédio pelo nome genérico com 'avaliação e receita'."""
import json, os
D = os.path.dirname(os.path.abspath(__file__)) + '/pages/'
MED = {
 'pedro': dict(nome='Dr. Pedro Schmitz', cargo='Médico · CRM/SC 38229', img='dr-pedro', slug='dr-pedro-schmitz', artigo='o',
               area='pele, cabelo, rotina de skincare e clínica geral'),
 'julia': dict(nome='Dra. Júlia Schmitz', cargo='Médica · CRM/SC 34242', img='dra-julia', slug='dra-julia-schmitz', artigo='a',
               area='emagrecimento, metabolismo e saúde hormonal da mulher'),
}
# tema: (slug, médico, título curto, h1, descrição SEO, lead, online[], preparar[], presencial[], faq[(q,a)], página presencial)
T = [
 ('acne', 'pedro', 'Acne', 'Acne: consulta online',
  'Consulta online para acne com o Dr. Pedro Schmitz (CRM/SC 38229): avaliação por vídeo e fotos, rotina de cuidados e receita digital, para todo o Brasil.',
  'Cravos, espinhas e caroços doloridos no rosto, nas costas ou no peito têm tratamento, e muita coisa pode ser feita por vídeo. Tratar cedo é o que mais protege contra as cicatrizes.',
  ['Avaliação do tipo e da gravidade da acne pelas fotos e pela câmera', 'Revisão do que você já usou e do que pode estar piorando', 'Rotina de cuidados por escrito, manhã e noite', 'Tratamento tópico e, quando indicado, por via oral, com avaliação e receita digital', 'Pedido de exames, quando necessário'],
  ['3 fotos do rosto (frente e lados) e, se for o caso, das costas e do peito', 'Lista dos produtos e remédios que usa ou já usou', 'Para mulheres: ciclo menstrual e anticoncepcional', 'Exames recentes, se tiver'],
  ['Caroços grandes e muito inflamados que precisam ser examinados de perto', 'Tratamento de cicatrizes com procedimentos', 'Alguns remédios com regras próprias de receita, que podem exigir consulta presencial'],
  [('Dá para tratar acne só com consulta online?', 'Na maioria dos casos, sim: avaliação, rotina e tratamento podem ser definidos por vídeo, com retornos para ajustar. Casos mais graves ou que pedem procedimento são encaminhados para a consulta presencial.'),
   ('A isotretinoína pode ser receitada online?', 'É um remédio com regras próprias de prescrição e que exige exames e acompanhamento. A indicação é feita em consulta, e a forma de receitar segue as normas vigentes; em alguns casos é preciso consulta presencial.')],
  '/servicos/acne/'),
 ('melasma', 'pedro', 'Melasma', 'Melasma: consulta online',
  'Consulta online para melasma e manchas com o Dr. Pedro Schmitz (CRM/SC 38229): avaliação por vídeo, protetor certo, clareadores e receita digital.',
  'Manchas acastanhadas na testa, nas bochechas e acima do lábio, que pioram no verão. O melasma tem controle, e boa parte do plano pode ser feita a distância.',
  ['Avaliação das manchas pelas fotos e pela câmera', 'Escolha do protetor solar com cor, que protege também da luz visível', 'Clareadores e, em casos selecionados, ácido tranexâmico, com avaliação e receita', 'Plano de manutenção, porque o melasma tende a voltar'],
  ['Fotos do rosto com luz natural, sem maquiagem', 'Produtos e clareadores que já usou', 'Uso de anticoncepcional, gravidez ou amamentação', 'Se já fez laser ou peeling, o que foi feito'],
  ['Dúvida se a mancha é melasma ou outra coisa, que pede exame com luz e aumento', 'Peelings e outros procedimentos'],
  [('Melasma tem cura?', 'Tem controle. O tratamento clareia as manchas, e a manutenção evita que voltem com o sol, o calor e as mudanças hormonais.'),
   ('Por que protetor com cor?', 'A cor protege também da luz visível, que piora o melasma. É uma das bases do tratamento.')],
  '/servicos/melasma/'),
 ('rosacea', 'pedro', 'Rosácea', 'Rosácea: consulta online',
  'Consulta online para rosácea e vermelhidão no rosto com o Dr. Pedro Schmitz (CRM/SC 38229): gatilhos, rotina para pele sensível e receita digital.',
  'Vermelhidão que vai e volta, ardência e espinhas que não são acne. A rosácea tem gatilhos que dá para identificar e tratamento que controla as crises.',
  ['Avaliação do tipo de rosácea pelas fotos e pela câmera', 'Mapa dos seus gatilhos (sol, calor, bebida, comida, estresse)', 'Rotina para pele sensível, sem produtos que irritam', 'Tratamento tópico e, quando indicado, por via oral, com avaliação e receita'],
  ['Fotos do rosto em dia de crise e em dia calmo, se possível', 'Produtos que usa e o que arde ou piora', 'Remédios que já tentou'],
  ['Vasinhos e vermelhidão fixa que pedem procedimentos', 'Inchaço ou alterações no nariz e nos olhos'],
  [('Rosácea é a mesma coisa que acne?', 'Não. Pode ter espinhas, mas a causa e o tratamento são diferentes, e alguns produtos de acne pioram a rosácea.'),
   ('Rosácea tem cura?', 'É uma condição crônica, com fases de melhora e de piora. O tratamento controla as crises e os sintomas.')],
  '/servicos/rosacea/'),
 ('rotina-de-skincare', 'pedro', 'Rotina de skincare', 'Rotina de skincare: consulta online',
  'Consulta online para montar ou revisar a sua rotina de skincare com o Dr. Pedro Schmitz (CRM/SC 38229): o que usar de manhã e à noite, sem desperdício.',
  'Muitos produtos e pouco resultado? Na consulta online, a rotina é montada para a sua pele, aproveitando o que você já tem e tirando o que não ajuda.',
  ['Identificação do seu tipo de pele e do que incomoda', 'Revisão dos produtos que você já tem, um por um', 'Rotina por escrito, manhã e noite, com a ordem de uso', 'Como introduzir ativos sem irritar a pele'],
  ['Fotos do rosto com luz natural, sem maquiagem', 'Foto ou lista dos produtos que usa (frente e rótulo)', 'O que você gostaria de melhorar'],
  ['Pintas, feridas ou lesões que precisam de exame', 'Procedimentos estéticos'],
  [('Preciso comprar produtos caros?', 'Não. A rotina é pensada para funcionar e caber no seu dia a dia, aproveitando o que você já tem quando faz sentido.'),
   ('Em quanto tempo vejo diferença?', 'Varia de pessoa para pessoa e do objetivo. A pele leva algumas semanas para responder, e o retorno serve para ajustar.')],
  '/servicos/pele-oleosa/'),
 ('queda-de-cabelo', 'pedro', 'Queda de cabelo', 'Queda de cabelo: consulta online',
  'Consulta online para queda de cabelo com o Dr. Pedro Schmitz (CRM/SC 38229): história, fotos, pedido de exames e plano de tratamento com receita digital.',
  'Cabelo caindo mais que o normal ou ficando ralo? A primeira etapa, que é entender a causa, pode começar por vídeo.',
  ['Conversa sobre quando começou, gatilhos e histórico na família', 'Avaliação pelas fotos do couro cabeludo', 'Pedido de exames de sangue', 'Plano de tratamento com receita digital, quando indicado'],
  ['Fotos do topo, das entradas e da nuca, com boa luz', 'Remédios, dietas ou emagrecimento recente', 'Exames recentes, se tiver'],
  ['Exame do couro cabeludo com aumento (tricoscopia)', 'Procedimentos como mesoterapia ou MMP capilar'],
  [('Queda de cabelo depois de emagrecer é normal?', 'Pode acontecer depois de perdas de peso rápidas, inclusive com remédios para emagrecer. Costuma ser temporária, mas vale investigar a causa.'),
   ('Vitamina resolve?', 'Só quando existe falta dela. Por isso os exames vêm antes da suplementação.')],
  '/servicos/tratamento-da-calvicie/'),
 ('dermatite-atopica', 'pedro', 'Dermatite atópica', 'Dermatite atópica: consulta online',
  'Consulta online para dermatite atópica (eczema) em adultos e crianças com o Dr. Pedro Schmitz (CRM/SC 38229): cuidados diários, crises e receita digital.',
  'Pele seca, coceira e placas vermelhas que vão e voltam. A dermatite atópica tem controle com cuidados diários e um plano para as crises.',
  ['Avaliação das lesões pelas fotos e pela câmera', 'Rotina de banho e hidratação por escrito', 'Plano para as crises, com avaliação e receita', 'Orientação para crianças e para os pais'],
  ['Fotos das áreas afetadas, de perto e de longe', 'Sabonetes, hidratantes e pomadas que já usou', 'O que piora: tecido, calor, estresse, alimentos'],
  ['Lesões com secreção, crostas amareladas ou febre', 'Casos extensos que pedem exame de perto'],
  [('Dermatite atópica tem cura?', 'É uma condição crônica, mas pode ficar muito tempo controlada com cuidados diários e tratamento das crises.'),
   ('Criança pode fazer consulta online?', 'Sim, com o responsável presente na chamada.')],
  '/servicos/dermatite-atopica/'),
 ('clinica-geral', 'pedro', 'Clínica geral', 'Clínica geral: consulta online',
  'Consulta médica online de clínica geral com o Dr. Pedro Schmitz (CRM/SC 38229): queixas do dia a dia, resultado de exames e orientação, com receita digital.',
  'Uma queixa que não passa, um exame para entender ou um tratamento para revisar. Muitas dúvidas de saúde podem ser resolvidas por vídeo, com calma.',
  ['Conversa sobre a sua queixa e o seu histórico', 'Leitura e explicação de exames', 'Orientação e, quando indicado, receita digital', 'Encaminhamento para especialista, quando necessário'],
  ['Exames recentes em PDF ou foto', 'Lista dos remédios que usa, com as doses', 'Anotações sobre os sintomas: quando começou e o que piora'],
  ['Sintomas de urgência: falta de ar, dor no peito, desmaio, febre alta persistente (procure um pronto-socorro)', 'Queixas que precisam de exame físico'],
  [('Consulta online serve para urgência?', 'Não. Em urgência, procure um pronto-socorro ou ligue 192.'),
   ('Recebo atestado e receita?', 'Quando indicados, sim, com assinatura digital válida em todo o Brasil.')],
  '/primeira-consulta/'),
 ('emagrecimento', 'julia', 'Emagrecimento', 'Emagrecimento: consulta online',
  'Acompanhamento online de emagrecimento com a Dra. Júlia Schmitz (CRM/SC 34242): investigação do que trava o peso, plano individual e acompanhamento por vídeo.',
  'Já tentou de tudo e o peso não sai, ou sai e volta? O acompanhamento online investiga o que trava o seu peso e ajusta o plano de perto, sem precisar sair de casa.',
  ['Investigação do histórico, da rotina, do sono e da alimentação', 'Pedido e leitura de exames', 'Plano individual, com ou sem remédios, com avaliação e receita', 'Retornos por vídeo para ajustar o plano'],
  ['Peso e altura atuais e histórico de dietas', 'Exames recentes, se tiver', 'Remédios e suplementos que usa', 'Medida da cintura, se possível'],
  ['Avaliação de composição corporal com aparelho', 'Casos que pedem exame físico detalhado'],
  [('Emagrecimento online funciona?', 'Para muitas pessoas, sim: o que mais ajuda é o acompanhamento frequente, e o vídeo facilita os retornos. Resultados variam de pessoa para pessoa.'),
   ('Preciso de remédio para emagrecer?', 'Nem sempre. A indicação depende da investigação e é decidida junto com você.')],
  '/servicos/programa-de-emagrecimento/'),
 ('canetas-para-emagrecer', 'julia', 'Canetas para emagrecer', 'Canetas para emagrecer: consulta online',
  'Consulta online sobre canetas para emagrecer: semaglutida (Ozempic, Wegovy) e tirzepatida (Mounjaro), com a Dra. Júlia Schmitz (CRM/SC 34242).',
  'As canetas para emagrecer, como a semaglutida (Ozempic, Wegovy) e a tirzepatida (Mounjaro), são remédios de receita. A consulta online avalia se fazem sentido para você e acompanha o tratamento com segurança.',
  ['Avaliação se a caneta é indicada para o seu caso', 'Pedido de exames antes de começar', 'Orientação sobre dose, efeitos colaterais e alimentação', 'Acompanhamento por vídeo, com avaliação e receita'],
  ['Peso, altura e histórico de doenças', 'Exames recentes, se tiver', 'Remédios que usa e se já usou alguma caneta'],
  ['Casos que pedem exame físico antes de começar', 'Efeitos colaterais importantes, que precisam de avaliação imediata'],
  [('Mounjaro ou Ozempic: qual é melhor?', 'Depende do seu caso. A tirzepatida (Mounjaro) e a semaglutida (Ozempic, Wegovy) agem de formas parecidas, mas com diferenças de efeito e de tolerância. A escolha é feita na consulta, com avaliação e receita.'),
   ('Posso comprar a caneta sem receita?', 'Não. São remédios de prescrição médica, que exigem avaliação, exames e acompanhamento.'),
   ('O que acontece quando parar?', 'O peso pode voltar se os hábitos não mudarem. Por isso o plano inclui alimentação, atividade física e o que fazer depois.')],
  '/servicos/canetas-para-emagrecer/'),
 ('menopausa', 'julia', 'Menopausa e perimenopausa', 'Menopausa e perimenopausa: consulta online',
  'Consulta online de menopausa e perimenopausa com a Dra. Júlia Schmitz (CRM/SC 34242): calores, insônia, humor e peso, com avaliação e plano individual.',
  'Calores, insônia, alterações de humor e ganho de peso. Na consulta online, a Dra. Júlia avalia os sintomas, pede exames e monta um plano para essa fase.',
  ['Conversa sobre os sintomas e o ciclo', 'Pedido e leitura de exames', 'Discussão das opções, com e sem reposição hormonal, com avaliação e receita', 'Retornos por vídeo para ajustar'],
  ['Data da última menstruação e como está o ciclo', 'Exames recentes, incluindo mamografia e preventivo, se tiver', 'Remédios e suplementos que usa'],
  ['Exame ginecológico e de mamas, que é feito presencialmente', 'Sangramentos fora do esperado'],
  [('Todo mundo pode fazer reposição hormonal?', 'Não. A indicação depende da história, dos exames e dos riscos de cada mulher, e é decidida em consulta.'),
   ('Perimenopausa começa com que idade?', 'Costuma começar entre os 40 e os 50 anos, mas varia. Os sintomas podem aparecer antes da última menstruação.')],
  '/servicos/perimenopausa/'),
 ('resistencia-a-insulina', 'julia', 'Resistência à insulina e pré-diabetes', 'Resistência à insulina e pré-diabetes: consulta online',
  'Consulta online para resistência à insulina e pré-diabetes com a Dra. Júlia Schmitz (CRM/SC 34242): exames, alimentação, atividade física e acompanhamento.',
  'Glicemia alterada, dificuldade para emagrecer e cansaço depois de comer. A resistência à insulina tem tratamento, e o acompanhamento pode ser por vídeo.',
  ['Leitura dos exames de glicemia, hemoglobina glicada e insulina', 'Plano de alimentação e de atividade física', 'Remédio, quando indicado, com avaliação e receita', 'Acompanhamento com novos exames'],
  ['Exames recentes de sangue', 'Peso, altura e medida da cintura', 'Histórico de diabetes na família'],
  ['Casos que pedem exame físico detalhado'],
  [('Pré-diabetes vira diabetes?', 'Pode virar, mas não é obrigatório. Mudanças de alimentação, atividade física e, em alguns casos, remédio reduzem esse risco.'),
   ('Resistência à insulina engorda?', 'Ela dificulta a perda de peso, principalmente na barriga. Tratar ajuda no emagrecimento.')],
  '/servicos/resistencia-a-insulina/'),
 ('ovario-policistico', 'julia', 'Ovário policístico (SOP)', 'Ovário policístico (SOP): consulta online',
  'Consulta online para síndrome dos ovários policísticos (SOP) com a Dra. Júlia Schmitz (CRM/SC 34242): ciclo, peso, acne e pelos, com exames e plano individual.',
  'Ciclo irregular, acne, excesso de pelos e dificuldade para emagrecer. A SOP mexe com o metabolismo, e o acompanhamento online ajuda a organizar o tratamento.',
  ['Avaliação dos sintomas e do ciclo', 'Pedido e leitura de exames', 'Plano para ciclo, peso e pele, com avaliação e receita', 'Acompanhamento por vídeo'],
  ['Datas das últimas menstruações', 'Exames e ultrassom recentes, se tiver', 'Remédios e anticoncepcional que usa'],
  ['Exame ginecológico e ultrassom, feitos presencialmente', 'Desejo de engravidar, que pede acompanhamento específico'],
  [('SOP tem cura?', 'É uma condição crônica, mas os sintomas podem ser bem controlados com tratamento e mudanças no estilo de vida.'),
   ('Quem tem SOP pode engravidar?', 'Sim, muitas mulheres engravidam. Quando há dificuldade, existe tratamento.')],
  '/servicos/ovario-policistico/'),
 ('hipotireoidismo', 'julia', 'Hipotireoidismo', 'Hipotireoidismo: consulta online',
  'Consulta online para hipotireoidismo com a Dra. Júlia Schmitz (CRM/SC 34242): leitura de exames, ajuste de dose e acompanhamento por vídeo.',
  'Cansaço, frio, intestino preso e ganho de peso. O hipotireoidismo é diagnosticado com exames, e o acompanhamento e o ajuste da dose podem ser feitos por vídeo.',
  ['Leitura dos exames de tireoide (TSH, T4 livre, anticorpos)', 'Início ou ajuste do tratamento, com avaliação e receita', 'Orientação sobre como e quando tomar o remédio', 'Acompanhamento com novos exames'],
  ['Exames de tireoide recentes', 'Dose atual do remédio, se já usa', 'Sintomas e há quanto tempo'],
  ['Nódulo no pescoço, que pede exame e ultrassom', 'Gravidez, que exige acompanhamento próximo'],
  [('Hipotireoidismo engorda?', 'Pode contribuir para o ganho de peso, mas costuma ser pouco. Com o tratamento certo, esse efeito melhora.'),
   ('Preciso tomar o remédio para sempre?', 'Na maioria dos casos, sim. A dose é ajustada com exames ao longo do tempo.')],
  '/servicos/hipotireoidismo/'),
 ('renovacao-de-receita', 'pedro', 'Renovação de receita', 'Renovação de receita: consulta online',
  'Consulta online para renovar receita de remédio de uso contínuo com o Dr. Pedro Schmitz (CRM/SC 38229): avaliação, exames e receita digital.',
  'Usa um remédio todos os dias e a receita venceu? A renovação é feita com consulta: o médico revisa como você está, se a dose ainda faz sentido e se faltam exames.',
  ['Revisão do motivo do remédio e de como você está', 'Conferência de dose, efeitos colaterais e interações', 'Pedido de exames de controle, quando necessário', 'Receita digital, quando indicada, válida em farmácias de todo o Brasil'],
  ['Caixa ou receita anterior do remédio', 'Exames recentes de controle', 'Lista de todos os remédios e suplementos que usa'],
  ['Remédios controlados com regras próprias de receita', 'Sintomas novos que precisam de exame físico'],
  [('A renovação é automática?', 'Não. Toda receita depende de consulta: o médico avalia se o remédio continua indicado e em qual dose.'),
   ('Qualquer remédio pode ser renovado online?', 'Muitos remédios de uso contínuo, sim. Alguns controlados têm regras próprias e podem exigir consulta presencial ou receita especial.')],
  '/primeira-consulta/'),
 ('queda-de-cabelo-apos-emagrecer', 'pedro', 'Queda de cabelo após emagrecer', 'Queda de cabelo depois de emagrecer: consulta online',
  'Consulta online para queda de cabelo depois de emagrecer, inclusive com tirzepatida (Mounjaro) ou semaglutida (Ozempic), com o Dr. Pedro Schmitz (CRM/SC 38229).',
  'Começou a cair cabelo alguns meses depois de perder peso, com dieta ou com caneta? É comum e costuma ser temporário, mas vale investigar a causa e proteger os fios.',
  ['Conversa sobre quanto e quando você emagreceu e como está a alimentação', 'Avaliação pelas fotos do couro cabeludo', 'Pedido de exames (ferro, vitaminas, tireoide)', 'Plano para a queda, com avaliação e receita quando indicado'],
  ['Fotos do topo, das entradas e da nuca', 'Peso antes e depois e há quanto tempo emagreceu', 'Remédios para emagrecer que usa ou usou', 'Exames recentes, se tiver'],
  ['Exame do couro cabeludo com aumento (tricoscopia)', 'Falhas redondas ou couro cabeludo com feridas'],
  [('A caneta para emagrecer faz cair cabelo?', 'A queda costuma vir da perda de peso rápida e da alimentação reduzida, não da caneta em si. Ela pode acontecer com qualquer forma de emagrecimento rápido.'),
   ('O cabelo volta?', 'Na maioria das pessoas, sim, em alguns meses, principalmente quando a causa é corrigida. Por isso a investigação é importante.')],
  '/servicos/queda-de-cabelo-apos-emagrecer-com-remedio/'),
 ('gordura-no-figado', 'julia', 'Gordura no fígado', 'Gordura no fígado: consulta online',
  'Consulta online para gordura no fígado (esteatose) com a Dra. Júlia Schmitz (CRM/SC 34242): leitura de exames, alimentação, peso e acompanhamento.',
  'O ultrassom mostrou gordura no fígado? É muito comum e costuma estar ligada ao peso e à resistência à insulina. O tratamento é feito com mudanças acompanhadas de perto.',
  ['Leitura do ultrassom e dos exames do fígado', 'Investigação de resistência à insulina, colesterol e outras causas', 'Plano de alimentação, atividade física e perda de peso', 'Acompanhamento com novos exames'],
  ['Laudo do ultrassom e exames de sangue recentes', 'Peso, altura e medida da cintura', 'Consumo de bebida alcoólica e remédios que usa'],
  ['Exame físico detalhado e outros exames de imagem, quando necessários'],
  [('Gordura no fígado tem cura?', 'Em muitos casos, melhora ou desaparece com perda de peso e mudanças na alimentação e na atividade física.'),
   ('É perigoso?', 'Na maioria das vezes, não causa sintomas, mas pode evoluir se não for tratada. Por isso vale acompanhar.')],
  '/servicos/gordura-no-figado/'),
 ('emagrecer-depois-dos-40', 'julia', 'Emagrecer depois dos 40', 'Emagrecer depois dos 40: consulta online',
  'Consulta online para emagrecer depois dos 40 anos com a Dra. Júlia Schmitz (CRM/SC 34242): hormônios, músculo, sono e um plano que cabe na rotina.',
  'Depois dos 40, o mesmo que funcionava antes parou de funcionar? Hormônios, perda de músculo e sono mudam o jogo. A consulta online investiga e ajusta o plano.',
  ['Investigação de hormônios, tireoide e resistência à insulina', 'Plano para preservar músculo enquanto emagrece', 'Ajustes de alimentação e sono', 'Acompanhamento por vídeo, com avaliação e receita quando indicado'],
  ['Exames recentes', 'Peso, altura e medida da cintura', 'Rotina de treino e de sono'],
  ['Avaliação de composição corporal com aparelho'],
  [('Por que fica mais difícil emagrecer depois dos 40?', 'Há perda gradual de músculo, mudanças hormonais e, muitas vezes, pior qualidade de sono, que juntos reduzem o gasto de energia.'),
   ('Musculação ajuda?', 'Sim. Treino de força ajuda a preservar músculo, o que faz diferença no emagrecimento nessa fase.')],
  '/servicos/emagrecer-depois-dos-40/'),
 ('emagrecer-no-pos-parto', 'julia', 'Emagrecer no pós-parto', 'Emagrecer no pós-parto: consulta online',
  'Consulta online para emagrecer no pós-parto com a Dra. Júlia Schmitz (CRM/SC 34242): plano seguro, compatível com a amamentação, sem sair de casa.',
  'Com um bebê em casa, sair para uma consulta é difícil. O acompanhamento online ajuda a voltar ao peso com segurança, respeitando a amamentação e o seu tempo.',
  ['Avaliação do peso, do sono e da alimentação no pós-parto', 'Plano compatível com a amamentação', 'Investigação de tireoide e anemia, quando indicada', 'Retornos por vídeo, no horário que funcionar para você'],
  ['Peso antes da gestação e atual', 'Se está amamentando', 'Exames recentes, se tiver'],
  ['Sangramento, dor ou febre no pós-parto (procure atendimento)'],
  [('Posso fazer dieta amamentando?', 'Com cuidado e acompanhamento, sim. O plano respeita as necessidades da amamentação.'),
   ('Quando posso começar?', 'Depende de como foi o parto e de como você está. A consulta ajuda a definir o momento certo.')],
  '/servicos/emagrecer-no-pos-parto/'),
 ('efeito-sanfona', 'julia', 'Efeito sanfona', 'Efeito sanfona: consulta online',
  'Consulta online para efeito sanfona com a Dra. Júlia Schmitz (CRM/SC 34242): por que o peso volta e como manter, com acompanhamento por vídeo.',
  'Emagrece e engorda de novo, várias vezes? O efeito sanfona tem explicação, e o foco da consulta é a fase que mais falha: manter o peso depois de perder.',
  ['Histórico das tentativas e do que fez o peso voltar', 'Investigação de fatores como sono, estresse e hormônios', 'Plano de manutenção, não só de perda', 'Acompanhamento por vídeo depois de atingir o peso'],
  ['Histórico de dietas e de peso', 'Remédios para emagrecer que já usou', 'Exames recentes, se tiver'],
  ['Avaliação de composição corporal com aparelho'],
  [('Por que o peso volta?', 'O corpo se adapta à perda de peso, e dietas muito restritivas são difíceis de manter. Planejar a manutenção desde o início reduz esse risco.'),
   ('Remédio resolve o efeito sanfona?', 'Pode ajudar em alguns casos, mas sozinho não basta. A mudança de hábitos é o que sustenta o resultado.')],
  '/servicos/efeito-sanfona/'),
 ('insonia-na-menopausa', 'julia', 'Insônia na menopausa', 'Insônia na menopausa: consulta online',
  'Consulta online para insônia na perimenopausa e na menopausa com a Dra. Júlia Schmitz (CRM/SC 34242): calores noturnos, hormônios e higiene do sono.',
  'Acorda de madrugada com calor e não volta a dormir? A insônia é uma das queixas mais comuns nessa fase, e tem tratamento.',
  ['Avaliação do sono e dos sintomas da menopausa', 'Investigação de outras causas, como tireoide e apneia', 'Plano com rotina de sono e, quando indicado, tratamento com avaliação e receita', 'Acompanhamento por vídeo'],
  ['Diário de sono de uma semana, se possível', 'Data da última menstruação', 'Remédios e suplementos que usa'],
  ['Suspeita de apneia do sono, que pede exame específico'],
  [('A insônia da menopausa passa?', 'Pode melhorar com o tempo e melhora bastante com tratamento dos sintomas e ajustes na rotina.'),
   ('Melatonina resolve?', 'Ajuda algumas pessoas, mas não trata a causa. A avaliação mostra o que faz sentido no seu caso.')],
  '/servicos/menopausa-e-insonia/'),
 ('colesterol-e-triglicerides', 'julia', 'Colesterol e triglicérides', 'Colesterol e triglicérides altos: consulta online',
  'Consulta online para colesterol e triglicérides altos com a Dra. Júlia Schmitz (CRM/SC 34242): leitura de exames, alimentação e tratamento.',
  'O exame veio com colesterol ou triglicérides altos? Na consulta online, a Dra. Júlia avalia o seu risco e monta um plano, com ou sem remédio.',
  ['Leitura do perfil lipídico e de outros exames', 'Cálculo do seu risco cardiovascular', 'Plano de alimentação e atividade física', 'Remédio, quando indicado, com avaliação e receita'],
  ['Exames de sangue recentes', 'Histórico de doença do coração na família', 'Remédios que usa e se fuma'],
  ['Dor no peito ou falta de ar (procure atendimento de urgência)'],
  [('Colesterol alto sempre precisa de remédio?', 'Nem sempre. Depende do valor e do seu risco. Em muitos casos, começa-se com mudanças de alimentação e atividade física.'),
   ('Triglicérides alto tem a ver com açúcar?', 'Sim, açúcar, farinhas e bebida alcoólica aumentam os triglicérides. Ajustar a alimentação costuma ajudar bastante.')],
  '/servicos/colesterol-e-triglicerides-altos/'),
 ('cansaco-excessivo', 'julia', 'Cansaço excessivo', 'Cansaço excessivo: consulta online',
  'Consulta online para cansaço excessivo com a Dra. Júlia Schmitz (CRM/SC 34242): investigação de ferro, tireoide, vitaminas, sono e hormônios.',
  'Acorda cansada, mesmo dormindo? Cansaço que não passa tem causa, e a investigação pode começar por vídeo, com os exames certos.',
  ['Conversa detalhada sobre o cansaço, o sono e a rotina', 'Pedido de exames (ferro, vitaminas, tireoide, glicemia)', 'Leitura dos resultados e plano de tratamento', 'Acompanhamento por vídeo'],
  ['Exames recentes, se tiver', 'Remédios e suplementos que usa', 'Como está o sono e o ciclo menstrual'],
  ['Cansaço com falta de ar, perda de peso sem explicação ou febre, que pedem exame físico'],
  [('Cansaço pode ser falta de ferro?', 'Pode, principalmente em mulheres. Mas há outras causas, como tireoide e sono ruim, por isso a investigação é ampla.'),
   ('Vitamina resolve?', 'Só quando há falta dela. Os exames mostram o que realmente precisa ser corrigido.')],
  '/servicos/cansaco-excessivo/')
]
li = lambda xs: '\n'.join(f'      <li><span>{x}</span></li>' for x in xs)
def wa(msg): return f'{{{{WA:{msg}}}}}'

def pagina_tema(t):
    slug, med, curto, h1, desc, lead, onl, prep, pres, faq, link = t
    M = MED[med]
    faqs = [{'q': q, 'a': a} for q, a in faq] + [{'q': 'Como agendar?', 'a': f'Pelo WhatsApp da Curae Santé, de segunda a sexta, das 9h às 18h. A equipe confirma o horário com {M["artigo"]} {M["nome"]} e envia o link da consulta.'}]
    meta = {'url': f'/consulta-online/{slug}/', 'nav': 'contato', 'medico': med, 'parent': ['Consulta online', '/consulta-online/'], 'crumb': curto,
            'preload': f'/s/img/{M["img"]}.jpg', 'title': f'{h1} | Curae Santé', 'description': desc, 'faqItems': faqs}
    msg = f'Olá! Quero agendar uma consulta online sobre {curto.lower()} com {M["artigo"]} {M["nome"]}.'
    return f'''<!--meta {json.dumps(meta, ensure_ascii=False)} -->
<section class="phead"><div class="wrap g2" style="align-items:center">
  <div>
    <div class="crumbs" data-in><a href="/">Início</a> · <a href="/consulta-online/">Consulta online</a> · {curto}</div>
    <span class="kick" data-in>Consulta online · todo o Brasil</span>
    <h1 style="font-size:clamp(38px,5vw,72px)">{h1}</h1>
    <p class="lead" data-in>{lead}</p>
    <div class="chips" data-in style="margin:4px 0 22px"><a class="btn line" style="padding:10px 18px;font-size:14px" href="/consulta-online/{M['slug']}/">Com {M['artigo']} {M['nome']}</a><span class="btn line" style="padding:10px 18px;font-size:14px;pointer-events:none">🎥 Por vídeo · 📄 Receita digital</span></div>
    <div class="ctas" data-in><a class="btn gold" href="{wa(msg)}" target="_blank" rel="noopener">{{{{ICO_WA}}}} Agendar consulta online</a></div>
  </div>
  <div class="ph tall" data-in><img src="/s/img/{M['img']}.jpg" alt="{M['nome']}, {M['cargo'].split(' · ')[0].lower()} da Curae Santé, que atende {curto.lower()} por consulta online" width="1000" height="1250"></div>
</div></section>

<section class="pad">
  <div class="wrap g2" style="align-items:start">
    <div><span class="kick" data-fade>Na consulta online</span><h2 data-split>O que fazemos</h2><ul class="chk" data-stagger>
{li(onl)}
    </ul></div>
    <div><span class="kick" data-fade>Antes da consulta</span><h2 data-split>O que preparar</h2><ul class="chk" data-stagger>
{li(prep)}
    </ul></div>
  </div>
</section>

<section class="pad cr">
  <div class="wrap g2" style="align-items:start">
    <div><span class="kick" data-fade>Com segurança</span><h2 data-split>Quando precisa ser presencial</h2><p class="lead" data-fade>Algumas situações pedem exame de perto. Nesses casos, a consulta é na Curae Santé, no Kobrasol, em São José/SC.</p><p data-fade><a class="btn gold" href="{link}">Ver o atendimento presencial</a></p></div>
    <ul class="chk" data-stagger>
{li(pres)}
    </ul>
  </div>
</section>

<section class="pad">
  <div class="wrap narrow faq">
    <span class="kick" data-fade>Perguntas frequentes</span>
    <h2 data-split>Dúvidas comuns</h2>
{{{{FAQITEMS}}}}
    <p data-fade style="margin-top:24px;font-size:14px">Conteúdo informativo; não substitui a consulta. {M['nome']} · {M['cargo']}. Resultados variam de pessoa para pessoa.</p>
  </div>
</section>

<section class="pad dk" style="text-align:center">
  <div class="wrap narrow">
    <h2 data-split>{curto}: consulta online</h2>
    <p class="lead" data-fade>Por vídeo, de qualquer lugar do Brasil, com {M['artigo']} {M['nome']}. Atendimento particular.</p>
    <a class="btn gold" href="{wa(msg)}" target="_blank" rel="noopener" data-fade>{{{{ICO_WA}}}} Agendar pelo WhatsApp</a>
  </div>
</section>
'''

def pagina_medico(med):
    M = MED[med]; temas = [t for t in T if t[1] == med]
    cards = '\n'.join(f'      <li><span><a href="/consulta-online/{t[0]}/">{t[2]}</a></span></li>' for t in temas)
    titulo = f'Consulta online com {M["artigo"]} {M["nome"]}'
    desc = f'Consulta online por vídeo com {M["artigo"]} {M["nome"]} ({M["cargo"].split(" · ")[1]}): {M["area"]}. Todo o Brasil.'
    meta = {'url': f'/consulta-online/{M["slug"]}/', 'nav': 'contato', 'medico': med, 'parent': ['Consulta online', '/consulta-online/'], 'crumb': M['nome'],
            'preload': f'/s/img/{M["img"]}.jpg', 'title': f'{titulo} | Curae Santé', 'description': desc,
            'faqItems': [{'q': 'Como funciona?', 'a': 'Você agenda pelo WhatsApp, recebe um formulário e o link da consulta por vídeo. Depois, recebe o plano por escrito e, quando houver remédio, a receita digital.'},
                         {'q': 'Atende pacientes de outros estados?', 'a': 'Sim. A consulta online atende todo o Brasil, conforme a Lei 14.510/2022 e a Resolução CFM 2.314/2022.'}]}
    msg = f'Olá! Quero agendar uma consulta online com {M["artigo"]} {M["nome"]}.'
    intro = ('Pele, cabelo, rotina de skincare e queixas de clínica geral, por vídeo. O Dr. Pedro atende com tempo para ouvir a sua história e sai da consulta com um plano claro e por escrito.'
             if med == 'pedro' else
             'Emagrecimento, metabolismo e saúde hormonal da mulher, por vídeo. A Dra. Júlia investiga o que está por trás dos sintomas e acompanha de perto, com retornos online.')
    return f'''<!--meta {json.dumps(meta, ensure_ascii=False)} -->
<section class="phead"><div class="wrap g2" style="align-items:center">
  <div>
    <div class="crumbs" data-in><a href="/">Início</a> · <a href="/consulta-online/">Consulta online</a> · {M['nome']}</div>
    <span class="kick" data-in>{M['cargo']} · todo o Brasil</span>
    <h1 style="font-size:clamp(38px,5vw,72px)">{titulo}</h1>
    <p class="lead" data-in>{intro}</p>
    <div class="ctas" data-in><a class="btn gold" href="{wa(msg)}" target="_blank" rel="noopener">{{{{ICO_WA}}}} Agendar consulta online</a> <a class="btn line" href="/equipe/{M['slug']}/">Sobre {M['artigo']} {M['nome'].split()[0]} {M['nome'].split()[1]}</a></div>
  </div>
  <div class="ph tall" data-in><img src="/s/img/{M['img']}.jpg" alt="{M['nome']}, {M['cargo']}" width="1000" height="1250"></div>
</div></section>

<section class="pad">
  <div class="wrap g2" style="align-items:start">
    <div><span class="kick" data-fade>Atende online</span><h2 data-split>Temas da consulta</h2><ul class="chk" data-stagger>
{cards}
    </ul></div>
    <div><span class="kick" data-fade>Passo a passo</span><h2 data-split>Como funciona</h2><ul class="chk" data-stagger>
      <li><span>Agendamento pelo WhatsApp</span></li>
      <li><span>Formulário com o que incomoda, o que você usa e fotos, quando for o caso</span></li>
      <li><span>Consulta por vídeo, sem pressa</span></li>
      <li><span>Plano por escrito e receita digital, quando houver remédio</span></li>
    </ul></div>
  </div>
</section>

<section class="pad cr">
  <div class="wrap narrow faq">
    <span class="kick" data-fade>Perguntas frequentes</span>
    <h2 data-split>Dúvidas comuns</h2>
{{{{FAQITEMS}}}}
    <p data-fade style="margin-top:24px;font-size:14px">Conteúdo informativo; não substitui a consulta. {M['nome']} · {M['cargo']}.</p>
  </div>
</section>

<section class="pad dk" style="text-align:center">
  <div class="wrap narrow">
    <h2 data-split>Consulta online com {M['artigo']} {M['nome']}</h2>
    <p class="lead" data-fade>De qualquer lugar do Brasil. Atendimento particular, com hora marcada.</p>
    <a class="btn gold" href="{wa(msg)}" target="_blank" rel="noopener" data-fade>{{{{ICO_WA}}}} Agendar pelo WhatsApp</a>
  </div>
</section>
'''

for t in T: open(f'{D}online-{t[0]}.html', 'w').write(pagina_tema(t))
for m in MED: open(f'{D}online-{MED[m]["slug"]}.html', 'w').write(pagina_medico(m))
print(len(T), 'temas + 2 médicos')
