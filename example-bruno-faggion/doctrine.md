# Método de decisão empreendedora — Bruno Faggion

Fonte: canal https://www.youtube.com/@bruno_faggion, os 336 vídeos publicados de 30/04/2024 a 28/11/2026 (cerca de 133 horas). Registrado em 21/10/2026, como base da skill `/conselheiro-empreendedor`.

Como foi feito, e onde conferir:

- **Transcrição:** legenda do YouTube (automática em português) de todos os 336 vídeos, convertida em texto com carimbo `[mm:ss]` a cada ~30 s. Fica em `transcricoes/<id>-<slug>.txt`. Nomes próprios saem errados com frequência.
- **Fichamento:** um arquivo por vídeo em `fichamentos/<id>.md`, com pergunta, raciocínio passo a passo, regras, conceitos, casos, números, ressalvas, pitch e tensões, tudo com timestamp.
- **Síntese:** o canal foi lido em quatro fatias cronológicas (`_build/sintese-parte1..4.md`), cada uma com linhas de raciocínio, contas, conceitos, mudanças de opinião e viés. As ~130 linhas das fatias foram fundidas nas 22 linhas abaixo por `_build/consolidar.py`, que também conta os vídeos distintos de cada uma.
- **Inventário:** `inventario.tsv` (data, id, duração, views, palavras, título).
- **Contas:** as fórmulas da Parte 4 rodam em `.claude/skills/conselheiro-empreendedor/contas.py`, com um autoteste que reproduz os números que ele chega em vídeo.

Para checar qualquer afirmação daqui: pegar o `id [mm:ss]`, abrir o fichamento e, se precisar, a transcrição no mesmo minuto.

---

## Parte 1 — De onde vem, e com que viés

Faggion é ex-McKinsey, passou por venture capital e há ~9 anos toca um negócio de uma pessoa só nos EUA: curso de preparação para entrevista de consultoria, vendido por e-mail e vídeo de busca no YouTube, com margem de 80–90%. O canal brasileiro é onde ele pensa em voz alta sobre modelo de negócio, mercado e decisão.

Quatro coisas para ter na cabeça ao usar o resto:

1. **Quase toda a evidência é de negócio digital.** Curso, SaaS, agência, criador de conteúdo, um pouco de e-commerce. Evento, revenda física e serviço local aparecem pouco, e ele mesmo diz que nunca teve negócio local (UL2wNte9Pkw [01:42]). As **perguntas** dele transpõem para um negócio pequeno; as **táticas** (YouTube de busca, sequência de e-mail, minicurso) quase nunca.
2. **O canal virou funil em setembro/2026.** Até agosto ele não vendia nada no canal (só AdSense, podcast e patrocínio da AUVP). De setembro em diante vende mentoria (10 vagas, R$30 mil, KoieI6nHu7s) e a comunidade paga Business Base (R$5 mil/ano). As linhas "grandes decisões se tomam com pares", "decisão vale mais que conhecimento" e "canal é a única coisa que importa" nascem junto com esse produto. Ele mesmo dá a regra: quem vende uma vertical tem viés de dizer que ela é a melhor (9e-JfGqCuTs [07:19]).
3. **Ele generaliza o próprio caso.** A "escadinha" serviço → curso é a trajetória dele. A preferência por negócio pequeno, lucrativo e de pouca manutenção é a vida que ele escolheu, e ele admite isso (o7JgCP7veF4 [36:14]).
4. **Ele muda de opinião em público, e isso é útil.** A Parte 5 lista as viradas datadas. Quando duas posições dele brigam, quase sempre a diferença é o estágio do negócio, e é por isso que o Passo 0 existe.

---

## Parte 2 — A ótica em uma página

O método dele não é uma lista de dicas. É uma **ordem de perguntas** que ele faz antes de qualquer decisão de negócio. Aparece completa em poucos vídeos (9e-JfGqCuTs, onde aplica tudo ao próprio negócio; 4GLLVFsgEgk; LN_LWoAf2Ag) e em pedaços em quase todos.

**Passo 0 — Em que fase está isso?** Executar mais ainda resolve, ou chegou a hora de decidir e cortar, ou de contratar e gerir? Toda regra dele vale para uma fase e é errada na outra. (L00)

**Passo 1 — Isso pode me matar?** Qual o pior caso, ele é reversível, e eu continuo de pé para tentar outra variação? Aposta não come o colchão. (L01)

**Passo 2 — Qual é o número?** Conta de guardanapo com premissas escritas: quantos clientes, a que preço, com que margem, quantos existem e quantos entram por mês. Uma conta curta que mata a ideia vale mais que uma planilha que ninguém mexe. (L03)

**Passo 3 — Onde está o gargalo?** Receita = leads × conversão × ticket. Comparar cada fator com o normal do setor e mexer só no mais distante. Separar produto de distribuição antes. (L13)

**Passo 4 — Que hipótese isso testa, e qual é a mais crítica?** Testar primeiro a menos provável, com o menor teste que envolve dinheiro de verdade, e escrever antes o número que conta como sucesso. (L02)

**Passo 5 — Mais, melhor ou novo? E até quando?** Com algo que funciona, fazer mais até parar de funcionar. Definir antes, com data, a condição de saída. (L14)

Depois desses seis, a pergunta específica cai numa das famílias da Parte 3 (onde jogar, o que construir, como chegar no cliente, como tocar). Duas lentes de checagem fecham qualquer conselho: **desconfiar do consenso e seguir o dinheiro de quem dá a regra** (L21), e **perguntar o que continua escasso** quando a parte fácil fica barata (L20).

---

## Parte 3 — As linhas de raciocínio

Cada linha traz a pergunta que ele faz, o método, a conta quando houver, quando ele mesmo diz que não vale, e a evidência. O número entre parênteses é a quantidade de vídeos distintos em que a linha aparece no canal inteiro. A lista completa de ids de cada linha está em `_build/consolidado-ids.json`.

### A. Antes de tudo

#### L00 — Em que fase o negócio está e o que ela pede (27 vídeos)
- **Pergunta:** executar mais ainda resolve? Ou é hora de decidir e alocar? Ou de contratar e gerir?
- **Método:**
  1. Classificar em três fases: execução (fazer e testar), decisões difíceis (escolher e cortar), escala (contratar e gerir). O critério é a pergunta acima, não o faturamento.
  2. Hierarquia de necessidades da empresa: caixa → lucro → enraizamento no mercado → defensabilidade → algo maior. Se falta o de baixo, o de cima perde prioridade.
  3. Pensar e fazer se alternam: conta de papel na validação, execução na tração, estratégia de novo no platô.
  4. No começo, eficiência e pouca medição; com caixa perene, redundância e proteção.
- **Quando não vale:** faixas variam por modelo; negócio tradicional com demanda conhecida pula os primeiros estágios.
- **Evidência:** LN_LWoAf2Ag [02:49] [05:00]; YF488aXnK5E [15:30] [21:03]; LBMLYI3To2A [01:43] [09:18]; FcIJOflfnnE [09:33]; 3x7_MJvo1WE [23:31]; u_29sMaoBXI [10:47].

#### L01 — Não morrer: perda limitada e reversível (46 vídeos)
- **Pergunta:** se der errado, eu continuo de pé para tentar de novo? O dano é reversível?
- **Método:**
  1. Contar as tentativas que cabem numa vida ("balas no cartucho": ~2 a 5 anos por tentativa) e não queimar uma em ideia ruim.
  2. Decisão irreversível sobre algo durável não se resolve com teste rápido. Formular como aposta: X% de chance de dano grave contra ganho de 1,5–2x, e perguntar qual X você aceita.
  3. Perda máxima como fração do que se tem. Aposta não endivida e não gasta o colchão; começa como projeto lateral enquanto algo estável paga as contas.
  4. Mapear o que tiraria ~80% da receita: pessoa-chave, cliente-chave, canal-chave, plataforma, tecnologia. No começo, só saber; com caixa, reduzir.
  5. Ganho rápido não é renda permanente: não subir custo fixo em cima de pico. Em negócio sazonal, custo fixo também sazonal.
  6. Comparar sempre com o custo de oportunidade: o mesmo capital parado na renda fixa.
- **Conta:** ponto de indiferença da aposta (Parte 4, C14); capital × Selic (C9).
- **Quando não vale:** ele mesmo pareceu "queimar pontes" duas vezes; com reserva e sem dependentes o risco aceitável sobe.
- **Evidência:** XgJ0EDtQYoY [06:11] [10:04] [23:19]; EwwXRL_eQq8 [08:52] [09:25]; tJ132N4w2rE [01:42] [16:28] [21:28]; xZTkLefVQJk [03:18] [10:27]; kXZqQaFDLgA [27:12]; R-8LPNsA9Zs [17:24]; 3P-5dnkT4pE [07:45].

#### L03 — Conta de guardanapo antes de decidir (55 vídeos)
- **Pergunta:** uma conta simples, com premissas explícitas, já mata ou confirma a ideia?
- **Método:**
  1. Partir de uma dúvida concreta. Fixar alvo de **lucro**, não de faturamento.
  2. Engenharia reversa: lucro → faturamento (descontando imposto, equipe, margem) → preço × clientes → clientes por dia → aquisição necessária.
  3. Normalizar número grande por unidade comparável (por mês, por cliente, por funcionário) e triangular números que você sabe de cabeça.
  4. Testar a objeção com a mesma conta (quantos clientes posso perder?) e inverter a conta para achar o cliente (preço como % da renda dele).
  5. Calcular o teto de qualquer promessa antes de comprar (automação, funcionário, ferramenta).
  6. Mercado: quantos clientes eu preciso contra quantos existem e quantos **entram** por período. Imposto sobre faturamento come margem baixa por inteiro.
- **Conta:** C1 a C13.
- **Quando não vale:** número inventado é pior que nenhum, porque faz escolher a ideia ruim; modelo de negócio não é só planilha; número de concorrente e de IA pode ser mentira.
- **Evidência:** gVyp4FHRItA [02:46] [15:01] [20:32]; mPvolnFdIAc [06:11] [07:18]; oEqDs2AinKQ [00:36] [02:52]; E2P-hbKsmzU [03:57] [10:32]; HgJ3ia1U2Ok [02:14] [11:08]; kwOUgHTb_Ic [11:37].

#### L02 — Ideia é hipótese: testar a mais crítica, com dinheiro de verdade (62 vídeos)
- **Pergunta:** que hipótese este passo testa, qual é a menos provável, e que sinal real eu tenho de que alguém paga?
- **Método:**
  1. Quebrar a ideia nas partes (modelo, nicho, oferta, canal, diferenciação) e marcar cada uma como confirmada, parcial, contrária ou sem dado.
  2. Para as 2–3 incógnitas essenciais: hipótese + métrica + ação + número esperado, escritos antes ("isso precisa dar +30% de receita por lead para valer").
  3. Testar primeiro a menos provável (em ideia nova). Em queda de negócio já rodando com hipóteses igualmente plausíveis, testar primeiro a mais fácil de executar — ex.: público/posicionamento antes de reconstruir produto (wfVP6iJYtsQ [28:35] [29:15]). Validação em três moedas, nessa ordem: atenção, tempo, dinheiro. Cadastro e elogio não contam; venda conta.
  4. Validar pelo comportamento de quem já gasta com o problema, não pelo que dizem que comprariam. Se o cliente nunca tentou resolver sozinho (nenhuma gambiarra), provavelmente não paga.
  5. Lançar pequeno (lote piloto, pré-venda, landing) antes de comprar estoque ou marca.
  6. Medir o que a iniciativa afeta diretamente, não o faturamento total. Amostra mínima antes de julgar.
- **Conta:** limiar do teste (C12).
- **Quando não vale:** a maioria das decisões, inclusive o que testar, é intuitiva; quem conhece o nicho testa menos (L07). Ausência de sinal cedo não prova fracasso.
- **Evidência:** TF2M0LY_ilo [09:27] [21:39]; KdqyIxCSC7s [12:41] [15:27]; Aa3oSbUpFlg [16:36]; uaSGkODQEKg [02:16] [16:57]; RzJ5tdQM-kY [11:00]; -5kI7mqsXTc [12:36]; _-DpJijIslY [38:11]; VRiegzjpwxg [21:00] [22:20]; wfVP6iJYtsQ [28:35] [29:15].

### B. Onde jogar

#### L04 — Onde competir: demanda com pouca oferta boa (78 vídeos, a linha mais recorrente)
- **Pergunta:** neste mercado tem gente querendo comprar e pouca gente boa vendendo, num nível em que eu consigo ganhar?
- **Método:**
  1. Procurar **player ruim ganhando dinheiro**: é o teste de alta demanda e baixa oferta. Dois filtros: ruim no que importa para aquele cliente, e lucro (não faturamento).
  2. Contar a densidade de excelentes no topo, não o número de concorrentes. Escolher a mesa um pouco abaixo da sua habilidade.
  3. Se a entrada é fácil para você, é fácil para qualquer um: oportunidade fácil é arbitragem e fecha. Margem alta e visível chama entrante.
  4. Concorrente ruim é oportunidade; concorrente **irracional** (sonega, não sabe a própria margem, queima dinheiro de fora) é motivo para não entrar.
  5. Checar o que destrói lucro no nível do mercado: custo de saída alto, capacidade perecível ou sincronizada (todos lotam e esvaziam juntos), rival subsidiado, quem cobraria mais de você se você ganhasse muito.
  6. Timing: o que mudou (plataforma, tecnologia, regulação) e quanta gente já enxerga o caminho.
  7. Negócio local: raio de deslocamento do cliente × 2 define a concorrência; fazer a conta de guardanapo do lucro de cada vizinho.
- **Conta:** negócio local (C11).
- **Quando não vale:** a leitura da própria mesa é intuição e pode estar errada; fórmula saturada "funciona menos", não deixa de funcionar.
- **Evidência:** rGvN7u4zIt4 (teste "ruins ganham"); niOZWtYgFBw; na_NDSN8orQ [03:54] [06:08]; jO_xCVKsqfw [13:13]; 0Su0Bc7EibU [03:23] [12:41]; bVk9B3FMeFQ [02:46] [07:45]; pjh7MMI-2oo [05:27] [15:21]; UL2wNte9Pkw [07:49] [18:53]; 1cqOZmFexBw [01:08]; VRiegzjpwxg [17:41] [18:58]; u_29sMaoBXI [01:56] [02:38]; wfVP6iJYtsQ [08:52] [10:51].

#### L05 — Nichar até o cliente dizer "é pra mim" (34 vídeos)
- **Pergunta:** para quem exatamente é isso, num recorte estreito o bastante para destravar canal e preço?
- **Método:**
  1. Especializar no nível em que o cliente se reconhece ("pizzaria", não "PME").
  2. Fazer a conta de quantos clientes você precisa (20–50 num serviço), não do mercado inteiro. No nicho, poucas conversas fecham muito mais.
  3. Quanto maior o mercado, mais estreito o nicho.
  4. O ganho principal do nicho é viabilizar canal (feira, palavra-chave, grupo do setor) e subir conversão.
  5. Quem já fatura sem nicho pode nichar só a frente (anúncio e página por tipo de cliente) sem mudar o produto.
- **Conta:** conversas por cliente (C13).
- **Quando não vale:** nicho ruim puxa para baixo; precisa de demanda recorrente. Em serviço, começar generalista é fase de aprendizado aceitável (mudou de posição, Parte 5).
- **Evidência:** 02LhIOHnlWc [07:44] [09:21]; WZFjGU9QWks [03:45] [15:14]; uZLiJ6ChleM [15:52]; N1bQiBuiykM [12:14]; pOmAGy-bDWY [04:26] [09:56]; 6L1l863zwuQ [04:09] [08:57].

#### L07 — Conheço esse mercado por dentro? (46 vídeos)
- **Pergunta:** consigo decidir bem aqui sem testar tudo, ou vou aprender pagando caro?
- **Método:**
  1. Trocar "o nicho dá dinheiro?" por "eu decido bem nesse nicho?". Com intimidade, poucas hipóteses; sem ela, centenas.
  2. Fontes de intimidade: anos trabalhando no setor, família, hobby, problema que você já teve.
  3. Conversar longo com cliente real: ~1 hora, sem mostrar produto, sobre o que ele fez (não o que faria). Dezenas de conversas antes de lançar.
  4. Antes de entrar ou de uma decisão nova, falar com quem já opera e com quem já passou pelas duas opções.
  5. Achar os clientes fora da curva (os que gastam 10–100x a média) e entender de onde vieram.
- **Quando não vale:** errar o nicho não mata, só rende menos; entrevistar mal induz a resposta.
- **Evidência:** ZEVTwlCNxmM [05:29] [15:23]; DVIp19sCNL4 [22:16]; dVZaTvIkICk [12:17] [20:05]; Miu_4IrD4L4 [12:38] [14:19]; 4DbK1OHcUnI [19:38].

#### L11 — Para quem vender: quem já gasta, e o melhor que a média (24 vídeos)
- **Pergunta:** quem tem orçamento recorrente para o que eu resolvo, e quem já é bom e paga para ficar excelente?
- **Método:**
  1. Vender para quem gasta muito com aquilo (folha, marketing, operação), não para quem "tem dinheiro".
  2. Perguntar "qual é o B2B do meu mercado?" e mapear todos os compradores possíveis antes de escolher.
  3. Ajudar o nota 9 a virar 10 vale mais e é mais fácil que levar o nota 5 a 6; cliente nota 5 só com solução mágica.
  4. Em mercado fragmentado, escolher o corte com maior disposição a pagar.
  5. Preço até um décimo do ganho de curto prazo do cliente.
  6. Quando o valor do produto são os outros clientes (comunidade, evento fechado, grupo), selecionar quem entra (aplicação) e abrir mão da pressão de fechamento: urgência e promessa de transformação trazem o cliente nota 5. Na primeira turma, provar duas coisas: um mínimo de gente pra existir o produto e gente melhor que a média (VrVUQhcVdl8 [03:23] [03:57] [04:31]).
- **Conta:** regra do 10x (C15).
- **Quando não vale:** se o nicho atual já dá certo, ignore; B2B vende mais devagar. Fonte única e dita no meio do pitch da própria comunidade (VrVUQhcVdl8): o "não faço pressão" também vende escassez de vaga anual.
- **Evidência:** HfCeSvxLilI [04:25] [10:18]; pyyjh2rMCcM [06:03] [14:27]; wnqNZqE1IXE [05:25]; 2IXXAaKgUT8 [12:41]; q5-bz-rBrSg [09:59]; VrVUQhcVdl8 [03:23]; wfVP6iJYtsQ [14:54] [27:07].

### C. O que construir

#### L09 — Primeiro degrau: caixa e aprendizado rápido com pouco capital (53 vídeos)
- **Pergunta:** que modelo paga as contas e me ensina o mercado sem exigir capital que eu não posso perder, e o que ele acumula para o próximo?
- **Método:**
  1. Em dúvida, serviço: exige duas habilidades (fazer e vender) contra ~18 de um produto, e o caixa entra em semanas.
  2. Subir no máximo dois degraus por vez (serviço → serviço padronizado → produto de escala). O caixa do degrau atual paga o seguinte.
  3. Vender caro para poucos antes de barato para muitos.
  4. O atendimento um a um gera método, linguagem do cliente, conteúdo e prova para o produto seguinte.
  5. Primeiro pedaço perto da sua vantagem, com cliente melhor que a média, que dê acesso ao próximo pedaço (não uma ilha).
  6. Com juro alto: pouco investimento e geração de caixa.
- **Conta:** ticket × base por degrau (C16).
- **Quando não vale:** quem já tem capital e know-how pode pular degraus; serviço é bom começo, não necessariamente para a vida toda.
- **Evidência:** ul6TUtuDEgM [02:56] [10:44]; ewoLrzg8zn0 [03:18] [09:22]; 0zRfTThgu-M [05:00] [12:16]; grTiCx6rMjU [08:23] [21:01]; WSDKaSsJzHk [23:13]; VRiegzjpwxg [00:38] [08:59]; 6L1l863zwuQ [11:36] [12:57].

#### L08 — O que impede alguém de copiar? Ativo, não esforço (46 vídeos)
- **Pergunta:** o que eu construo que um entrante desiste de copiar quando faz a conta de tempo e custo?
- **Método:**
  1. Estratégia = mercado pouco competitivo + vantagem durável.
  2. Teste da tríade: difícil, caro, demorado (as três se compensam). Difícil só vale se der vantagem.
  3. Fora de serviço, resultado é função de ativo acumulado (lista, reputação, acervo, relacionamento, prova), não do esforço do mês.
  4. Fontes que ele cita: relacionamento, canal próprio, efeito de rede, custo de troca, prova acumulada em ciclo longo, artefato que o cliente passa adiante.
  5. Pensar em defesa só depois de ter algo que gera caixa.
  6. Perguntar como esse tipo de negócio costuma morrer e checar se você tem o que evita isso.
- **Quando não vale:** iniciante absoluto pode começar pelo fácil; defensabilidade é a parte mais difícil e varia caso a caso.
- **Evidência:** _-DpJijIslY [03:50] [04:58]; na_NDSN8orQ [19:50]; SHY-NeINBic [03:52] [10:05]; STWI6MyDJ-g [16:16]; EVO9BUB5new; Lvt_-0pUPHc [04:28].

#### L06 — Diferenciação: ser a escolha óbvia de uma fatia (44 vídeos)
- **Pergunta:** para qual fatia (1–10%) eu sou a escolha óbvia, e em que aspecto importante sou completamente diferente do resto?
- **Método:**
  1. Listar o que todo mundo no mercado faz igual e ir na direção oposta em um aspecto importante (modelo, público, oferta, canal ou posicionamento), por inteiro.
  2. Diferencial específico ("atende em 5 minutos"), nunca "qualidade".
  3. Copiar o que já foi validado em outro lugar e pôr o diferencial num ponto só. Importar de um mercado mais sofisticado o que lá é obrigação.
  4. Se o cliente compara, compara preço: nomear um problema real que ainda não tem nome cria categoria.
  5. Marca: precisa quando há concorrência, decisão rápida (prateleira) ou ticket alto; não precisa com demanda latente e pouca concorrência.
- **Quando não vale:** mecanismo único tem validade; diferenciar pela oferta exige criar produto novo.
- **Evidência:** oep0O_hZ1f4 [01:43] [08:18]; DVIp19sCNL4 [02:12]; k3vognmlR6g [00:33] [16:27]; AqVu5HEXR6o [12:08]; r0wroXIQHiE; Gpv6kL_JHRo [31:09]; VRiegzjpwxg [10:56] [12:12].

#### L12 — Preço e valor (36 vídeos)
- **Pergunta:** em que faixa de preço eu quero jogar, meu produto cabe nela com margem, e quanto tempo o cliente fica?
- **Método:**
  1. Começar pelo preço que o mercado paga, derivar o custo permitido e redesenhar o produto. Mudar o produto, não o preço.
  2. Valor sobe quando o tempo e o esforço até o resultado caem perto de zero (equação de valor: sonho × chance ÷ tempo × esforço). Custo é piso de preço, não o preço.
  3. LTV antes de CAC: necessidade × frequência × duração. O custo de aquisição sobe com o tempo; a duração você escolhe ao decidir o que vender.
  4. Preço por comprometimento de renda: que fração do orçamento do cliente isso consome?
  5. Produto barato é aquisição ou filtro, não lucro.
  6. Às vezes capturar menos agora preserva algo maior (preço cheio, público certo, recomendação).
- **Conta:** C2, C4, C5, C10, C15.
- **Quando não vale:** preço alto exige nome e é para poucos.
- **Evidência:** HmG0fzAdRwE [11:11] [14:35]; D3heLaAOQF0 [01:13] [05:07]; uULCC4iCjl8 [04:29]; yZrYqROxR8g [18:24]; gVyp4FHRItA [08:57]; hs7eWj86KVg.

#### L18 — Portfólio: cada linha de receita com uma função (20 vídeos)
- **Pergunta:** que papel cada linha cumpre (caixa, reputação, teste, estabilidade), e a segunda cobre o ponto fraco da primeira?
- **Método:**
  1. Nem toda linha existe para dar lucro; uma pode ser mídia ou reputação que alimenta as outras.
  2. Escolher o segundo modelo pelo ponto fraco do primeiro (CAC, recorrência, sazonalidade).
  3. Um negócio estável mais uma aposta, não cinco frentes.
  4. Vender mais para a base antes de buscar base nova, sem diluir o que fez você ser escolhido.
- **Quando não vale:** não é para iniciante; combinar exige ser bom nas duas coisas.
- **Evidência:** SJG_1YqGAEs [19:53] [30:53]; FcbTcTwSu9o [14:44]; M7fkmeoY090 [01:39]; jr0-d7fyvNo [39:04].

### D. Como chegar no cliente

#### L10 — Distribuição e canal (65 vídeos)
- **Pergunta:** eu tenho canal ou pseudocanal? Controlo a aquisição e sei a conversão de cada etapa?
- **Método:**
  1. Todo negócio tem duas metades, produto e distribuição; distribuição é a mais difícil.
  2. Canal de verdade: você controla, a fonte não seca, e você sabe responder com o número de cada etapa. Postar de vez em quando e indicação esporádica são pseudocanal.
  3. Pescar onde o comprador já está e onde há pouco pescador. Canais envelhecem: descoberta → ouro → saturação → guerra.
  4. Ver o que o canal deixa você capturar: que alavancas (preço, experiência, relacionamento) sobram e em que estado mental o comprador está.
  5. Infraestrutura pela fase: manual para os primeiros 10–50 clientes; automação só quando o problema é escala.
  6. Prestador de serviço: começar por quem o cliente encontra antes de você (profissionais vizinhos). Parceria com quem já tem a atenção: proposta sem risco e sem trabalho para o parceiro.
  7. Só dois caminhos contra aquisição cara: cliente que fica muito tempo ou canal próprio difícil de copiar.
  8. Descobrir o canal é trabalho do dono e não se delega.
- **Conta:** funil de canal (C17); indicação contra churn (C18).
- **Quando não vale:** se o canal atual funciona, não pare; confirmar antes que o gargalo é canal e não produto.
- **Evidência:** QgYp3RPy8jU [03:21] [16:04] [22:35]; YgJnPmVWcUs [02:45] [07:38]; 8L1CWPvRKIg [01:09] [05:32]; ZRbNOgLXSm8 [04:25] [07:10]; kTobglkfjLg [00:02] [08:52]; ghvWlCFhcOg [17:41] [20:57]; VRiegzjpwxg [24:56] [28:20]; u_29sMaoBXI [06:41] [08:09]; wfVP6iJYtsQ [12:11].

#### L17 — Confiança como ativo, não alcance (49 vídeos)
- **Pergunta:** isso gera confiança de gente que volta, ou só visualização?
- **Método:**
  1. Medir audiência por recorrência e profundidade, não por número de seguidores. Acompanhar fluxo (novos por período), não estoque.
  2. Viralizar não converte. Conteúdo traz atenção; audiência é confiança em escala.
  3. Definir a função do conteúdo: massa, idolatria ou demonstração de competência. Prestador só precisa da terceira.
  4. Conteúdo original sai do resíduo do próprio trabalho.
  5. Aparecer como fundador só vale para quem tem talento para chegar ao topo daquele canal; é decisão pessoal, não de negócio.
- **Quando não vale:** sem ~2 anos de constância não espere resultado; público amplo é jogo de influenciador.
- **Evidência:** OK4qteR_Pcs [01:39] [04:25]; KidfKNRoMfA [08:29]; _ic7zaTJ1wY [33:12]; l44OxK0pvW8 [01:06] [16:13]; 4kxnpzNmo3Q [07:43]; b_PV2gGFrDI; u_29sMaoBXI [17:44] [18:23]; wfVP6iJYtsQ [25:42].

#### L19 — Mensagem e promessa (37 vídeos)
- **Pergunta:** um desconhecido entende em 5 segundos o que é, que resultado dá e se é pra ele, com as palavras dele?
- **Método:**
  1. Se não consegue prometer nada, não sabe o que o produto faz. Prometer só o que você controla.
  2. Pedir a clientes que descrevam o produto e montar a mensagem com as frases deles. Clareza acima de apelo.
  3. Posicionamento = nome + estética + quais atributos você destaca; não pôr todos em evidência.
  4. Prova escolhida de propósito: trocar promessa futura por fato passado em cliente parecido ("Fiz X para Y e tive resultado Z", em case de 4 partes com números: problema, tentativas anteriores, abordagem e resultado — 6L1l863zwuQ [01:23] [04:49] [06:54]); um depoimento por objeção; estatística acima de caso de superação.
  5. Se a mensagem é boa e a conversão cai, trocar o meio antes da mensagem.
- **Evidência:** hM9vRxQjLoU [01:41] [21:40]; aUnwyceLacA [00:34] [03:16]; KEbEN_OQ2g0 [16:16]; 9nd1XiOzsrI [05:35]; yCYffkwjqu8 [02:13]; 6L1l863zwuQ [01:23] [04:49] [06:54].

### E. Como tocar

#### L13 — Gargalo, foco e corte (59 vídeos)
- **Pergunta:** o que está segurando o resultado hoje, e o que eu elimino antes de adicionar?
- **Método:**
  1. Receita = leads × conversão × ticket. Comparar cada fator com o normal do setor e atacar o mais distante.
  2. Produto bom (elogio, boca a boca, gente que volta) → parar de mexer nele e ir para distribuição. Dentro da distribuição: mensagem antes de canal.
  3. Antes de adicionar, cortar: simular "e se eu tirar estas três coisas?" (tempo liberado contra lucro perdido).
  4. Um motor por vez: crescer, lucrar, simplificar ou defender.
  5. Teto de ~3 projetos relevantes por ano. Medir a fração do tempo nas três prioridades, não as horas.
  6. Trabalho criativo denso rende ~3 h por dia; uma reunião destrói uma tarde de quem cria.
- **Conta:** fórmula da receita (C1); simplificação (C19).
- **Quando não vale:** simplificar dói no curto prazo; quem ainda não fez nada precisa de movimento antes de foco.
- **Evidência:** 4GLLVFsgEgk [02:49] [11:40]; TPL2qGCfi_c [06:42] [12:13]; jNTpUnrB-pY [05:00] [07:45]; wJbFSJmVkqs [02:43]; GeNZdgI03sw [12:34]; 6Yt6aVA1azk [09:21]; RrAG4mfrsQM [03:55]; VRiegzjpwxg [13:35] [15:39].

#### L14 — Insistir, melhorar ou largar (41 vídeos)
- **Pergunta:** o que tenho é "suficiente" para cavar mais fundo, ou é hora de explorar outra coisa, e que freio eu coloco?
- **Método:**
  1. Três alavancas em ordem de risco: mais, melhor, novo. Com algo que funciona, fazer mais até parar de funcionar.
  2. O novo acerta 2–5% das vezes: são ~20 tentativas. Desconfiar da grama mais verde, porque você conhece o custo do atual e subestima o do novo.
  3. Classificar a curva: penhasco (bom no começo e despenca) → sair; beco (esforço sem sinal nenhum) → sair ou mudar algo; vale (sinal cedo, trecho longo difícil) → pode persistir se houver entusiasmo e recurso.
  4. Escrever antes de começar a condição de saída, com métrica e data.
  5. Se o negócio nunca foi bom e o dos concorrentes também não, é o negócio errado. Sem investidor, ninguém obriga a fechar: cuidado com a morte lenta.
  6. Fazer antes de estar pronto, na dose mínima que já dá resultado.
  7. Em queda de faturamento, investigar com pares do setor se é fase temporária ou tendência estrutural antes de insistir ou pivotar (wfVP6iJYtsQ [05:29] [06:57]).
- **Conta:** tentativas no novo (C20).
- **Quando não vale:** dobrar volume não dobra resultado; o "mais" tem teto.
- **Evidência:** JJKUTdZlBIg [04:58] [07:08] [14:45]; XPfhKHaXOY4 [11:01] [16:02]; hBeCIkE6GLs [02:16] [21:29]; WCWq1jkXDxo [05:02] [24:08]; o7JgCP7veF4 [22:32]; wfVP6iJYtsQ [05:29] [07:37].

#### L16 — Delegar, e em que ordem (36 vídeos)
- **Pergunta:** isso é contratável e independe do concorrente, ou é jogo adversarial em que só eu tenho licença para errar?
- **Método:**
  1. Ordem: eliminar → automatizar → delegar.
  2. O dono descobre (hipótese, erro, acerto) e delega o que já acerta. Descoberta de canal não se delega.
  3. Estratégia → tática → teste na operação → só então passar a operação adiante.
  4. Régua de quem recebe: no primeiro dia já traz problema com solução proposta.
  5. Teste final: a empresa sobrevive 6 meses com o dono trabalhando 1 hora por semana?
- **Quando não vale:** ideal é o dono controlar produto e marketing; delegar é concessão de tempo.
- **Evidência:** AOkf4FY9LuE [10:31]; _aPvjTWAyvQ; it7tlTOuu4U [03:20] [10:23]; Q3bfKBYBjpg [09:42]; Dw0_xIDj3Xc [12:35].

#### L15 — O modelo combina com quem toca? (43 vídeos)
- **Pergunta:** que rotina, ônus e tamanho de ambição vêm com essa escolha, e eu quero isso?
- **Método:**
  1. Olhar o custo de rotina que o negócio impõe (ele chama de "bucha"), não só o retorno.
  2. Escolher primeiro a vida que se quer, depois o negócio que a proporciona.
  3. Triângulo: potencial × velocidade × pouca manutenção, escolha dois.
  4. O modelo premia o que você é bom e gosta? Combinação rara de habilidades no top 20% vale mais que uma no top 1%.
- **Quando não vale:** a preferência dele por negócio pequeno e calmo é dele, não a melhor para todos.
- **Evidência:** w4nvlSL_Ccc [02:15] [08:54]; HRAjJGM7zic [06:05]; f2dtxkUM60s [01:43]; _wchMsdfero [08:25]; wNFdUpOGgOc.

### F. Lentes de checagem

#### L21 — Desconfiar do consenso e seguir o dinheiro (17 vídeos)
- **Pergunta:** essa crença é minha ou é consenso? Existe um contraexemplo que derruba o "precisa de X"? De onde vem de verdade o dinheiro de quem exibe o resultado?
- **Método:**
  1. Um contraexemplo basta para derrubar uma regra do tipo "precisa de X".
  2. Se algo existe em todas as empresas, há um custo que ele reduz; procurar qual.
  3. Ler onde o dinheiro entra: curso que empata e mentoria que lucra, marca no prejuízo usada como vitrine. Faturamento não é lucro.
- **Evidência:** ilkbofTqkhM [01:10] [21:32]; R-8LPNsA9Zs [06:32] [09:47]; XspS0WfQG4E [00:34]; 4kxnpzNmo3Q.

#### L20 — O que continua escasso quando a parte fácil barateia (18 vídeos)
- **Pergunta:** se execução e conteúdo ficam abundantes (IA), onde está o valor que sobra?
- **Método:**
  1. O valor migra para o escasso: na entrega, julgamento de quem assume o risco; na distribuição, confiança.
  2. Ancorar a estratégia em coisas que não mudam em 10 anos e cruzar duas delas.
  3. Por modelo: agência vira conselheiro de confiança do nicho; conhecimento vira acompanhamento, conexão e decisão; trabalho com emoção, memória ou custo alto de erro resiste melhor.
  4. Em disciplina relativa (marketing, distribuição), tecnologia igual à dos concorrentes satura e não cria vantagem; o fosso sobra em confiança (u_29sMaoBXI [15:01] [17:44]). Em software, evitar vender solução simples para quem constrói em casa com IA; para técnicos pragmáticos, oferecer boa API/CLI/MCP; para não-técnicos, a IA joga a favor do produto pronto (wfVP6iJYtsQ [14:54] [19:41]).
- **Quando não vale:** a IA ainda não barateia toda a execução.
- **Evidência:** PtY9blQKJ6U [04:20] [09:54]; 51JUP3IffWA [01:41] [21:55]; dWkBbtip-oo [04:25]; cUeVYLHJ3s8; zBUfQQEDikQ [03:51]; u_29sMaoBXI [15:01] [17:44]; wfVP6iJYtsQ [08:52] [19:41].

---

## Parte 4 — As contas

Fórmulas que ele usa, com o exemplo que ele dá. Todas rodam em `contas.py` da skill; o autoteste reproduz os números marcados com ✓.

| # | Conta | Fórmula | Exemplo dele | Fonte |
|---|---|---|---|---|
| C1 | Receita | leads × conversão × ticket; comparar cada fator ao normal do setor | — | 4GLLVFsgEgk [02:49] |
| C2 | Custo de aquisição | custo por lead ÷ conversão | R$0,10 ÷ 1% = R$10; R$8 ÷ 1% = R$800 ✓ | _9xJCHCBrik [03:52] |
| C3 | Meta de lucro reversa | lucro ÷ margem = faturamento; ÷ ticket = clientes; ÷ dias = por dia | meta R$300 mil/mês de lucro pede ~R$1 mi de faturamento | oEqDs2AinKQ [02:52]; TgyUqp0R79E [20:08] |
| C4 | Subir preço | lucro = clientes × (preço + Δ) − custo; quantos posso perder | agência 150 × R$1.200, custo R$165 mil → lucro R$15 mil; +R$100 → R$30 mil; empata com 75 clientes se o custo é variável; com custo fixo, 140 clientes dão R$17 mil ✓ | gVyp4FHRItA [17:12] [18:52] [19:26] |
| C5 | Comprometimento de renda | preço × frequência ÷ renda do cliente | R$200 × 4 ÷ R$3.560 ≈ 22,5% ✓ | gVyp4FHRItA [08:57] |
| C6 | Teto de uma promessa | (capacidade possível ÷ atendidos hoje) − 1 | 10 leads/dia, 8 atendidos → teto +25% ✓ | mPvolnFdIAc [05:05] |
| C7 | Fluxo de mercado | população ÷ vida média ÷ 365; B2B: estoque ÷ vida útil | 200 mi ÷ 80 ÷ 365 ≈ 6.850/dia; 42 mil postos ÷ 40 anos ≈ 1.050/ano ✓ | E2P-hbKsmzU [02:49] [04:29] |
| C8 | Unidade econômica | preço − produto − marketing − outros | 200 − 50 − 80 − 20 = 50 ✓ | HgJ3ia1U2Ok [11:08] |
| C9 | Custo de oportunidade | capital × taxa livre de risco, contra o retorno do negócio | R$1 mi a 15% = R$150 mil/ano ✓ | WSDKaSsJzHk [15:31]; OIztm2TZ6uk [06:36] |
| C10 | Margem × giro | capital × giro × margem líquida | R$1 mi girando R$10 mi a 5% = R$500 mil/ano, acima dos R$150 mil da Selic ✓ | 5gholL6LkzA [16:26] |
| C11 | Negócio local com vizinho | margem bruta − custo fixo; refazer com a margem dividida | R$50 mil − R$20 mil = R$30 mil; com concorrente, R$25 mil − R$20 mil = R$5 mil ✓ | UL2wNte9Pkw [07:49] [09:59] |
| C12 | Imposto sobre faturamento | faturamento × margem − imposto (% do faturamento) | R$200 mil × 80% − R$20 mil = R$140 mil; R$200 mil × 20% − R$20 mil = R$20 mil ✓ | kwOUgHTb_Ic [11:37] |
| C13 | Nicho e conversão | clientes desejados ÷ taxa de fechamento por conversa | 10 clientes: 20 conversas no nicho contra 100 no genérico ✓ | WZFjGU9QWks [15:14] |
| C14 | Ponto de indiferença da aposta | chance máxima de dano aceitável = 1 − 1 ÷ multiplicador do ganho | ganho 1,5x → 33%; 2x → 50% (derivado; ele formula a pergunta, a conta fechada é desta síntese) | tJ132N4w2rE [20:22] |
| C15 | Preço por retorno | preço ≤ ganho de curto prazo do cliente ÷ 10 | gerar R$500 mil → cobrar até R$50 mil ✓ | q5-bz-rBrSg [09:59]; HfCeSvxLilI [10:18] |
| C16 | Ticket × base | meta ÷ ticket = clientes necessários | app de R$1–2/mês precisa de dezenas de milhares; serviço de R$3–5 mil precisa de 3–5 | ul6TUtuDEgM [02:20] |
| C17 | Funil de canal | etapa × conversão até o cliente | 1 vídeo/dia → 10 mil views → 20 conversas → 2 calls → 1 cliente | QgYp3RPy8jU [00:01] |
| C18 | Indicação contra churn | clientes × churn mensal = perdas; se indicações ≈ perdas, estagna | 100 × 5% = 5 perdidos; 5 indicações → parado ✓ | pOmAGy-bDWY [19:48] |
| C19 | Troca da simplificação | tempo liberado contra faturamento perdido | empresa 80% mais simples por 10–20% menos de faturamento | 4GLLVFsgEgk [14:26] |
| C20 | Tentativas no novo | 1 ÷ taxa de acerto | 5% → 20 tentativas ✓ | JJKUTdZlBIg [07:08] |
| C21 | LTV/CAC | margem do cliente ao longo da vida ÷ custo de aquisição | LTV 300 ÷ CAC 100 = 3 ✓ | oSja5EZGipU [02:53] |
| C22 | Estoque parado | margem esperada contra o que o capital renderia no tempo parado | carro a R$80 mil para vender a R$90–100 mil | oQfUAcYfnIY [30:19] |
| C23 | Regra do 72 | 72 ÷ taxa = anos para dobrar | 7% real ≈ 10 anos; 30 anos ≈ 8x ✓ | mrFwXF42hMY [00:02] |

---

## Parte 5 — Onde ele se contradiz e o que mudou

Use isso para não aplicar uma frase dele fora da fase em que ela vale.

- **Produto antes ou distribuição antes.** Em fev/2026 manda achar o produto que sai sozinho antes de canal (FcIJOflfnnE [20:04]); 26 dias depois manda resolver aquisição antes do produto (ghvWlCFhcOg [20:57]). Em out/2026, com IA, diz que a primeira hipótese a provar é distribuição (osxaJUvU-b8). Leitura útil: quem adapta algo que já existe tem gargalo em distribuição; quem inventa algo novo, em produto.
- **Começar generalista.** Jan/2026: ninguém deveria (02LhIOHnlWc [09:21]). Mar/2026: em serviço, é fase de aprendizado válida (WZFjGU9QWks [18:29]).
- **Força bruta.** Set/2025: caminho válido conforme a personalidade (_-DpJijIslY). Out/2025: se está difícil, talvez não seja para você (G1MjEMK-Cs4). Mar/2026: só para quem já sabe o que faz (WCWq1jkXDxo [19:16]).
- **Muitas coisas ou poucas.** Dez/2025: quem não fez nada deve se mexer e fazer muito (2gPI08GC7tw [16:11]). Jan/2026: três projetos por ano (wJbFSJmVkqs [02:43]). Resolve-se pelo estágio.
- **Fazer de qualquer jeito.** Set/2026: distribuição "nas coxas" é melhor que nada (VoX1dlgyukM). Out/2026: postar de vez em quando é pseudocanal (QgYp3RPy8jU).
- **Negócio local e tradicional.** Mai/2025: viável para quem conhece a execução (IPXQglA8GQw [17:04]). Dias depois: não recomenda "nem pro pior inimigo" (kwOUgHTb_Ic [20:58]). Jul/2025: dá método de diligência, mas segue sem recomendar para a maioria (UL2wNte9Pkw [01:08]).
- **Trabalhar sozinho.** Set/2024: delegue ou automatize, o negócio dele é de uma pessoa só (iXJjUOkqTIs). Out/2024: mudou de opinião, isso adia aprender a delegar; propõe time sênior de 5–8 (wW8_clw3X5g).
- **Resolver problema.** Mai/2026: "resolver problema" é o maior mito, há valor que não resolve dor nenhuma (N-G80DxV0rE). Mesmo mês e o seguinte: venda pela dor (k3vognmlR6g, HKEmx6lEkyQ). Leitura útil: o modelo gera valor; a mensagem fala da dor.

---

## Parte 6 — O que não transpõe, e como usar num negócio pequeno

**Não copiar:** YouTube de busca, sequência de e-mail, minicurso, a escada serviço → curso → SaaS como destino, a régua de margem de infoproduto (80–90%), e o pitch de comunidade e mentoria. São a instanciação dele.

**Regra de uso:** rodar a pergunta de cada linha do zero para a frente em questão, com os números dela. Citar o vídeo só quando o raciocínio dele acrescenta algo que a conta sozinha não dá.
