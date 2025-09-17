import random

class Questionario:
    def __init__(self):
        self.perguntas = []
        self.acertos = 0
        self.erros = 0
        self.erros_detalhes = []

    def adicionar_pergunta(self, pergunta, resposta_correta):
        self.perguntas.append({
            "pergunta": pergunta,
            "resposta_correta": resposta_correta
        })

    def gerar_alternativas(self, resposta_correta):
        todas_respostas = [p["resposta_correta"] for p in self.perguntas]
        alternativas = random.sample([r for r in todas_respostas if r != resposta_correta], 4)
        alternativas.append(resposta_correta)
        random.shuffle(alternativas)
        return alternativas

    def gerar_pergunta(self):
        if not self.perguntas:
            return None
        pergunta_selecionada = random.choice(self.perguntas)
        self.perguntas.remove(pergunta_selecionada)
        alternativas = self.gerar_alternativas(pergunta_selecionada["resposta_correta"])
        print(f"\n\nPergunta: {pergunta_selecionada['pergunta']}") 
        for idx, alternativa in enumerate(alternativas):
            print(f"{idx + 1}. {alternativa}")
        return pergunta_selecionada["resposta_correta"], alternativas, pergunta_selecionada["pergunta"]

    def verificar_resposta(self, resposta_correta, alternativas, escolha, pergunta):
        if alternativas[escolha - 1] == resposta_correta:
            self.acertos += 1
            print("Resposta correta!")
        else:
            self.erros += 1
            self.erros_detalhes.append({
                "pergunta": pergunta,
                "resposta_correta": resposta_correta,
                "sua_resposta": alternativas[escolha - 1]
            })
            print(f"Resposta errada. A resposta correta é: {resposta_correta}")

    def exibir_resultados(self):
        print(f"\nTotal de acertos: {self.acertos}")
        print(f"Total de erros: {self.erros}")
        if self.erros_detalhes:
            print("\nPerguntas que você errou:")
            for erro in self.erros_detalhes:
                print(f"Pergunta: {erro['pergunta']}")
                print(f"Sua resposta: {erro['sua_resposta']}")
                print(f"Resposta correta: {erro['resposta_correta']}\n")

# Exemplo de uso
questionario = Questionario()

# Adicionando 115 perguntas ao questionário
for i in range(1, 115):
    questionario.adicionar_pergunta("O que é uma Qualificação?", "A habilidade, treinamento, conhecimento, experiência e acuidade visual requerida para que o indivíduo desempenhe apropriadamente um determinado nível de qualificação (NAS 410).")
    questionario.adicionar_pergunta("O que é uma Certificação?", ": Declaração escrita por um empregador, indicando que um indivíduo atente aos requisitos da norma (NAS 410).")
    questionario.adicionar_pergunta("Qual a Validade de uma Certificação?", "05 anos para todos os níveis (1, 2, 3) e métodos de ensaios.")
    questionario.adicionar_pergunta("O que é um Método de Ensaio?", "Uma das disciplinas dos ensaios não destrutivos (Líquido Penetrante, Partículas Magnéticas, etc.")
    questionario.adicionar_pergunta("O que é uma Técnica de Ensaio?", "Uma categoria dentro de um Método, por exemplo técnica de Ultrassom por imersão, técnica de Ultrassom por contato, etc.")
    questionario.adicionar_pergunta("O que são END?", "São parte integrante de um sistema de gestão da qualidade. São ensaios realizados em materiais e peças, sem destruí-las e não interferindo na utilização futura da mesma.")
    questionario.adicionar_pergunta("7.	A seleção do método de inspeção depende de uma série de fatores. Quais são eles?", "Tipo de material, Acabamento, descontinuidades esperadas.")
    questionario.adicionar_pergunta("8.	Quais as vantagens de utilizar os END?","Aumento da produtividade, evitando-se gastos de energia e material. Permite que seja indicado o local da descontinuidade. Previne o mau funcionamento de equipamentos vitais. Localiza falhas de processamentos ou na utilização do componente.")
    questionario.adicionar_pergunta("9.	Quais são os ensaios mais utilizados?", "Fpi, Mpi, Raios X, ECI, UT, Termografia e Visual.")
    questionario.adicionar_pergunta("10.	Quais os instrumentos auxiliares para inspeções?","Espelhos, Endoscópios, Lentes de aumento.")
    questionario.adicionar_pergunta("11.	Quais as vantagens da inspeção visual?","Fácil aplicação, independe da forma geométrica da peça e a utilização é geral.")
    questionario.adicionar_pergunta("12.	Quais as desvantagens da inspeção visual?","Precisa de acesso a área de inspeção e a peça deve estar limpa e a área de inspeção deve estar bem iluminada.")
    questionario.adicionar_pergunta("13.	Quais os tipos de descontinuidades o FPI pega?","Superficiais abertas a superfície.")
    questionario.adicionar_pergunta("14.	Quais as vantagens do FPI?","Independe da forma e dimensão da peça, fácil aplicação, boa sensibilidade para detectar finas descontinuidades.")
    questionario.adicionar_pergunta("15.	Quais as desvantagens do FPI?","Somente descontinuidades abertas a superfície são detectadas, a superfície deve estar limpa e livre de camadas de pintura, tratamento superficiais etc.")
    questionario.adicionar_pergunta("16.	Quais os tipos de descontinuidades o MPI pega?" ,"Superficiais e subsuperficiais ")
    questionario.adicionar_pergunta("17.	Quais as vantagens do MPI?" ,"Indica a forma e o tamanho das descontinuidades, possui boa sensibilidade para detectar finas descontinuidades e Indicação imediata das descontinuidades.")
    questionario.adicionar_pergunta("18.	Quais as desvantagens do MPI?","Limitado a materiais ferromagnéticos, a área do ensaio deve estar acessível, a peça deve estar desmagnetizada.")
    questionario.adicionar_pergunta("19.	Quais os tipos de descontinuidades os Raios X pegam?","Superficiais e interna")
    questionario.adicionar_pergunta("20.	Quais as vantagens do Raios X?","Revela a natureza das descontinuidades internas, podem ser ensaiadas peças lacradas, o filme é um registro permanente do ensaio.")
    questionario.adicionar_pergunta("21.	Quais as desvantagens do Raios X?","Alto custo do equipamento e do filme radiográfico, necessário cuidados adicionais com a proteção radiológica, difícil detecção de trincas/somente >2% de variação.")
    questionario.adicionar_pergunta("22.	Quais os tipos de descontinuidades o Ultrassom pega?","Superficiais e internas")
    questionario.adicionar_pergunta("23.	Quais as vantagens do Ultrassom?","Indica a forma e o tamanho das descontinuidades mesmo para grandes espessuras, o ensaio pode se automatizado. Resultados relativamente rápidos, necessário ter acesso a somente um lado da componente.")
    questionario.adicionar_pergunta("24.	Quais as desvantagens do Ultrassom?","A calibração do equipamento é complexa, exige prática e habilidade do operador, a área do ensaio deve ser acessível.")
    questionario.adicionar_pergunta("25.	Quais os tipos de descontinuidades o Eddy Current pega?","Superficiais e subsuperficiais.")
    questionario.adicionar_pergunta("26.	Quais as vantagens do Eddy Current?","Não tem gasto com consumíveis, método rápido de ensaio, usados para materiais ferrosos e não ferrosos, ótima sensibilidade na detecção de descontinuidades superficiais, alto grau de automatização, não é necessário a remoção de camadas.")
    questionario.adicionar_pergunta("27.	Quais as desvantagens do Eddy Current?","Apenas aplicável em materiais condutores, pequenas descontinuidades são de difícil detecção. A profundidade de detecção é relativamente baixa.")
    questionario.adicionar_pergunta("28.	Quais os tipos de descontinuidades a Termografia pega?","Superficiais e subsuperficiais.")
    questionario.adicionar_pergunta("29.	Quais as vantagens da Termografia?","Método rápido de ensaio, o tratamento da imagem não precisa ser feito no local da inspeção, possui uma grande variedade de aplicação, não há necessidade de material de consumo, podem ser ensaiadas peças lacradas (com acesso a superfície externa).")
    questionario.adicionar_pergunta("30.	Quais as desvantagens da Termografia?" ,"Limitado a descontinuidades que favoreçam a irradiação na superfície, normalmente requer fonte de calor externa, não é perfeitamente repetível em um curto período de tempo (Histórico térmico), acabamentos e presença de camadas superficiais interferem na imagem produzida.")
    questionario.adicionar_pergunta("31.	O que são metais?","Materiais metálicos são a combinação de elementos metálicos.")
    questionario.adicionar_pergunta("32.	O que são materiais cerâmicos?","Os materiais cerâmicos são compostos entre os elementos metálicos e não metálicos.")
    questionario.adicionar_pergunta("33.	O que são materiais polímeros?","Os polímeros compreendem os materiais comuns de plástico e borracha.")
    questionario.adicionar_pergunta("34.	Quais as principais descontinuidades encontradas nos produtos fundidos?","Inclusões, segregação, rechupes e vazios, poros e bolhas, trincas de contração, gota fria, junta fria e alimentação insuficiente.")
    questionario.adicionar_pergunta("35.	O que é trinca de contração?","Descontinuidade bidimensional resultante da ruptura local do material, causada por tensões de contração, podendo ocorrer durante ou subsequentemente à solidificação.")
    questionario.adicionar_pergunta("36.	Cite algumas descontinuidades encontradas no processo de laminação.","Costuras, vazios, trincas, delaminação.")
    questionario.adicionar_pergunta("37.	Cite as principais descontinuidades encontradas no processo de forjamento?","Ruptura ou Burst, dobras e descarbonetação.")
    questionario.adicionar_pergunta("38.	Quais as três regiões básicas de uma solda?","Zona fundida, zona termicamente afetada e metal base.")
    questionario.adicionar_pergunta("39.	Quais as Principais descontinuidades encontradas em juntas soldadas?","Mordeduras, concavidade, poros, inclusões, tricas, falta de penetração e falta de fusão.")
    questionario.adicionar_pergunta("40.	O que são compósitos?","Os materiais compósitos são uma combinação de dois ou mais componentes destintos, que produzem um novo material com propriedades resultantes mais atrativas em relação aquelas dos constituintes individuais.")
    questionario.adicionar_pergunta("41.	Quais as principais vantagens dos materiais compósitos?","São menos densos, mais resistentes a corrosão, resistentes a fadiga, mínima usinagem requerida, seções e contornos complexos facilmente fabricados, expansão/contração térmica próxima a zero.")
    questionario.adicionar_pergunta("42.	Quais as principais descontinuidades dos materiais compósitos?","Delaminação, inclusões, bolhas de ar, porosidade, rugas.")
    questionario.adicionar_pergunta("43.	O que é uma indicação?","É uma evidência que requer uma interpretação para se determinar seu significado.")
    questionario.adicionar_pergunta("44.	O que é uma Descontinuidade?" ,"É a interrupção da estrutura típica do material no que se refere a homogeneidade de características físicas, mecânicas e metalúrgicas.")
    questionario.adicionar_pergunta("45.	O que é Defeito?","Descontinuidade que por sua natureza, tipo, dimensões, localidade ou efeito acumulado torna o material improprio para uso, por não satisfazer os requisitos mínimos de aceitação da norma aplicável.")
    questionario.adicionar_pergunta("46.	Como surge uma trinca de fadiga?","Resulta no desenvolvimento progressivo de uma trinca sob a influência de aplicações repetidas de tensões, geralmente inferiores ao limite de escoamento do material.")
    questionario.adicionar_pergunta("47.	Defina o conceito e fadiga!","É o fenômeno que leva a fratura sob tensões repetitivas ou oscilantes de máximo valor e menor que a resistência do material.")
    questionario.adicionar_pergunta("48.	Quais os 3 estágios de uma trinca por fadiga?" ,"Iniciação da trinca (Ponto concentrador de tensões), Propagação da trinca e Ruptura catastrófica.")
    questionario.adicionar_pergunta("49.	Defina Corrosão!","A corrosão acelera a deterioração dos materiais pela ação química ou eletroquímica, podendo estar ou não associado a esforços mecânicos.")
    questionario.adicionar_pergunta("50.	Qual o tipo de corrente é aplicável ao Eddy Current?","Corrente alternada.")
    questionario.adicionar_pergunta("51.	Qual a limitação do Eddy Current?","aplicável somente a materiais condutores de corrente elétrica.")
    questionario.adicionar_pergunta("52.	Defina Corrente Elétrica!","É o movimento ordenado dos elétrons por meio de um meio condutor.")
    questionario.adicionar_pergunta("53.	Defina regra da mão direita!","Quando uma barra é mantida pela mão direita, a corrente elétrica passará pela barra no sentido longitudinal do dedo polegar, enquanto o campo magnético será formado na direção dos demais dedos, sentido circular a barra. ")
    questionario.adicionar_pergunta("54.	Defina eletricidade!","É o ramo da Física responsável pelo estudo de quaisquer fenômenos que ocorram devido a cargas elétricas em repouso ou em movimento.")
    questionario.adicionar_pergunta("55.	Defina eletromagnetismo!","é o ramo da física que estuda a relação entre as forças da eletricidade e do magnetismo como um fenômeno único.")
    questionario.adicionar_pergunta("56.	Defina condutividade" ,"É um indicativo da facilidade com o qual um material é capaz de conduzir uma corrente elétrica.")
    questionario.adicionar_pergunta("57.	Defina resistividade" ,"É a dificuldade que um material impõe a passagem de uma corrente elétrica.")
    questionario.adicionar_pergunta("58.	Defina diferença de potencial" ,"É a diferença entre a força eletromotriz de um gerador menos a parcela usada no interior da bateria.")
    questionario.adicionar_pergunta("59.	Descreva basicamente o Processo de Eddy Current!","A componente a ser ensaiado é colocado em uma bobina ou em contato com ela, pela qual circula uma corrente alternada. Nas proximidades da bobina é gerado um campo eletromagnético chamado campo primário, este induz um fluxo de correntes parasitas no componente ensaiado. As correntes parasitas geram um segundo campo chamado campo secundário com sentido contrário ao campo primário. Os campos magnéticos resultante, quando o circuito é balanceado é igual a zero. A partir da perturbação de um dos campos é possível perceber na tela do aparelho um sinal de resposta da descontinuidade encontrada.")
    questionario.adicionar_pergunta("60.	Para que pode ser usado o Eddy Current?","Medição de espessura de camada, condutividade elétrica, permeabilidade magnética.")
    questionario.adicionar_pergunta("61.	Qual a Norma que regula o ensaio de Eddy Current na aviação?","MIL-HDBK-728/2.")
    questionario.adicionar_pergunta("62.	Defina Magnetismo.","É a ciência que estuda as propriedades magnéticas dos materiais.")
    questionario.adicionar_pergunta("63.	Defina imã!","É todo corpo que tem a propriedade de atrair materiais ferrosos.")
    questionario.adicionar_pergunta("65.	Defina Linhas de forças!","São os caminhos que a massa exploradora seguiria se tivesse liberdade de movimento. São a representação gráfica dos campos magnéticos.")
    questionario.adicionar_pergunta("66.	Defina Permeabilidade Magnética.","É a característica que certos materiais tem em alinhar seus polos com o campo magnético a qual estão submetidos.")
    questionario.adicionar_pergunta("67.	Qual a relação da permeabilidade magnética com a profundidade de penetração?","> Permeabilidade > Fluxo de Correntes Parasitas < Penetração'< Permeabilidade < Fluxo de Correntes Parasitas > Penetração'")
    questionario.adicionar_pergunta("68.	A permeabilidade magnética é afetada por?","A composição química, microestrutura e tamanho do grão.")
    questionario.adicionar_pergunta("69.	Explique Fluxo Magnético?","Ao observar o espectro magnético é possível notar que cada linha de força apresenta uma geometria destinta. Assim ao posicionar outro material próximo de um imã, apenas parte dessas passarão para o outro material. Quanto mais próximo da fonte magnética, maior quantidade de linhas de força atravessam o material. Também interfere, a posição que esse material está em relação ao campo magnético. Se o plano do material estiver 90º em relação ao campo, o fluxo será máximo.")
    questionario.adicionar_pergunta("70.	Como funciona a densidade de Fluxo Magnético/Indução Magnética?","Para uma determinada área, quanto maior a quantidade de fluxo magnético lhe atravessar, maior a densidade de fluxo.")
    questionario.adicionar_pergunta("71.	O que pode se notado ao analisar as linhas de indução magnética?","tem forma circular, quanto mais próximo do condutor mais intenso é o fluxo magnético, o efeito sobre a agulha metálica depende da intensidade da corrente que circula no condutor, o sentido das linhas de indução magnética, do campo magnético produzido por uma corrente depende do sentido da corrente que circula no condutor.")
    questionario.adicionar_pergunta("72.	Defina reatância indutiva.","É a oposição a passagens de corrente elétrica devido à indução eletromagnética.")
    questionario.adicionar_pergunta("73.	Defina impedância!","É a soma de todas as oposições a passagens de correntes elétricas .")
    questionario.adicionar_pergunta("74.	Defina indução magnética.","é a alteração do campo magnético em consequência da introdução de um meio material que modifica a disposição das linhas de força.")
    questionario.adicionar_pergunta("75.	Defina auto Indução.","uma espira induz corrente elétrica na outra.")
    questionario.adicionar_pergunta("76.	Defina regra da mão direita!","Quando uma barra é mantida pela mão direita, a corrente elétrica passará pela barra no sentido longitudinal do dedo polegar, enquanto o campo magnético será formado na direção dos demais dedos, sentido circular a barra.")
    questionario.adicionar_pergunta("77.	De acordo com a lei de Biot-Savart, a intensidade do campo magnético é:","Diretamente proporcional a corrente elétrica que passa pelo condutor e inversamente proporcional a distância entre o ponto de referência e o centro do fio.")
    questionario.adicionar_pergunta("78.	O que é Domínio Magnético?","Uma região de um determinado material dentro da qual todos os átomos tem o mesmo alinhamento magnético, ou seja, onde os polo norte de um átomo coincidem com s os polo norte dos átomos vizinhos, é conhecida como domínio magnético.")
    questionario.adicionar_pergunta("79.	Defina materiais Paramagnéticos.","São materiais que quando submetidos à um campo magnético, o alinhamento de seu domínio magnético não é perfeito, ocasionando uma fraca atração pelos ímãs. Normalmente a permeabilidade magnética relativa de tais metais é praticamente igual a 1.")
    questionario.adicionar_pergunta("80.	Dê exemplos de materiais Paramagnéticos.","Alumínio (Al), Magnésio (Mg), Estanho (Sn), Cromo.")
    questionario.adicionar_pergunta("81.	Defina materiais Diamagnéticos.","São materiais que quando submetidos à um campo magnético, o alinhamento de seu domínio magnético rotaciona 90º. Os materiais que assim se comportam são chamados de diamagnéticos e sua permeabilidade relativa é um pouco menor que 1.")
    questionario.adicionar_pergunta("82.	Dê exemplos de materiais Diamagnéticos.","Zinco (Zn), Mercúrio (Hg), Bismuto (Bi) e Cobre (Cu)")
    questionario.adicionar_pergunta("83.	Defina materiais Ferromagnéticos.","São materiais que quando submetidos à um campo magnético, ocorre um fenômeno denominado ferromagnetismo, que os possibilita adquirir um alto grau de alinhamento magnético e serem atraídos por ímãs. Nesses materiais a permeabilidade magnética relativa é muito maior que 1.")
    questionario.adicionar_pergunta("84.	Dê exemplos de materiais Ferromagnéticos.","Ferro (Fe) e suas ligas, Cobalto (Co) e suas ligas, Níquel (Ni).")
    questionario.adicionar_pergunta("85.	A que tipo de materiais o ensaio de Eddy Current é aplicável?","Materiais Condutores de correntes elétricas.")
    questionario.adicionar_pergunta("86.	A permeabilidade relativa dos metais ferromagnéticos depende de fatores externos e dos fatores inerentes ao próprio material, quais são eles?","Fatores externos: Do valor da indução magnética, da temperatura (a permeabilidade magnética de um material aumenta para temperaturas inferiores ao seu ponto de Curie. Fatores inerentes ao material: Da composição química do metal, do tratamento térmico, do processamento mecânico anterior, da geometria da peça (forma e dimensões).")
    questionario.adicionar_pergunta("87.	Como a condutividade afeta o ensaio?" ,"> Condutividade > Corrente parasitas na superfície < Penetração'< Condutividade < Corrente parasitas na superfície > Penetração'.")
    questionario.adicionar_pergunta("88.	Para que é utilizada a condutividade elétrica?" ,"identificação de ligas e variações, verificação do tratamento térmico, detecção de mudanças na composição do material, variação dos materiais.")
    questionario.adicionar_pergunta("89.	Quais os fatores que afetam a condutividade?","Composição química, tratamento térmico, processos de conformação a frio, temperatura (> a temperatura, < a condutividade), descontinuidades (provocam a diminuição da condutividade)")
    questionario.adicionar_pergunta("90.	Defina condutores.", "São a maiorias dos metais, são materiais que tem a capacidade de conduzir eletricidade.")
    questionario.adicionar_pergunta("91.	Defina isolantes.","Materiais que possuem a mais alta resistividade, maus condutores de eletricidade.")
    questionario.adicionar_pergunta("92.	Qual o material com menor resistividade e maior condutividade?" ,"Aço inox 316")
    questionario.adicionar_pergunta("93.	Qual o material com a menor resistividade e maior condutividade?","Prata")
    questionario.adicionar_pergunta("94.	Defina Frequência.","Frequência é definida pelo número de ciclos da corrente que ocorre em um segundo, a sua unidade é o Hertz.")
    questionario.adicionar_pergunta("95.	Qual a relação da frequência com a profundidade de penetração e intensidade das correntes parasitas.","> Frequência > Intensidade De Correntes Parasitas < Profundidade'< Frequência < Intensidade De Correntes Parasitas > Profundidade'")
    questionario.adicionar_pergunta("96.	O que é Profundidade de penetração padrão.","quando a intensidade das correntes parasitas é reduzida a 37% em relação à intensidade na superfície.")
    questionario.adicionar_pergunta("97.	A seleção da frequência depende de quais fatores?", "espessura do material, profundidade de penetração desejada, sensibilidade desejada e tipo de aplicação.")
    questionario.adicionar_pergunta("98.	Defina Lift-off.","É o efeito observado devido à mudança no acoplamento entre a peça ensaiada ou a bobina, sempre que a distância entre eles é variada.")
    questionario.adicionar_pergunta("99.	Defina Fill Factor.","É a relação entre a área da seção transversal da peça e a área da seção transversal efetiva do núcleo da bobina envolvente primaria.")
    questionario.adicionar_pergunta("100.	Defina efeito de borda." ,"É o distúrbio do campo magnético e das correntes parasitas em virtude da proximidade de uma mudança abrupta na geometria da peça.")
    questionario.adicionar_pergunta("101.	Defina efeito peculiar.","Fenômeno segundo o qual a profundidade de penetração da corrente elétrica em um condutor diminui com o aumento da frequência da corrente.")
    questionario.adicionar_pergunta("102.	Quais os componentes do sistema de correntes parasitas.","oscilador, circuito ponto, circuito de processamento de sinal, dispositivos de indicação, bobina e peça.")
    questionario.adicionar_pergunta("103.	Qual a função do oscilador?","O oscilador proporciona uma corrente alternada em uma faixa de frequência para a bobina da sonda.")
    questionario.adicionar_pergunta("104.	Explique o circuito ponte." ,"Um circuito ponto converte as mudanças de magnitudes e distribuição de correntes parasitas em sinais finalmente processados e mostrados.")
    questionario.adicionar_pergunta("105.	Defina sondas.","A sonda é uma ou mais bobinas e sua respectiva carcaça de proteção.")
    questionario.adicionar_pergunta("106.	Qual(s) a(s) classificação da sonda? Explique-as.","Internas: são usadas para ensaios dos diâmetros internos de peças, tais como furos ou tubos. Externas: São usadas para a verificação das superfícies externas das peças que estão envolvidas pela bobina. Superficiais: Usadas para avaliar a superfícies dos materiais.")
    questionario.adicionar_pergunta("107.	As bobinas podem ser de 2 tipos, quais? Explique?.", "Simples ou Duplas. Simples-> Um único enrolamento é utilizado para induzir as correntes parasitas na peça é usada também para captar a mudança de impedância. Duplas-> Possuem dois enrolamentos, o primeiro, onde circula a corrente de excitação e o secundário, que capta a mudança no fluxo de correntes parasitas no material.")
    questionario.adicionar_pergunta("108.	Defina bobina absoluta.","Possuem apenas um enrolamento que responde a todas as mudanças do material em ensaio, relacionando os valores com a própria bobina, detectados de uma região da peça sem comparação com outra região da peça.")
    questionario.adicionar_pergunta("109.	Defina bobinas diferenciais.","Detecta mudanças na impedância do material e eliminam o problema de sensibilidade a variações.")
    questionario.adicionar_pergunta("110.	Para que serve o ganho (X,Y).","Para ajustar a sensibilidade, ou seja, quanto maior o ganho horizontal (X) ou vertical (Y), mais amplificado será o sinal.")
    questionario.adicionar_pergunta("111.	O que significa alterar o ângulo de fase?","Significa alterar o ângulo da direção da indicação na tela do aparelho.")
    questionario.adicionar_pergunta("112.	Para que serve o balanceamento?","Faz com que a impedância seja igual em ambos os lados do circuito ponte, resultando assim em condição dita “Balanceada”, “Boa” ou “Sem descontinuidade”. ")
    questionario.adicionar_pergunta("113.	Explique os filtros (Passa alto e passa Baixo).","São ajustes que se faz no aparelho de modo a filtrar certas frequências indesejadas tais como, ruídos eletrônicos e rugosidade da superfície do ensaio.")
    questionario.adicionar_pergunta("114.	Para que serve os padrões?","São utilizados para ajustar a sensibilidade do equipamento para vários parâmetros dos materiais a serem ensaiados, tais como, descontinuidades, variação de permeabilidade entre outras.")
    questionario.adicionar_pergunta("115.	Para que são utilizados os padrões de condutividades?","Identificação de ligas e variações, verificação do tratamento térmico, detecção de mudanças na composição do material, variação dos materiais, medição de condutividade elétrica.")


# Continuar gerando perguntas até que todas tenham sido feitas
while questionario.perguntas:
    resposta_correta, alternativas, pergunta = questionario.gerar_pergunta()
    if resposta_correta is None:
        break
    # Receber a escolha do usuário
    escolha = int(input("Escolha uma alternativa (1-5): "))
    questionario.verificar_resposta(resposta_correta, alternativas, escolha, pergunta)

# Exibir resultados
questionario.exibir_resultados()
print("Todas as perguntas foram respondidas.")
