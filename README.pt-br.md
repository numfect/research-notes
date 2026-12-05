# NUMFECT | O que o mercado já precificou?

[English](README.md) · [Polski](README.pl.md) · [Español](README.es.md) · **Português (Brasil)** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-cn.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Kiswahili](README.sw.md) · [isiZulu](README.zu.md)

**Ficar sem posição também é uma posição.**

O NUMFECT é um protótipo para testar decisões sem arriscar dinheiro de verdade. Este guia público explica o que acompanhamos em cripto, câmbio e mercados menos observados, o que consideramos evidência e por que comparamos entrar em uma posição com ficar de fora. Todos os exemplos numéricos são fictícios. Este guia não contém código-fonte, regras de execução nem resultados de testes privados.

**Tempo de leitura: cerca de 30 minutos, incluindo exemplos e exercícios curtos.**

### Sumário

1. [O que estamos construindo e em que ponto estamos](#chapter-01)
2. [O que acompanhamos](#chapter-02)
3. [O que se sabia na hora da decisão](#chapter-03)
4. [Um mercado se antecipa a outro?](#chapter-04)
5. [O que sobra depois dos custos](#chapter-05)
6. [Quando faz sentido ficar de fora](#chapter-06)
7. [Como distinguimos um resultado interessante de uma evidência](#chapter-07)
8. [Três estudos de caso públicos](#chapter-08)
9. [O que você verá nos relatórios](#chapter-09)
10. [Glossário e fontes](#chapter-10)

<a name="chapter-01"></a>

## 1. O que estamos construindo e em que ponto estamos

![Ilustração 1: O que estamos construindo e em que ponto estamos](figure-01-prototype.svg)

*Ilustração 1. O que estamos construindo e em que ponto estamos.*

Imagine abrir um gráfico à noite. Você vê onde o preço caiu, onde se recuperou e o ponto em que “era só comprar”. Isso descreve corretamente o gráfico, não a decisão. De manhã, você ainda não sabia o que viria depois. Quando percebeu a mudança, o mercado talvez já tivesse precificado a maior parte da informação. O preço exibido na tela podia ser melhor do que aquele pelo qual você conseguiria realmente comprar. E, se tivesse entrado, não saberia com certeza se era melhor esperar ou sair.

O NUMFECT pretende nos levar de volta àquele momento. Queremos saber quais informações estavam disponíveis, que decisão elas sustentavam, o que poderia impedir sua execução e quanto sobraria depois dos custos. Quem usa a ferramenta deve conseguir diferenciar “o sistema identificou uma possível oportunidade”, “o simulador abriu uma posição” e “a posição deu lucro”. É fácil confundir essas três afirmações.

Por enquanto, começamos com cripto em **paper trading**, uma simulação com dinheiro virtual. O protótipo completou um ciclo controlado de compra, venda e contabilização das tarifas. Em outro teste, não abriu posições em mercados que aquela versão não suportava. São dois resultados técnicos diferentes: apurar a operação corretamente e recusar corretamente uma operação. Nenhum deles demonstra que a estratégia é lucrativa. O guia não oferece negociação real, não divulga sinais e não promete retorno.

O produto deve ser útil mesmo quando uma estratégia falha. Se a resposta for “parecia boa no gráfico, mas a regra perde dinheiro depois dos custos”, o teste cumpriu sua função. Ele permitiu abandonar a ideia sem perder dinheiro de verdade. É também por isso que não queremos medir o progresso apenas contando novos indicadores, automações ou operações.

Separamos três coisas: uma **observação** diz o que aconteceu; um **teste** examina uma explicação; uma **conclusão** diz o que o teste realmente esclareceu. Uma bela história não substitui um teste, e um teste tecnicamente bem-sucedido não demonstra uma vantagem na negociação. Este caderno trata das perguntas e dos critérios de evidência. A lógica de execução, os parâmetros e os materiais próprios de pesquisa permanecem privados.

<a name="chapter-02"></a>

## 2. O que acompanhamos

![Ilustração 2: O que acompanhamos](figure-02-markets.svg)

*Ilustração 2. O que acompanhamos.*

| Área | O que queremos entender | Como tratamos hoje |
|---|---|---|
| Cripto | Como os movimentos se desenvolvem, como a liquidez varia e quanto do movimento resta após a reação inicial | Foco atual do protótipo em simulação |
| Câmbio (FX) | Como as sessões, a informação em comum e a moeda de referência afetam as comparações | Direção para pesquisas futuras |
| Energia | Como clima, demanda e restrições de oferta afetam os preços da eletricidade, do gás natural e do petróleo | Observação e perguntas para testes futuros |
| Emissões, metais, frete e água | O que as diferentes séries medem e quando ajudam a explicar outro mercado | Observação; um preço divulgado não é necessariamente negociável |

### Cripto: gráficos semelhantes não significam mercados iguais

Quando um criptoativo importante se mexe, muitos outros podem reagir quase ao mesmo tempo. Não nos interessa apenas quantas linhas se parecem. Queremos distinguir um movimento em comum de um caso em que um mercado realmente se adianta ao outro. Um ativo menor pode mostrar uma variação percentual mais forte, mas oferecer menos liquidez. Se uma única operação de pequeno valor atualizou o último preço, o gráfico pode sugerir uma oportunidade que uma ordem maior não conseguiria aproveitar.

Também observamos **em que moeda o resultado é medido**. Um ativo pode se valorizar em zlótis poloneses e perder valor em relação ao ativo usado para comprá-lo. Se a pergunta é “quanto vale minha posição em PLN agora?”, o que importa é a avaliação em zlótis. Se a pergunta é “esta troca me deixou com mais unidades da moeda que eu tinha no início?”, importa o par negociado. As respostas podem ser diferentes e ambas estarem certas.

### Câmbio: movimento da moeda ou mudança nas condições?

Dois pares podem reagir de forma semelhante porque compartilham uma moeda ou porque os dois mercados receberam a mesma notícia macroeconômica. Queremos distinguir isso de um caso em que observar o primeiro mercado ajuda a prever uma mudança posterior no segundo. Isso exige períodos alinhados, um ponto de partida claro e uma verificação do que já era conhecido.

Uma taxa de referência pode servir para avaliar uma carteira, mas não equivale a uma oferta de compra ou venda disponível na hora da decisão. Não dá para avaliar uma entrada pela manhã com uma taxa divulgada mais tarde e fingir que o sistema já a conhecia. Nossos relatórios devem distinguir o câmbio usado na contabilidade dos dados usados para reproduzir uma decisão. O Banco Nacional da Polônia explica seu [calendário de divulgação de taxas de câmbio](https://nbp.pl/statystyka-i-sprawozdawczosc/kursy/informacja-o-terminach-publikacji-kursow-walut/).

### Energia: o mundo físico está no preço

O preço da eletricidade para uma certa data de entrega pode depender da demanda prevista, da geração disponível, do clima e da capacidade de transmissão. Não se trata apenas de mais um candle a colocar ao lado do gráfico de cripto. Nos dados do mercado do dia seguinte, separamos a data de entrega da hora em que foi divulgado o resultado do leilão. “O que o sistema podia saber antes do leilão?” não é a mesma pergunta que “como foi o clima de verdade?”. A [ENTSO-E](https://www.entsoe.eu/network_codes/cacm/implementation/sdac/) traz mais detalhes sobre o acoplamento europeu dos mercados do dia seguinte.

No petróleo e no gás natural, distinguimos um choque de notícia de uma restrição de oferta confirmada. Uma hipótese é que o movimento tenha mais chance de continuar enquanto persistir o problema físico. Mas, quando a restrição é confirmada publicamente, as expectativas quanto à sua dimensão talvez já estejam no preço. As duas coisas podem ser verdade. Comparar acontecimentos semelhantes permite verificar se, após a confirmação, costuma restar algum movimento.

### Mercados menos acompanhados: um índice informa, mas não envia ordens

Um índice de frete pode indicar o custo do transporte em um segmento específico. Não é um preço único para toda carga e rota. Um índice de água descreve uma parte definida do mercado, e não um preço universal da água. Um contrato de commodity, um índice e um produto listado que oferece exposição à mesma commodity podem ter preços e comportamentos distintos. Uma divergência não significa automaticamente que o dado está errado. Primeiro, precisamos saber o que cada série mede.

Se uma série segue os pregões e a outra é atualizada semanalmente, repetir o último valor nos dias sem dados não produz novas observações. Quando muda o mês de vencimento, deixe claro se a comparação usa o mesmo contrato ou uma série encadeada por uma regra explícita. Essas séries podem ajudar a formular perguntas melhores. Elas não demonstram lucro em uma posição cuja execução nunca foi reproduzida.

### Como ler esse mapa

É um mapa de interesses de pesquisa, não um catálogo de funções prontas. Ter interesse em um mercado não significa dispor de dados de qualidade suficiente, poder enviar ordens ou ter encontrado alguma vantagem. Verificamos essas três coisas separadamente. Às vezes o mercado interessa justamente por explicar um movimento em outro lugar, ainda que nunca seja objeto de uma operação simulada.

<a name="chapter-03"></a>

## 3. O que se sabia na hora da decisão

![Ilustração 3: O que se sabia na hora da decisão](figure-03-clock.svg)

*A entrada fictícia é às 09:10. A alta até 108 veio antes.*

Um único gráfico pode esconder vários relógios. O primeiro marca o momento do acontecimento. O segundo, quando a notícia se tornou pública. O terceiro, quando apareceu uma cotação que podia realmente ser usada. Se a fonte chega com atraso ou revisa seus números depois da primeira publicação, precisamos distinguir a versão disponível naquele momento da que aparece depois.

**Exemplo fictício:** o mercado A começa a subir às 09:00. A notícia sai às 09:04. A primeira cotação utilizável do mercado B aparece às 09:10. Nesse ponto, B já subiu de 100 para 108; às 09:30 está em 109. Se estamos testando uma decisão tomada depois da notícia, a alta de 100 para 108 não é nosso resultado. Da entrada disponível em diante, o preço sobe apenas 1, cerca de 0,93% antes dos custos. Se o preço pelo qual daria para comprar de verdade for ainda maior, restará menos.

Isso não torna irrelevante o movimento de A. Ele poderia ajudar alguém com outra regra, uma fonte mais rápida ou outro instrumento. Significa apenas que não podemos pegar emprestada uma entrada anterior e mais vantajosa e atribuir seu resultado a uma decisão tomada depois.

Os candles têm sua própria armadilha. Conhecer a máxima e a mínima de um candle não informa necessariamente qual veio primeiro. Se tocar nos dois níveis poderia produzir resultados opostos, não podemos escolher o cenário mais favorável sem justificativa. Dados melhores podem resolver a dúvida. Sem eles, um resultado honesto é uma faixa de valores ou uma posição marcada como não resolvida.

**Experimente:** B teve seu último negócio em 108, mas a primeira oferta disponível para compra era 108,50. Às 09:30 você podia sair em 108,70, não em 109. O que restou? Só 0,20 por unidade antes das tarifas, não 1,00. Se as duas pontas custarem 0,25 por unidade, a posição dá prejuízo. Essa é a diferença entre olhar para um gráfico e modelar um resultado executável.

Outro exemplo é o clima. Para avaliar uma decisão antes de um leilão de eletricidade, comparamos a previsão conhecida naquele momento ao preço posterior. Não a substituímos pela geração medida ou por uma previsão melhor divulgada no dia seguinte. Os dados sobre o que ocorreu ajudam a explicar o resultado. Não podemos colocá-los no passado e apresentá-los como conhecimento prévio.

<a name="chapter-04"></a>

## 4. Um mercado se antecipa a outro?

![Ilustração 4: Um mercado se antecipa a outro?](figure-04-lead-lag.svg)

*① Causa comum. ② A antecipa B: outra hipótese que precisa ser testada.*

O fato de as cotações se moverem no mesmo sentido não demonstra que o mercado A conduza o mercado B. As duas podem subir juntas porque as expectativas ou o apetite a risco mudaram, ou porque ambas receberam a mesma notícia. Podem andar juntas só em um período específico. A relação pode se inverter quando muda a liquidez ou outra informação ganha importância.

Neste guia, **se antecipar** significa fazer uma pergunta prática: depois de observar A, podemos identificar um movimento que ainda não ocorreu em B e que ainda pode ser acessado a um preço realista? Um horário mais cedo em A não basta. Se um mercado negocia no fim de semana e o outro abre na segunda-feira, o suposto adiantamento pode ser só uma diferença de calendário.

Direção e proporcionalidade também são coisas distintas. “A subiu 1% e B subiu 2%” não estabelece uma relação de dois para um. Precisaríamos observar se isso se repete com movimentos menores ou maiores, quedas, pregões tranquilos e diferentes tipos de notícia. Se uma relação só surge em um tipo de situação, isso ainda pode ser interessante, mas não podemos chamá-la de regra universal.

Uma comparação útil é ver o que pode ser inferido apenas dos dados de B. Se as duas versões tiverem desempenho semelhante, a informação extra pode parecer impressionante sem acrescentar nada na prática. Se a diferença some depois de considerar atrasos e custos, isso responde à pergunta sobre a utilidade da informação para negociar.

**Experimente:** há seis acontecimentos em que A se moveu primeiro. Em quatro, os dois mercados receberam a mesma notícia enquanto B estava fechado. Nos outros dois, B estava aberto. Quais são o melhor ponto de partida para investigar antecipação? Os dois casos em que B estava aberto, mas são poucos demais para tirar uma conclusão forte. Os outros quatro ainda ensinam algo sobre horários de negociação distintos. Não é preciso descartá-los; é preciso classificá-los corretamente.

O método de pesquisa pode migrar de cripto para câmbio e energia: observe o relógio, compare com uma alternativa simples, contabilize custos e procure um exemplo que contradiga a ideia. Não supomos que as regras específicas migrem junto. Uma vantagem em um mercado não justifica aplicar a mesma decisão em todos os outros.

<a name="chapter-05"></a>

## 5. O que sobra depois dos custos

![Ilustração 5: O que sobra depois dos custos](figure-05-after-costs.svg)

*Movimento no gráfico → diferença entre preços executáveis → resultado após as taxas. Dados fictícios.*

No gráfico, o movimento de preço chama a atenção. O resultado depende também da diferença entre oferta de compra e venda, das tarifas e do tamanho da ordem. O **spread** é a distância entre a melhor oferta de compra e a melhor oferta de venda. **Deslizamento**, ou *slippage*, é a diferença entre o preço esperado de execução e aquele disponível ou obtido. **Liquidez** não diz apenas se alguém está negociando: diz também quanto se consegue comprar ou vender sem mexer significativamente no preço.

**Exemplo fictício em PLN:** o gráfico sugere compra a 100 e venda a 102. As ofertas executáveis indicam compra a 100,60 e venda a 101,40. Dois zlótis viram oitenta centavos. Se a tarifa total somar noventa centavos, o resultado é **−0,10 PLN**, apesar de o gráfico mostrar uma subida. A diferença entre o preço do gráfico e as ofertas já foi incorporada nos preços de execução simulados. Não descontamos o mesmo custo pela segunda vez.

| O que medimos | Valor fictício | O que o número indica |
|---|---:|---|
| Diferença de preços no gráfico | +2,00 PLN | Movimento de referência, não um resultado de negociação |
| Diferença entre venda e compra executáveis | +0,80 PLN | Resultado antes das tarifas |
| Tarifas totais | −0,90 PLN | Custo das duas pontas |
| Resultado depois das tarifas | **−0,10 PLN** | O que sobra no modelo depois de apurar a operação |

Um exemplo simples deixa alguns custos de fora. No caso de um instrumento que exige financiamento, o custo pode depender de quanto tempo a posição foi mantida. Ao mudar o mês do contrato, devemos distinguir o movimento do mercado do efeito de trocar de contrato. Se o resultado é calculado em PLN mas a negociação ocorre em outra moeda, a rentabilidade da posição pode diferir da variação do valor em PLN. Se um componente se aplicar ao teste, deve aparecer em uma linha própria.

É importante usar escalas comparáveis. O ganho de uma única operação não apaga uma perda na carteira inteira. Uma taxa fixa pode pesar pouco numa compra grande e bastante numa pequena. Uma ordem maior, por sua vez, pode ter uma execução pior. “Uma posição maior ganha o mesmo percentual” e “mais negócios trazem um lucro proporcional” são suposições, não descobertas.

O modelo pode descontar as taxas até os centavos. A incerteza maior talvez seja se o volume desejado poderia ser executado pelo preço proposto. Se conhecemos apenas o último preço negociado, devemos mostrar como uma execução pior altera o resultado ou dizer que os dados não resolvem a questão. Mais casas decimais não tornam uma entrada hipotética mais confiável.

**Experimente:** uma estratégia ganha oito vezes 1 PLN e perde duas vezes 5 PLN. Acertar 80% significa ter lucro? Não. Os 8 PLN ganhos menos os 10 PLN perdidos dão **−2 PLN** antes das tarifas. Um relatório precisa mostrar não só a taxa de acerto, mas também o tamanho dos ganhos e das perdas e a dimensão das quedas no caminho.

<a name="chapter-06"></a>

## 6. Quando faz sentido ficar de fora

![Ilustração 6: Quando faz sentido ficar de fora](figure-06-no-trade.svg)

*Ilustração 6. Quando faz sentido ficar de fora.*

Não ter posição é um resultado, mas nem todo caso significa a mesma coisa. Se o sistema tinha dados válidos que não justificavam entrar, decidiu ficar de fora. Se não havia cotação atual, faltaram dados. Se o instrumento não era compatível ou uma checagem técnica falhou, o sistema foi bloqueado. Para a carteira, essas situações podem parecer a mesma coisa. Para o aprendizado, não são.

| O que aconteceu | O que significa “sem operação” |
|---|---|
| Havia informações, mas elas não justificavam a entrada | Decisão deliberada de ficar de fora |
| Faltava uma cotação atual ou outro dado importante | A oportunidade não foi avaliada por falta de dados |
| O instrumento não era compatível ou uma checagem falhou | Bloqueio técnico, não um sinal de mercado |
| Uma tentativa de entrada não foi executada a um preço disponível | Não houve execução; não contamos uma operação fictícia |

Quando avaliamos uma regra que pula entradas, olhamos além das perdas evitadas. Também contamos os ganhos deixados para trás. Se uma regra elimina uma perda de 8 PLN mas pula três vitórias de 4 PLN, nesse exemplo simplificado ela piora o resultado em 4 PLN. Isso não a torna automaticamente inútil. Ela pode reduzir o risco em condições especialmente difíceis. Só não devemos apresentar uma redução de risco como melhora de retorno.

Três comparações distintas ajudam: ficar em caixa, usar a mesma estratégia sem o filtro extra e usar uma referência simples do mesmo mercado. O caixa mostra se tomar uma posição acrescentou algo. A versão sem filtro ajuda a avaliar se a nova condição melhorou o processo. Uma referência simples mostra se a complexidade vale algo a mais do que uma alternativa direta. Todas as comparações precisam usar as mesmas janelas, risco comparável e tratamento coerente dos custos.

Quando a posição já está aberta, a pergunta muda. Para entrar, perguntamos se a oportunidade se justifica. Depois, perguntamos se o motivo original ainda vale. É uma direção de pesquisa, não uma afirmação de que o recurso está implementado. Em particular, concluir que a posição “vai se recuperar” não deve ser consequência de quanto ela já perdeu. Para estudar a gestão da posição aberta, precisamos de informações novas que já estavam disponíveis naquele momento e de uma distinção clara entre uma decisão do sistema e o encerramento programado do teste.

<a name="chapter-07"></a>

## 7. Como distinguimos um resultado interessante de uma evidência

![Ilustração 7: Como distinguimos um resultado interessante de uma evidência](figure-07-evidence.svg)

*Ilustração 7. Como distinguimos um resultado interessante de uma evidência.*

Primeiro formulamos uma pergunta que possa receber uma resposta negativa. “O mercado A às vezes ajuda” não tem uma delimitação clara. “Em eventos comparáveis, acrescentar informações de A melhora o resultado depois dos custos em relação à mesma abordagem sem A” é uma hipótese que pode falhar no teste. Mesmo assim, precisamos definir antes o que torna um evento comparável e o que conta como melhora. Este caderno público explica o princípio sem publicar critérios privados.

Em seguida, separamos o período em que a ideia foi desenvolvida do período em que será avaliada. Uma vez que vimos o resultado e ajustamos a regra, aquela parte dos dados não é mais nova. Ainda pode servir para aprender, mas não como teste independente. O problema aumenta se tentamos muitas versões e só falamos daquela que ganhou. [Bailey e coautores](https://escholarship.org/uc/item/4w1110bb) discutem o sobreajuste em testes históricos.

A independência também importa. Cinco movimentos consecutivos em torno de uma notícia podem não representar cinco evidências independentes. Dez ativos reagindo a uma mesma notícia podem ensinar muito sobre aquele acontecimento e pouco sobre a chance de a relação reaparecer no mês seguinte. Um relatório mais longo não resolve isso. Precisamos de outros acontecimentos, outros períodos e limites claros para as inferências.

Também verificamos como os resultados mudam quando alteramos as hipóteses. A conclusão sobrevive a uma execução pior? Depende de um único dia excepcional? Veio de um mercado que subiu durante todo o período? Uns poucos casos ruins apagam muitos ganhos pequenos? Uma análise de sensibilidade deve procurar o ponto em que a ideia para de funcionar. Não é uma competição para fazer a tabela mais bonita.

Um resultado negativo ou incerto pode levar a relatos honestos diferentes. “Esta versão perdeu depois dos custos nesta amostra” é mais específico que “não temos dados suficientes”. Os dois são diferentes de “o teste não rodou por razões técnicas”. Nenhum deles demonstra automaticamente que a ideia é impossível ou que certamente funcionará com alguns ajustes. Registramos o que as evidências esclarecem e o que deixam em aberto.

### O que nos convenceria menos e o que nos convenceria mais

Uma operação lucrativa isolada, a imagem de uma semana boa, uma alta taxa de acerto sem o tamanho dos ganhos e perdas ou um bom resultado nos dados usados para criar a regra não nos convencem muito. Uma evidência mais persuasiva indica em que termos a comparação foi definida antecipadamente, inclui as falhas e se sustenta em dados novos depois de custos realistas. Mesmo assim, as condições podem mudar.

<a name="chapter-08"></a>

## 8. Três estudos de caso públicos

![Ilustração 8: Três estudos de caso públicos](figure-08-cases.svg)

*Ilustração 8. Três estudos de caso públicos. Exemplo fictício.*

Todos os números abaixo são fictícios. Não são trechos do diário privado do NUMFECT, parâmetros de estratégias nem instruções para enviar ordens.

### A. Cripto no fim de semana, petróleo na segunda

Uma informação importante surge no sábado. O mercado cripto está aberto e cai. O petróleo abre na segunda acima do fechamento de sexta. Num único gráfico, é fácil dizer que cripto “se antecipou” ao petróleo. Mas os dois movimentos podem ter sido causados pela mesma notícia. Vimos a reação de cripto primeiro porque estava sendo negociado, enquanto os preços de petróleo deste exemplo não estavam disponíveis no fim de semana.

**Pergunta para testar:** depois da abertura de segunda, o movimento de cripto no fim de semana acrescenta algo além da informação pública e da diferença entre fechamento e abertura? Se a maior parte da variação do petróleo ocorreu entre sexta e segunda, ela não pertence a uma operação aberta na segunda. Compare só o que restou depois do primeiro preço executável.

**O que pode refutar a ideia:** depois de considerar a informação em comum e os custos de negociação, a observação de cripto não melhora o resultado. O gráfico pode continuar chamativo, sem demonstrar uma vantagem. Dados diários como a [série spot de Brent da EIA](https://www.eia.gov/dnav/pet/hist/rbrteD.htm) ajudam no contexto, mas não estabelecem o preço de execução para um instrumento específico.

### B. Eletricidade mais barata no sábado apesar do vento fraco

Imagine um preço médio de 400 PLN/MWh para entrega de eletricidade na sexta e 240 PLN/MWh no sábado. Alguém conclui que o vento voltou. Neste exemplo, a previsão de vento continua fraca, mas a demanda esperada cai no fim de semana. Outra pessoa percebe que os preços de uma zona vizinha também caíram e atribui toda a diferença a isso. Pode estar certa, mas duas médias não demonstram essa causa.

**Pergunta para testar:** com previsões semelhantes de vento e sol, a mudança na demanda esperada ajuda a explicar a variação do preço? Separe as previsões disponíveis antes do leilão, os dados dos mercados próximos e os dados reais do dia da entrega. Separe também os preços das zonas: mercados conectados não são produtos idênticos nem se movem todos pela mesma razão.

**O que pode refutar a ideia:** ao incluir outras mudanças, o efeito do fim de semana some, ou previsões semelhantes são seguidas de resultados diferentes em outros leilões. Um sábado convincente não estabelece uma regra. Ainda vale estudar o caso mesmo que a eletricidade seja apenas observada e nunca negociada em simulação.

### C. Um filtro que evita perdas e elimina ganhos

Imagine vinte oportunidades fictícias. Sem uma regra extra, o resultado é +12 PLN depois dos custos. Com um filtro, oito posições são puladas, entre elas algumas perdedoras. As perdas evitadas somam 9 PLN, mas os ganhos perdidos somam 14 PLN. A versão filtrada termina em +7 PLN. Alguém poderia dizer, sem mentir, “o filtro evitou várias perdas” e ainda assim induzir ao erro omitindo a outra metade.

**Pergunta para testar:** o filtro melhora o que queríamos melhorar? Se a meta era lucro, aqui não. Se queríamos uma queda máxima menor em relação ao pico da carteira, o resultado final sozinho não responde. Precisamos ver como o valor da carteira se comportou ao longo do tempo e comparar o risco.

**O que pode refutar a ideia:** o filtro não se sai melhor que pular o mesmo número de posições em condições semelhantes, ou a vantagem some repetindo o teste em outro período. Nesse caso não temos evidências de que uma regra específica de seleção acrescente algo além de negociar menos.

### Uma pergunta para todos os casos

Para cada caso, escreva: “O que eu sabia antes da decisão?” e “O que eu só soube depois?”. Se a segunda frase muda o que você afirma que o sistema sabia antes, o teste precisa de correção. Depois pergunte qual seria o resultado se você não tivesse agido ou tivesse tomado uma decisão mais simples. Essas três perguntas descrevem melhor o trabalho do que a porcentagem final isolada.

<a name="chapter-09"></a>

## 9. O que você verá nos relatórios

![Ilustração 9: O que você verá nos relatórios](figure-09-report.svg)

*Ilustração 9. O que você verá nos relatórios.*

Uma nota pública deve fazer sentido sem que se leia o código. Deve responder a cinco perguntas:

1. **O que testamos?** Uma pergunta específica, não uma promessa genérica de vantagem.
2. **O que usamos?** Dados simulados ou históricos ou observações públicas; quando pertinente, o período e as categorias de custos.
3. **Com o que comparamos?** Caixa, uma versão mais simples ou outra referência pertinente.
4. **O que aconteceu e onde falhou?** Isso inclui resultados negativos ou inconclusivos.
5. **O que isso não prova?** Execução técnica, resultado de pesquisa e lucratividade em mercados reais são afirmações distintas.

Uma publicação poderia dizer: “Testamos se uma fonte adicional de informação melhorava uma decisão reconstruída. Depois de considerar o atraso até a informação poder ser usada, o efeito não persistiu após os custos. O resultado vale para esta amostra e não esclarece outros períodos”. É menos dramático que “encontramos uma vantagem”, mas diz ao leitor em que pé as coisas estão.

Não vamos montar uma manchete a partir de algo que ninguém mediu. Um teste de um minuto que lucrou com preços sintéticos continua sendo só um teste. Multiplicá-lo pelos minutos de um dia responde a uma pergunta de aritmética, não ao que aconteceu durante o dia. Oportunidades negociáveis, custos e perdas exigem uma medição separada. Não vamos converter números hipotéticos em promessas de marketing.

O limite da publicação é simples: compartilhamos perguntas, como avaliamos as evidências e conclusões que podem ser divulgadas e foram descritas com cuidado. Não compartilhamos código-fonte, arquivos privados, critérios ou configurações de decisão, configurações de carteiras, registros de execução, credenciais nem links para a infraestrutura privada do projeto. Quem lê pode entender o que testamos sem receber instruções para reconstituir o motor.

Neste estágio, o principal benefício para a pessoa que usar a ferramenta será poder examinar uma decisão sem abrir uma conta real. Para o projeto, o benefício é igualmente concreto: podemos descartar ideias fracas mais rápido e passar mais tempo em experimentos que explicam algo. Isso é progresso mesmo numa semana em que a conclusão mais importante for “ainda não sabemos”.

<a name="chapter-10"></a>

## 10. Glossário e fontes

![Ilustração 10: Glossário e fontes](figure-10-glossary.svg)

*Ilustração 10. Glossário e fontes.*

| Termo | Significado simples |
|---|---|
| Paper trading | Simulação com capital virtual, sem ordens ou dinheiro reais |
| Cotação | Oferta disponível de compra ou venda, não necessariamente o último preço negociado |
| Spread | Distância entre as melhores ofertas de compra e de venda |
| Deslizamento | Diferença entre o preço esperado de execução e o obtido |
| Referência (benchmark) | Alternativa usada para avaliar um resultado, como ficar em caixa |
| Drawdown | Quanto o valor da carteira caiu desde um pico anterior |
| Antecipação | Se uma observação em um mercado ajuda a avaliar um movimento posterior em outro |
| Teste independente | Avaliação com dados não usados para selecionar a regra |
| Preço de referência | Valor de observação ou avaliação, não necessariamente disponível para execução |

**Para saber mais:** [ENTSO-E: mercado europeu de eletricidade do dia seguinte](https://www.entsoe.eu/network_codes/cacm/implementation/sdac/), [EIA: observações diárias de Brent spot](https://www.eia.gov/dnav/pet/hist/rbrteD.htm), [Banco Nacional da Polônia: calendário de divulgação de taxas cambiais](https://nbp.pl/statystyka-i-sprawozdawczosc/kursy/informacja-o-terminach-publikacji-kursow-walut/) e [Bailey e coautores: sobreajuste em testes históricos](https://escholarship.org/uc/item/4w1110bb). São referências educativas, não uma lista de fornecedores privados de dados ou integrações ativas.

Um bom sistema deve saber responder tanto “por quê?” quanto “o que eu ainda não sei?”. Estamos construindo o NUMFECT para que as duas respostas apareçam junto do resultado.

[NUMFECT no X](https://x.com/NUMFECT)
