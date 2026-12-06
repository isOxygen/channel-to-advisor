# Método de gestão — Bruno Nardon

Fonte: canal https://www.youtube.com/@bruno.nardon, os 169 vídeos publicados de 01/08/2023 a 25/11/2026 (cerca de 123 horas). Registrado em 21/10/2026, como base da skill `/conselheiro-gestao`. Substitui como doutrina principal o `sistema-de-gestao-bruno-nardon.md`, feito em 07/10/2026 com 23 vídeos e 13 linhas; o arquivo antigo fica como histórico.

Como foi feito, e onde conferir:

- **Transcrição:** legenda automática do YouTube, convertida em texto com carimbo `[mm:ss]`; nos vídeos sem legenda, Whisper local. Fica em `transcricoes/`. Nomes próprios saem errados com frequência (o fichamento marca "sic?").
- **Lacuna:** dois podcasts longos seguem sem transcrição utilizável e não entraram: 6M8ZVpsQXxs (Diógenes Malaquias, 71 min, 2,7 mil palavras transcritas) e rphSsl9P8so (Insider, 77 min, 2,2 mil palavras). Por isso são 167 fichamentos, não 169.
- **Fichamento:** um arquivo por vídeo em `fichamentos/<id>.md`, com pergunta, raciocínio passo a passo, regras, casos, números e tensões, tudo com timestamp. Cada item traz a voz: `[A]` é o Nardon, `[C: nome]` é convidado. Só `[A]` conta como evidência de linha.
- **Síntese:** o canal foi lido em quatro fatias cronológicas de 39 vídeos (`_build/sintese-parte1..4.md`), cada uma com linhas recorrentes, contas, conceitos, mudanças de opinião, isoladas, viés e raciocínio de convidados.
- **Consolidação:** as 124 linhas das fatias foram fundidas nas 19 linhas abaixo (G00 a G18) por `_build/consolidar.py`. O dicionário `MAP` diz quais linhas de fatia formam cada linha; `consolidado-ids.json` lista os vídeos distintos de cada uma, e o número entre parênteses no título de cada linha é o tamanho dessa lista. Nenhuma linha de fatia ficou sem destino.
- **Inventário:** `inventario.tsv` (data, id, duração, views, palavras, título).

Para checar qualquer afirmação daqui: pegar o `id [mm:ss]`, abrir o fichamento e, se precisar, a transcrição no mesmo minuto.

Convenção de nomes: **linha G00–G18** (sempre com dois dígitos) é uma linha de raciocínio; **conta K1–K33** é uma linha da tabela da Parte 4. As linhas G1–G13 do arquivo antigo são outra numeração e só aparecem na Parte 5, sempre como "antiga G..".

---

## Parte 1 — De onde vem e com que viés

Nardon é cofundador do G4 Educação e o sócio "da porta pra dentro": operação, gestão, finanças, gente. Antes, Kanui, Dafiti (Rocket Internet) e Rappi. O canal tem três vozes: o podcast Papo de Gestão (2023–2024, quase tudo entrevista), vlogs de bastidor e de triathlon (2025), e a série sobre o sistema de gestão e a IA do G4 (2026).

Cinco coisas para ter na cabeça ao usar o resto:

1. **A maior parte do canal é a voz de outra pessoa.** Pela marcação dos fichamentos, 23 vídeos são só dele, 91 são mistos e 42 são do convidado. Nos mistos, o raciocínio dele aparece em apartes, perguntas e resumos, raramente em método longo. A doutrina abaixo conta só o `[A]`; o que é do convidado está na Parte 7. Mesmo na série de 2026, boa parte da mecânica (painel, card de bônus, fóruns) é explicada por Misa, Heitor, Chico e Mari, e ele dá o porquê e faz as contas.
2. **Quase toda a evidência é uma empresa só.** O G4 de hoje (500+ pessoas, R$750 mi de meta em 2026) e lembranças da Kanui. Ele mesmo repete que com 10 pessoas não fazia nada disso: até 10 pessoas, três números e uma conversa diária (Kav8EBXyndA [09:55]); com 10 pessoas não cabe esse volume de reunião (hCOp_oYAo-M [20:28]); empresa pequena precisa de um objetivo de 3–5 anos e um Excel (cLAKUNtKvVk [22:38]). Essa ressalva virou o Passo 0.
3. **Esporte faz as vezes de caso.** Em 2025 metade do material é vlog de Ironman, Tour de France e viagens. Várias linhas (meta por degraus, plano decidido a frio, pressão com hora para aliviar, compromisso externo, aprender com treinador) se apoiam só ou principalmente nessa analogia. A ponte com empresa é dele, por analogia, não método testado em empresa. Cada linha da Parte 3 marca onde isso acontece.
4. **O canal vende.** Programas G4 por faixa de faturamento (Gestão e Estratégia, Traction), G4 Club, G4 Valley, Sprint de Planejamento, mentorias e Advisor, e em 2026 o G4 OS como vitrine de IA, com iscas de material por DM em quase todo episódio de 2024. Fornecedores do G4 aparecem como convidados (Blip em uv1sHJTIFxA, SKAPS em hD4R6NUL0wk, Conta Azul em YvDneR_w7YU, Sólides em vCjFXJ44Y50, Auddas em aVtQdP7kiR8, Stark Bank em WGdejlWQA2M). Ele mesmo admite que o "chapéu de G4" muda o conselho que dá (YClOq4GqA-4 [51:13]).
5. **Ele muda de régua sem marcar.** As faixas de fase, o custo de contratar errado, o limiar dos silos e a dose de pressão variam entre vídeos. A Parte 5 lista as datas.

**Linhas que parecem moldadas pelo que ele vende:**
- **G16 (aprender com quem já fez)** é a tese do G4 Club e da mentoria; ele liga "não há fórmula pronta" a "por isso a mentoria aplica o framework" (fT_mTCxYDLw [26:17]).
- **G12 (tecnologia antes de contratar, ferramenta na ponta)** vem quase toda de vídeos que terminam no pitch do G4 OS; as contas de economia raramente descontam o custo da plataforma, e o salto do G4 é atribuído à IA (GNwSBJg64sM [25:43]) ou ao sistema de gestão (cLAKUNtKvVk [00:35]) conforme o tema do vídeo. O contrapeso confiável é ele mesmo dizendo que IA em processo ruim não adianta (SWIml-z0V6k [01:10]).
- **G00 (fase)** é a mesma régua que segmenta os programas por faturamento e cargo. A pergunta é útil; a régua vem pronta para encaixar o cliente num produto.
- **G03 (planejamento anual)** aparece em vídeo que vende o Sprint (zy7R7orTlQs) e fecha com workbook grátis por DM.
- **G15 (gerar valor antes de capturar, tangibilizar)** é justificada sobretudo pelo funil de evento do G4 e dita sobre o Club em vídeo-vitrine do Club (fHxqy_EtoYk).

**Linhas menos contaminadas pelo que ele vende:** gargalo e causa raiz (G07), indicador pela ação (G05), incentivo (G11), caixa e custo (G14) e a versão mínima de cada coisa que ele dá quando alguém pergunta por empresa pequena (yvbSC4Byw1g, uma hora de mentoria respondendo profissional solo, é o vídeo mais próximo da escala de um negócio pequeno).

---

## Parte 2 — A ótica em uma página

Ele não trabalha com lista de dicas. A ordem aparece completa numa aula de 26 minutos (Kav8EBXyndA): objetivo, cliente, fase, tempo do dono, prioridade e ritmo, causa raiz descendo o funil, tecnologia contra contratação, piloto pequeno, verificar se o gargalo mudou de lugar. Aparece de novo nas respostas a alunos (yvbSC4Byw1g) e em pedaços em quase todo o resto.

**Passo 0 · Em que fase a frente está, e o que estou montando é do tamanho dela?** 0→1 acha o modelo; 1→10 escolhe o que deu certo e põe ordem; 10→100 é "mais do mesmo, melhor". Até 10 pessoas: três números e uma conversa curta. Progresso antes de ordem. (G00, 49 vídeos, a linha mais recorrente)

**Passo 1 · Aonde eu quero chegar, para quem, e o que fica de fora?** Objetivo que diz receita e caixa, desdobrado de trás para frente; quem é o cliente e o que ele vê como valor; e dizer não ao bom para ficar com o ótimo. (G03, G15, G02)

**Passo 2 · Onde está travando, e por quê?** Desenhar a cadeia, achar a etapa que recebe mais do que entrega, começar pela mais perto do dinheiro, e só agir depois da causa raiz. (G07)

**Passo 3 · Que entrada eu controlo, quem responde por ela, e com que ritmo confiro?** Ação → informação → dado; gerir o input, não o resultado; cada número com um dono; um encontro fixo que compara o combinado com o feito e gasta o tempo no desvio. (G05, G04, G06)

**Passo 4 · Quem faz: eu, outra pessoa, processo ou máquina, e qual é o menor teste?** Onde o meu tempo é insubstituível; o que é piano e o que é sinfonia; gente e processo antes de tecnologia, com a conta da alternativa; pilotar pequeno antes de espalhar. (G01, G10, G12, G13)

**Passo 5 · O caixa aguenta, e o incentivo empurra para o mesmo lado?** Lucro não é caixa; custo cresce sozinho; e antes de culpar a pessoa, ler o que ela ganha e perde fazendo do seu jeito. (G14, G11)

Depois desses seis, a pergunta específica cai numa das famílias da Parte 3. Três lentes de checagem fecham qualquer conselho: **o combinado foi dito, com o óbvio incluído?** (G17); **a pessoa e o sócio certos para esta fase?** (G08, G09, G18); **estou copiando a lógica ou a prática de quem é dez vezes maior?** (G16).

---

## Parte 3 — As linhas de raciocínio

Cada linha traz a pergunta que ele faz, o método, a conta quando houver, quando ele mesmo diz que não vale, a evidência e a versão mínima para uma frente de 1 a 5 pessoas. O número entre parênteses é a quantidade de vídeos distintos com raciocínio `[A]` na linha. A versão mínima é tradução deste arquivo a partir do que ele recomenda para empresa pequena; quando é leitura do sistema e não dele, está dito.

### A. Antes de tudo

#### G00 — Em que fase a frente está e quanto de gestão cabe nela (49 vídeos)
- **Pergunta:** a frente está no 0→1, no 1→10 ou no 10→100, e o que estou prestes a montar é do tamanho dela hoje ou do tamanho do G4?
- **Método:**
  1. Classificar pela tarefa da fase, não pelo setor. 0→1: testar até achar o modelo, todo mundo faz tudo, decisão centralizada e rápida. 1→10: escolher o que deu mais retorno, mergulhar e trazer gente para pôr ordem. 10→100: melhoria incremental que compõe (UQ_imBt31tI [47:36]). O problema de um empresário é "menos setorial e mais do momento" (oWRBta-3kNg [03:54]).
  2. Usar a régua de tamanho só como apoio: 0→1 até 10 pessoas, 1→10 até 50, 10→40 até 150, 40→70 até ~500, 70→100 acima (Kav8EBXyndA [08:46]). As faixas mudam entre vídeos; a de até 10 é a única estável.
  3. Trocar o papel do dono a cada subida: capitão que marca o gol, técnico, presidente que contrata o técnico; o que te fez bom numa etapa não te faz bom na próxima (L7x6qDUbXhs [41:12]).
  4. Progresso antes de ordem: provar que vende, depois arrumar; não organizar o que você nem sabe se vai continuar (BlbOocte-JY [50:06]; SWIml-z0V6k [05:35]).
  5. Dosar a gestão pela fase: até 10 pessoas, receita, custo e caixa, e uma reunião diária de três perguntas por pessoa (Kav8EBXyndA [09:55]); empresa pequena, objetivo de 3–5 anos e um Excel (cLAKUNtKvVk [22:38]).
  6. Separar maturidade do negócio de maturidade da gestão: dá para ter negócio de anos com gestão de mês 1 (hHMiL-5Cmmk [09:48]).
  7. Abrir medição e escrever processo só quando a fase pede: no começo do G4 "não tinha braço para medir" (CroK29CWljM [11:28]); na passagem 1→10, o que o fundador fazia implícito precisa ser escrito (oWRBta-3kNg [09:01]).
- **Conta:** tempo do dono por fase (K6); reunião diária (K7).
- **Quando não vale:** empresa pequena precisa ser centralizadora porque tem pouco recurso (NEPbY2JINZo [59:16]); mesmo pequena, a jornada do cliente tem que estar mapeada (Exa1FRoG3BU [06:01]). E há a frase que abre um vídeo de pitch: sistema de gestão "vale para qualquer tamanho" (cLAKUNtKvVk [00:03]), conciliada por ele no mesmo vídeo com o plano simples dos primeiros anos.
- **Evidência:** UQ_imBt31tI [47:36]; Kav8EBXyndA [08:46] [09:55]; cLAKUNtKvVk [22:38]; oWRBta-3kNg [03:54] [09:01]; BlbOocte-JY [50:06]; hHMiL-5Cmmk [09:48]; aQ52LzUi2Wo [04:42].
- **Versão mínima (1–5 pessoas):** quase toda frente de 1 a 5 pessoas está no 0→1; o padrão é três números e uma conversa curta, e qualquer estrutura além disso precisa dizer que problema de hoje ela resolve.

#### G03 — Objetivo de longo prazo como filtro, plano como hipótese (22 vídeos)
- **Pergunta:** onde quero estar em 1, 3 e 5 anos, o que isso exige no próximo mês, e esta decisão de hoje aproxima ou afasta?
- **Método:**
  1. Definir o objetivo dizendo receita e caixa, porque lucro não é caixa (Kav8EBXyndA [01:40] [04:58]).
  2. Desdobrar de trás para frente: 5 anos, 3, 1, 6 meses, 3 meses, próximo mês (yvbSC4Byw1g [08:06]). Do número saem os projetos (cLAKUNtKvVk [23:45]).
  3. Para a vida: imaginar-se aos 90 em saúde, família e dinheiro e voltar até hoje; o objetivo longo torna fácil abrir mão no curto (w5ycgxOURoY [18:38]).
  4. Norte fixo, caminho flexível: ajuste de 15–20 graus a cada passo; trocar de caminho pelo que está mais alinhado ao futuro, não ao presente (L7x6qDUbXhs [23:35]).
  5. Antes da decisão grande, projetar o dia a dia depois dela, o pior e o melhor caso; prazo real é o imaginado vezes 2 a 3 (eku1oE8mhJ4 [21:19]).
  6. Seguir o plano decidido a frio e ajustá-lo com quem sabe, não com a emoção do momento (bbsUT75-ZA8 [09:11]; C6--Iedz73g [09:20]). *Apoio só em triathlon.*
  7. Tratar o plano como hipótese: "o Excel aceita qualquer coisa"; o valor está em acompanhar e corrigir (cLAKUNtKvVk [25:22]).
- **Conta:** prazo × 2–3 (K28).
- **Quando não vale:** no 0→1 é quase só curto prazo (Vk0DxDFJu54 [26:45]); no começo, planos curtos e iteração por trimestre (cLAKUNtKvVk [05:33]); a dose de planejamento da empresa grande não vale para pequena e média (zy7R7orTlQs [03:22]).
- **Evidência:** Kav8EBXyndA [01:40]; yvbSC4Byw1g [08:06]; cLAKUNtKvVk [23:45] [25:22]; w5ycgxOURoY [18:38]; L7x6qDUbXhs [23:35]; eku1oE8mhJ4 [21:19].
- **Versão mínima (1–5 pessoas):** uma página por frente com o número de 12 meses (receita e caixa) e o que precisa acontecer no próximo mês para ele continuar possível, relida todo mês.

#### G18 — Sócios, chapéus e decidir sem toda a informação (16 vídeos)
- **Pergunta:** de que chapéu estou decidindo, o sócio sabe o que eu quero e eu sei o que ele quer, e estou esperando dado porque ele muda a decisão ou por medo?
- **Método:**
  1. Separar as salas: sócios dizem o que querem (crescimento, liquidez, controle, dividendo), conselho define direção e orçamento, executivo executa, família ao lado. Na empresa pequena o dono usa os quatro chapéus e mistura as pautas (9N3Gg822WgY [31:47]); o "conselho" pode ser só uma reunião separada (zlbupor8SKA [04:33]).
  2. Combinar as regras entre sócios enquanto está tudo bem, como pacto nupcial; brigar a portas fechadas e sair como unidade (9N3Gg822WgY [36:11]).
  3. No começo do ano, cada sócio diz o que quer de mais profundo, e a empresa ajuda cada um a chegar lá; isso explica as decisões do outro (UQ_imBt31tI [64:14]).
  4. Decidir sem ter toda a informação: muita busca de dado é medo de decidir; listar o pior e o melhor caso, planejar para o pior, ir se o pior é aceitável (FtiETVB1-Yc [55:46] [57:22]).
  5. Jornada que se sustenta: não se gosta de tudo, 10–20% do que se adora paga o resto (C6--Iedz73g [06:37]). *Apoio em vlog de Ironman.*
  6. Escrever acordo de sócios cedo (mesmo entre dois amigos) prevendo morte, separação, doença, porta de saída e critério de preço; sucessão é processo com o fundador ativo ("plano feito dentro do enterro é inventário") (-rZT4MfuOQs [13:51] [15:18]).
- **Quando não vale:** o framework das salas pesa mais quando a família cresce (9N3Gg822WgY [37:46]); não é decidir sem dado, é não usar dado como esconderijo (FtiETVB1-Yc [57:22]).
- **Evidência:** 9N3Gg822WgY [31:47] [36:11]; zlbupor8SKA [04:33]; UQ_imBt31tI [64:14]; FtiETVB1-Yc [55:46]; C6--Iedz73g [06:37]; -rZT4MfuOQs [12:27] [15:18].
- **Versão mínima (1–5 pessoas):** com sócio, uma conversa por ano sobre o que cada um quer da frente e quem decide o quê, escrita numa página.

#### G16 — Aprender com quem fez, copiar a lógica e não a prática (29 vídeos)
- **Pergunta:** por que isso funcionou lá, em que momento e tamanho, e por que funcionaria aqui e agora?
- **Método:**
  1. Ordem para olhar para fora: cliente, concorrente, empresa admirada, mesmo setor no exterior (0_blvaZpYfE [07:11]).
  2. Das admiradas, copiar a forma de pensar, não o produto; "tempo, contexto, maturidade" importam mais que a ideia (0_blvaZpYfE [04:24] [05:30]).
  3. Perguntar que jogo era aquele: commodity ganha por eficiência, premium por valor (EIlBAYJhnsM [28:14]).
  4. Diante de um conselho: descartar ~90%, adaptar 10–20%, e checar o incentivo e o momento de vida de quem aconselha (FtiETVB1-Yc [65:54]; YClOq4GqA-4 [50:04]).
  5. Ao chegar num lugar, entender por que as coisas são como são; quem está lá não é burro (9N3Gg822WgY [29:05]).
  6. Em terreno novo, você não sabe o que não sabe: briefing antes com quem já fez, debrief depois (RoX_YQvUVwo [04:31] [05:04]). *Caso é ciclismo amador.*
  7. Comparar-se consigo, não com o concorrente (C6--Iedz73g [08:46]). *Apoio em Ironman.*
- **Quando não vale:** conselho não é zero ou um, e só você paga a consequência (YClOq4GqA-4 [51:45]); o direcional de copiar mercado que já existe lá fora está certo, o erro é não adaptar (2mF7qGie5h8 [10:57]).
- **Evidência:** 0_blvaZpYfE [04:24] [07:11]; EIlBAYJhnsM [28:14]; FtiETVB1-Yc [65:54]; YClOq4GqA-4 [50:04]; 9N3Gg822WgY [29:05]; RoX_YQvUVwo [04:31].
- **Viés:** é a tese de venda do G4 Club e da mentoria (Parte 1).
- **Versão mínima (1–5 pessoas):** antes de importar uma prática, inclusive deste arquivo, escrever numa linha por que ela funcionou lá e o que é diferente aqui.

### B. Tempo e foco do dono

#### G01 — Onde vai o tempo do dono (36 vídeos)
- **Pergunta:** quanto do meu tempo está no operacional, no tático e no estratégico, isso é o certo para a fase, e o que estou fazendo é trabalho ou operacional que me poupa de pensar?
- **Método:**
  1. Tempo é o recurso mais escasso; a ordem de escassez é tempo, depois dinheiro, depois gente (peeUDMkFeYE [14:32]).
  2. Referência por fase: no começo 80–90% operacional; com 50 pessoas, ~50/40/10–15 (Kav8EBXyndA [13:07] [13:40]).
  3. Mapear a agenda que passou, slot a slot, no domingo, e planejar semana, quinzena e mês (yvbSC4Byw1g [09:46]).
  4. Se é prioridade, está na agenda; triagem importante × urgente; se a pessoa não insiste, não era importante, salvo cliente (NAEvI_0wOQ4 [19:07]; hD4R6NUL0wk [12:43]).
  5. Desconfiar da agenda cheia de operacional: a causa é preguiça de pensar, e refazer o plano dá sensação de trabalho com valor quase zero (4MrHla6jgb8 [36:13]).
  6. Ficar perto da ponta: só ensina quem faz; no dia crítico, rondar para desbloquear e decidir rápido (L7x6qDUbXhs [48:21]; WZrFxzc3p6Q [08:54]).
  7. Entrar "cirurgicamente" só onde o peso do dono decide (-zVYWoCwygg [13:46]); onde o time toca, ser mediador e não trazer a resposta (noQ1DXh97CE [01:45]).
  8. Saúde é insumo: sono, alimentação e treino; desequilíbrio escolhido por ciclo e combinado com a família, sem deixar uma área longe das outras (va7CPHUY9Ys [53:45]; uv1sHJTIFxA [55:22]). *Apoio em vlogs de triathlon.*
  9. Teste de estrutura: se você não consegue sair alguns dias sem compromisso insubstituível — ou sumir por 90 dias sem ninguém saber decidir, assinar ou demitir — a governança ainda é só você (pRp2hSPX4jI [04:32]; -rZT4MfuOQs [15:56]).
- **Conta:** tempo do dono por fase (K6).
- **Quando não vale:** no começo não há espaço para pensar, é agir (Kav8EBXyndA [13:07]); a filosofia de não responder não vale para cliente (hD4R6NUL0wk [12:43]). Tensão que ele não resolve: dono em toda reunião vira gargalo (L7x6qDUbXhs [41:46]) e dono ativo não larga a operação (L7x6qDUbXhs [48:21]).
- **Evidência:** Kav8EBXyndA [13:07]; yvbSC4Byw1g [09:46]; peeUDMkFeYE [14:32]; L7x6qDUbXhs [48:21]; -zVYWoCwygg [13:46]; noQ1DXh97CE [01:45]; uxX_3gILSaU [06:33]; -rZT4MfuOQs [15:56].
- **Versão mínima (1–5 pessoas):** uma vez por semana, olhar a agenda que passou e marcar o que só eu podia ter feito; o resto é candidato a corte, delegação ou automação.

#### G02 — Foco: dizer não ao bom para ficar com o ótimo (26 vídeos)
- **Pergunta:** isto muda o patamar, ou é só uma boa oportunidade que tira força do principal?
- **Método:**
  1. Recusar o ruim é fácil; o papel do líder é recusar o bom, que tenta porque é o que você gosta e faz fácil (yiRV1Oa2xWY [16:00]; eNxHtNvnKq0 [35:29]).
  2. Antes de abrir frente nova, perguntar se o principal já foi levado longe (4MrHla6jgb8 [46:02]).
  3. "Fazer tudo para todo mundo" é não fazer nada para ninguém (Kav8EBXyndA [04:24]).
  4. Divergir primeiro, depois matar o que não serve ao objetivo e tratar a decisão como verdade (cLAKUNtKvVk [06:37]).
  5. O óbvio bem feito, com disciplina, por muito tempo: inovação é melhorar o principal (eNxHtNvnKq0 [12:50]).
  6. Perguntar se há caminho mais simples, mais barato, compatível com o que eu já sei fazer; quem não é alpinista vai pela estrada (fpLgITtFVs0 [02:13]; kk4lPOY5eLE [18:55]).
- **Conta:** funil de iniciativas (K29).
- **Quando não vale:** no 0→1 se testa várias coisas (gReurHYmHF0 [23:03]); no começo, plantar sementes antes de matar (cLAKUNtKvVk [05:33]); quem dá certo tem dinheiro para testar sem perder o foco (4MrHla6jgb8 [45:28]). Ele defende organização ambidestra em empresa do porte da Ambev (gReurHYmHF0 [28:32]).
- **Evidência:** yiRV1Oa2xWY [16:00]; 4MrHla6jgb8 [46:02]; Kav8EBXyndA [04:24]; cLAKUNtKvVk [06:37]; eNxHtNvnKq0 [35:29]; fpLgITtFVs0 [02:13].
- **Versão mínima (1–5 pessoas):** listar as frentes ativas e dizer qual delas eu aceito ver parada este mês; se a resposta é "nenhuma", o foco ainda não foi escolhido.

#### G10 — Delegar: o quê, para quem e com quanta autonomia (20 vídeos)
- **Pergunta:** o que no meu trabalho não exige meu conhecimento específico, quem pode fazer, e quanto preciso acompanhar dado o nível dessa pessoa?
- **Método:**
  1. Aceitar que você faria melhor; se fizer tudo, vira o gargalo (yvbSC4Byw1g [10:50]).
  2. Separar "carregar o piano" (necessário, sem conhecimento específico) de "tocar a sinfonia" (yvbSC4Byw1g [11:54]); desmontar o "só eu sei" perguntando de onde veio o seu conhecimento (yvbSC4Byw1g [14:02]).
  3. Fatiar o problema do cliente: o júnior levanta o básico, o sênior entra no fim (SWIml-z0V6k [25:23]).
  4. Acompanhar pelo nível: júnior, microgerenciar o como; pleno, acompanhar; sênior, direcionar o quê com rotina; mesmo com sênior, não "delargar" (D26Poskbh9U [06:41]).
  5. Levar o problema, não a solução pronta, a quem executa (D26Poskbh9U [48:08]; hD4R6NUL0wk [45:44]).
  6. O que não é core vai para gente boa de fora; internalizar só com volume provado, e terceiro que não performa "despluga" (IlUcjdshlh8 [05:06]; fpLgITtFVs0 [06:54] [07:28]).
  7. Delegar a preparação só depois que o canal provou que fica (h4cVH3xy_iw [02:55]).
  8. Dizer quem aprova, decide, recomenda e é informado em cada decisão relevante (zlbupor8SKA [14:40]).
  9. Separar decisão irreversível de reversível: a reversível desce para a ponta com alçada em reais; valor pequeno mas irreversível continua subindo. Para achar o que delegar, anotar por 1–2 semanas quem pede decisão e por quê, e desenhar processo para o que se repete (MeUQ3reqcxc [20:57] [23:05] [23:37]).
- **Conta:** span de controle (K8).
- **Quando não vale:** júnior faz sentido se o dono tem tempo e a empresa não cresce rápido (hD4R6NUL0wk [26:59]); se a expectativa do cliente foi setada com a sua presença total, mudar antes (SWIml-z0V6k [29:14]); contratar pronto ou treinar depende do momento (yvbSC4Byw1g [14:02]).
- **Evidência:** yvbSC4Byw1g [10:50] [11:54]; SWIml-z0V6k [25:23]; D26Poskbh9U [06:41]; hD4R6NUL0wk [45:44]; fpLgITtFVs0 [06:54]; IlUcjdshlh8 [05:06]; MeUQ3reqcxc [23:37] [24:10].
- **Versão mínima (1–5 pessoas):** para cada freela ou automação, escrever o que é piano e o que é sinfonia, e como confiro a entrega sem refazer.

### C. Meta, indicador e acompanhamento

#### G04 — Meta: quem põe, quão longe, com que dono (17 vídeos)
- **Pergunta:** a meta está longe o bastante para mudar o comportamento e perto o bastante para alguém começar, e quem a pôs ganha com ela baixa?
- **Método:**
  1. Calibrar: muito longe ninguém começa, muito perto ninguém se empenha (bbsUT75-ZA8 [22:19]; C6--Iedz73g [02:50]). *Apoio em Ironman.*
  2. Regra do G4: meta 20% acima do que o Excel dá; 70–80% você sabe como chegar (KgQHoiC4ADA [57:13]).
  3. Quebrar em degraus intermediários e desdobrar de trás para frente (9nhKXbmulTA [02:13]).
  4. Quem é bonificado pela meta tende à meta frouxa, não por maldade; a meta é do dono (9nhKXbmulTA [01:40]; qq6eQzW_IHA [05:24]).
  5. Cada número tem um CPF dono, com meta, métrica e alavanca (CroK29CWljM [06:40]; Exa1FRoG3BU [01:42]).
  6. Meta batida no último segundo é sinal de fundamento fraco: não se baixa a meta, se corrige funil e método (CroK29CWljM [01:08]).
  7. Subir a carga por degraus que a estrutura aguenta (r3l7-59tVYk [51:06]). *Apoio só em triathlon.*
- **Conta:** meta acima do Excel (K17); faixas de meta corporativa (K25).
- **Quando não vale:** empresa menor não terá dono para cada linha (qq6eQzW_IHA [22:16]); não sair do zero para o maior objetivo (bbsUT75-ZA8 [26:39]); se o executivo é sócio relevante, o incentivo muda (9nhKXbmulTA [01:40]).
- **Evidência:** KgQHoiC4ADA [57:13]; 9nhKXbmulTA [01:40] [02:13]; qq6eQzW_IHA [05:24]; CroK29CWljM [01:08] [06:40]; bbsUT75-ZA8 [22:19].
- **Versão mínima (1–5 pessoas):** sozinho, você é dono e executor da meta, e o mecanismo do passo 4 prevê que a régua desce. *Leitura do sistema, não dele:* escrever o número antes do mês e mostrar a alguém de fora.

#### G05 — Indicador começando pela ação, resultado gerido pelo input (24 vídeos)
- **Pergunta:** que ação eu quero tomar, que informação me diria onde agir, e que entrada controlável todo dia produz o resultado?
- **Método:**
  1. Ler a cadeia ao contrário: ação, depois informação, depois dado; se o dado não existe, padronizar de agora em diante (itkeX4hWjcg [17:04]; zAWli18RINQ [19:21]).
  2. Número agregado só diz que há problema; abrir uma vez para achar onde, de novo para achar a causa (fpLgITtFVs0 [11:47]).
  3. Receita, margem e caixa são output; achar o input que dá para trabalhar todo dia, como o déficit de calorias e não os quilos (mKwzm7R6_fg [07:09] [12:37]).
  4. Poucas métricas olhadas todo dia; o resto fica guardado para diagnosticar (ECfCYCTaxBU [56:56]); ao lado de cada meta de volume, uma de qualidade (4MrHla6jgb8 [26:43]).
  5. Bom indicador é simples: quem vê o dado já sabe a ação (KsiAf3wyrbg [28:07]). Ao ler um desvio, separar volume de preço (IlUcjdshlh8 [19:21]).
  6. Granularizar só ao bater no teto: "a média é a mãe da merda" (huGyclCxiiU [08:01]).
  7. A informação cai no canal onde quem decide já está (aPZJA56SyUM [04:58]).
  8. Depois de cada rodada, previsto contra feito e a lista de ajustes (uGP3_ChAgPo [15:16]). *Apoio só em triathlon.*
- **Conta:** decomposição da receita (K16).
- **Quando não vale:** no começo não faz sentido abrir tanto (CroK29CWljM [11:28]); em educação, o boca a boca é pouco mensurável (FtiETVB1-Yc [13:08]); com experiência a intuição melhora (Vk0DxDFJu54 [21:44]). Tensão: "se mede, gerencia" (YvDneR_w7YU [62:14]) contra "muita busca de dado é medo de decidir" (FtiETVB1-Yc [57:22]).
- **Evidência:** itkeX4hWjcg [17:04]; zAWli18RINQ [19:21]; fpLgITtFVs0 [11:47]; mKwzm7R6_fg [12:37]; ECfCYCTaxBU [56:56]; huGyclCxiiU [08:01]; 2PtpItGzvdQ [14:47] [15:52].
- **Versão mínima (1–5 pessoas):** um input por frente que eu controlo e consigo marcar como feito ou não feito toda semana; métrica que não muda nenhuma decisão sai.

#### G06 — Acompanhamento com ritmo e cobrança pelo desvio (20 vídeos)
- **Pergunta:** existe um encontro fixo, com dono, que compara o combinado com o feito, e ele gasta o tempo no que está fora?
- **Método:**
  1. Execução tem três elementos: prioridade clara, indicadores que saem dela, reuniões com ritmo (Kav8EBXyndA [14:46]).
  2. Fórum com data fixa, faça chuva ou sol, e um dono que puxa (hCOp_oYAo-M [31:15]; jyrtcf1yEbM [21:10]).
  3. O combinado da última vez é feito ou não feito; se não ia fazer, não prometa (mKwzm7R6_fg [03:18]).
  4. O que está verde não se discute; o tempo vai para os piores desvios, e expor o problema é sobre o negócio, não sobre a pessoa (mKwzm7R6_fg [14:47]; hCOp_oYAo-M [05:25]). Não cobrar é tratar adulto como criança (jyrtcf1yEbM [14:06]).
  5. A cadência aperta perto do prazo: semanal, depois quase diária a três semanas (-zVYWoCwygg [02:26]); em momento crítico, reunião diária só com quem está ligado à meta (Kav8EBXyndA [18:41]).
  6. Pressão tem curva em sino: aumenta o resultado até um ponto, depois vira tensão; bater a meta e liberar o time (NJAzPz3oMsg [10:28]; 9nhKXbmulTA [11:31]). A periodização vem do treino (C6--Iedz73g [13:41]). *Apoio parcial em triathlon.*
  7. Compromisso externo segura a execução quando a vontade some: aposta pública, grupo, gente esperando (uGP3_ChAgPo [02:51]). *Apoio só em esporte.*
  8. Subir a pressão revela o gargalo: caixa d'água numa casa velha (L1e8mX45UdE [37:48]).
  9. Quórum: fica na sala quem é dono do fato ou ajuda a achar a causa; quem não absorve nem contribui sai, inclusive o dono (uxX_3gILSaU [05:27] [06:01]).
  10. Ler o desvio como filme, não como foto: três meses seguidos do mesmo comportamento já é tendência e pede FCA (uxX_3gILSaU [16:53] [17:25]). *Voz a confirmar: pela legenda, pode ser do Heitor.*
- **Quando não vale:** com 10 pessoas não faz sentido esse volume de reunião (hCOp_oYAo-M [20:28]); cobrança não é humilhação (jyrtcf1yEbM [14:38]); acima do pico, burnout (itkeX4hWjcg [40:50]).
- **Evidência:** Kav8EBXyndA [14:46]; hCOp_oYAo-M [05:25] [31:15]; mKwzm7R6_fg [03:18]; -zVYWoCwygg [02:26]; NJAzPz3oMsg [10:28]; jyrtcf1yEbM [14:06]; uxX_3gILSaU [01:07] [03:47].
- **Versão mínima (1–5 pessoas):** um horário fixo de 15 minutos por semana, por frente, que abre com "feito ou não feito" do que foi combinado e só discute o que está atrasado.

#### G07 — Gargalo e causa raiz (29 vídeos)
- **Pergunta:** qual etapa recebe mais do que entrega, por quê, e o meu esforço está nela ou na etapa de que eu gosto?
- **Método:**
  1. Ver a operação como etapas em série: a saída é a da etapa mais lenta, e investir fora dela não aumenta nada (muhbnJVFpGc [02:15] [02:49]).
  2. Percorrer de trás para frente comparando entrada e saída de cada etapa (fpLgITtFVs0 [03:17]). Em escritório o gargalo está na passagem de bastão e não se vê sem registro (fpLgITtFVs0 [08:32]).
  3. Começar perto da venda: tudo que chega lá já custou caro, e ninguém mexeu ali (zj39jVThSmE [07:13]; Exa1FRoG3BU [20:12]).
  4. Fato, causa, ação: meta menos realizado, medido direito; causa raiz exata; 3 a 5 ações; testar; verificar se resolveu (hCOp_oYAo-M [03:16] [04:19]; mKwzm7R6_fg [01:40]).
  5. Pôr as melhores pessoas na causa raiz; resolvido, o gargalo muda de lugar (fpLgITtFVs0 [04:56]; Kav8EBXyndA [25:11]).
  6. Quando a venda não sai, olhar oferta, preço e funil antes do vendedor ou da mídia (PsOyeyVHlXk [22:06]; VNNJ3YRyQ2c [09:49]).
  7. Separar gargalo de capacidade de gargalo de demanda (WGdejlWQA2M [10:28]); contratar conforme o gargalo: sobra demanda, operações; precisa crescer, vendas (oWRBta-3kNg [32:41]).
  8. Realocar o recurso escasso: economia não vai para o bolso, sai de onde rende pouco para onde rende mais (huGyclCxiiU [02:11]).
  9. Retorno decrescente: 0 a 80% sai rápido, cada ponto acima custa o mesmo esforço (huGyclCxiiU [12:47]).
- **Conta:** teoria das restrições (K4); linha de montagem (K5); FCA (K15); curva de maturidade (K30).
- **Quando não vale:** no escritório é mais difícil de ver e às vezes não há CRM (fpLgITtFVs0 [09:04]); no 0→1, otimizações fora do marketing costumam render mais (VNNJ3YRyQ2c [06:31]); para vantagem competitiva, quem passa de 90% mantém a vantagem (huGyclCxiiU [15:28]).
- **Evidência:** muhbnJVFpGc [02:15]; fpLgITtFVs0 [03:17] [04:56]; hCOp_oYAo-M [03:16]; Kav8EBXyndA [25:11]; Exa1FRoG3BU [20:12]; WGdejlWQA2M [10:28]; MeUQ3reqcxc [32:57] [33:29]; Kt-XZR66F8M [02:42] [33:21].
- **Versão mínima (1–5 pessoas):** desenhar a frente em 4 ou 5 caixas (demanda, conversão, entrega, recebimento), pôr um número em cada uma e marcar onde entra mais do que sai.

### D. Gente

#### G08 — Pessoa certa para a fase (24 vídeos)
- **Pergunta:** qual é o superpoder dessa pessoa, que fraqueza vem junto, ela leva a frente à próxima divisão, e quanto me custa errar?
- **Método:**
  1. Todo superpoder traz uma kriptonita; admirar pelo forte, levar o fraco só até a média e cobrir com outra pessoa (UQ_imBt31tI [56:30]; PDW_fYLRDEg [28:12]).
  2. Checar se os papéis de empurrador, vendedor, organizador e pensador estão cobertos; no começo o fundador acumula (-CC9ROT0SoQ [46:03]).
  3. No 1→10 não há dinheiro para o topo: contratar quem leva à divisão seguinte (PDW_fYLRDEg [26:33]). Sênior é quem já passou pela fase que você vai passar, não o mais velho (oWRBta-3kNg [31:05]).
  4. No começo de crescimento rápido, pleno ou sênior antes de júnior, que parece mais braço mas come o tempo do dono (hD4R6NUL0wk [26:27]).
  5. Fazer a conta do erro (recrutar, rampa, decidir demitir) e reduzir a chance: funil maior, referência, contratar parecido com quem performa (AzE6jGUqmcc [17:11]; NEPbY2JINZo [14:39]).
  6. Testar o encaixe antes de casar; quem não dá para trazer agora vira mentor pago de 1–2 horas por mês (_qjGH6oIfrs [36:25]; Tj5jBBA2g20 [62:47]).
  7. Quem não acompanha a nova fase: ajudar a pessoa a ver se quer pagar o preço e conduzir a saída sem rancor (PDW_fYLRDEg [41:54]).
  8. Não contratar quem você não pode demitir (KsiAf3wyrbg [21:39]).
- **Conta:** custo da contratação errada (K2).
- **Quando não vale:** no 0→1 não há dinheiro nem para headhunter (AzE6jGUqmcc [22:38]); júnior faz sentido se o dono tem tempo (hD4R6NUL0wk [26:59]); binômio só funciona se a pessoa tem autoconhecimento (_qjGH6oIfrs [29:45]).
- **Evidência:** UQ_imBt31tI [56:30]; PDW_fYLRDEg [26:33] [41:54]; hD4R6NUL0wk [26:27]; AzE6jGUqmcc [17:11]; _qjGH6oIfrs [36:25]; oWRBta-3kNg [31:05]; MeUQ3reqcxc [36:09]; bbKf1U5z6uM [06:43] [08:03].
- **Versão mínima (1–5 pessoas):** freela novo faz um trabalho pequeno e pago antes do evento ou do cliente grande, e alguém que já trabalhou com ele é ouvido antes.

#### G09 — Quem entrega e quem não entrega (18 vídeos)
- **Pergunta:** o problema é a pessoa, o líder dela ou a cadeira, ela já sabia que estava mal, e o que eu estou tolerando ensina o quê?
- **Método:**
  1. Cruzar cultura e performance: baixa e baixa sai; alta e alta ganha desafio (Vk0DxDFJu54 [24:34]; SWIml-z0V6k [20:24]).
  2. Cultura alta e performance baixa: geralmente líder ruim ou área errada; checar antes de desligar (yvbSC4Byw1g [17:15]).
  3. Performance alta e cultura baixa ("cachorro louco"): feedback imediato; sem melhora em 3–6 meses, sai, e o time sabe por quê (yvbSC4Byw1g [19:23]).
  4. Demissão não pode ser surpresa; se for, o líder errou (XNzDryoZz78 [36:20]).
  5. Desempenho é estado, não rótulo: "é bom ou está bom?"; o ranking recente decide quem recebe o melhor lead (CroK29CWljM [10:24]).
  6. Combinar o jogo da cobrança na contratação (NJAzPz3oMsg [09:55]).
  7. Cultura é mais quem você promove e demite do que quem mantém; existe com ou sem intenção (Tj5jBBA2g20 [47:54]; peeUDMkFeYE [04:49]).
  8. Reter: entender o que cada um valoriza antes de oferecer dinheiro; favor que custa pouco à empresa vale muito para quem entrega, e só para quem entrega (SWIml-z0V6k [18:46]; yvbSC4Byw1g [40:16]).
  9. O padrão de cada função é a pior pessoa que você aceita manter ("base de nivelamento"): o mediano trava mais que o péssimo porque cansa a alta performance; usar o contrato de experiência (45 + 45 dias, checando nos dias 40 e 80) como filtro real e o teste "recontrataria hoje?" para reduzir a zero o tempo entre saber e agir (bbKf1U5z6uM [02:42] [06:43] [08:41] [11:25]).
- **Quando não vale:** algumas faltas não esperam 3–6 meses (yvbSC4Byw1g [19:23]); estilos de liderança diferentes funcionam se forem consistentes (XNzDryoZz78 [38:32]); comportamento inato é muito difícil de mudar (peeUDMkFeYE [08:40]).
- **Evidência:** Vk0DxDFJu54 [24:34]; yvbSC4Byw1g [17:15] [19:23]; XNzDryoZz78 [36:20]; CroK29CWljM [10:24]; Tj5jBBA2g20 [47:54]; SWIml-z0V6k [18:46]; aQ52LzUi2Wo [04:00]; bbKf1U5z6uM [02:42] [04:42] [08:41].
- **Versão mínima (1–5 pessoas):** com freela e voluntário não há folha nem bônus; sobra dizer cedo o que não serviu, combinar antes do próximo, e não chamar de novo quem jogou fora do combinado.

#### G11 — Incentivo e ótimo global (27 vídeos)
- **Pergunta:** que comportamento o arranjo atual está comprando, e ele joga a favor do todo ou de um pedaço?
- **Método:**
  1. "Me diga o incentivo e eu te digo o resultado": ler o peso de cada meta como sinal do que importa (HCvt5LbzDfs [05:28]).
  2. Mapear quem paga, quem usa e quem ganha por volume (h-JrmhH6ONs [08:56]); o franqueador ganha taxa mesmo com negócio ruim e tende a "socar" franquia (EIlBAYJhnsM [19:23]).
  3. Procurar meta de uma área que derruba outra e pôr qualidade ao lado do volume; ordem é empresa, área, pessoa (4MrHla6jgb8 [26:09]).
  4. Não pagar ao indivíduo o ganho que veio da ferramenta da empresa (Jna4zCIjVVM [03:56]).
  5. Checar quem gasta o dinheiro de quem, e para quem (jyrtcf1yEbM [17:22]).
  6. Checar se a remuneração atrelada ao volume da linha antiga bloqueia o novo (1SfQauluDgo [20:53]).
  7. Alinhamento vale mais que talento solto: um remador contra deixa o barco mais lento que dois alinhados; dar a cada um o contexto do todo (peeUDMkFeYE [12:53] [15:37]).
  8. Incentivo errado é culpa de quem desenhou, o fundador (4MrHla6jgb8 [28:55]).
- **Conta:** martelo pneumático (K20); custo do vendedor sobre a meta (K21); variável e acelerador (K22); barco (K24).
- **Quando não vale:** abaixo de ~50 pessoas o alinhamento é natural (Tj5jBBA2g20 [18:33]); comissão pura funciona em muita empresa (Jna4zCIjVVM [02:16]); alinhar 10 pessoas não é alinhar 550 (peeUDMkFeYE [14:00]).
- **Evidência:** HCvt5LbzDfs [05:28]; Jna4zCIjVVM [03:56]; jyrtcf1yEbM [17:22]; 4MrHla6jgb8 [26:09] [28:55]; EIlBAYJhnsM [19:23]; peeUDMkFeYE [12:53]; 2PtpItGzvdQ [06:36] [07:42]; aQ52LzUi2Wo [19:44]; 7QV5LPufWFM [12:35].
- **Versão mínima (1–5 pessoas):** antes de cobrar alguém, escrever o que essa pessoa ganha e o que perde fazendo do meu jeito; vale para freela, voluntário, parceiro e para mim mesmo.

#### G17 — Alinhar expectativa antes de começar (11 vídeos)
- **Pergunta:** quem precisa saber, antes, o que vai custar, o que vai entregar e como vai ser cobrado, e o óbvio para mim foi dito?
- **Método:**
  1. Quem emite garante que o outro entendeu, usando mais de um formato (I1Y6spiHGq0 [46:20]).
  2. Prometer menos e entregar mais: promessa vira cobrança, surpresa vira lealdade (UAfbMj16MVQ [04:21]).
  3. Antes de um projeto pesado, negociar com quem vai pagar o custo, com a pergunta "você topa?", e alternar quem paga quando o conflito é inevitável (bbsUT75-ZA8 [23:24] [24:29]). *O caso é a temporada de Ironman.*
  4. Na contratação, dizer como será a cobrança (NJAzPz3oMsg [09:55]).
  5. Ao trazer alguém, contar ao time por que a vaga existe (AzE6jGUqmcc [36:15]); quando um escopo muda de mãos, dizer que é sinal de crescimento e pedir que a liderança repita (BlbOocte-JY [41:43]).
  6. Quando a espera não pode ser eliminada, gerenciar a percepção (aGDLyY8KZeE [08:58]).
- **Quando não vale:** fila com muita gente não se evita, só se administra (aGDLyY8KZeE [08:58]).
- **Evidência:** I1Y6spiHGq0 [46:20]; UAfbMj16MVQ [04:21]; bbsUT75-ZA8 [23:24]; NJAzPz3oMsg [09:55]; AzE6jGUqmcc [36:15]; BlbOocte-JY [41:43].
- **Versão mínima (1–5 pessoas):** todo combinado com freela, voluntário ou cliente vai por escrito, e inclui o que parece óbvio: prazo, formato da entrega, quem confere e o que acontece se atrasar.

### E. Processo e tecnologia

#### G12 — Pessoas, processo, tecnologia, e a conta da alternativa (32 vídeos)
- **Pergunta:** o processo existe e é bom antes de eu automatizar, e quanto custaria resolver isso contratando contra pôr ferramenta?
- **Método:**
  1. Ordem fixa: gente boa, processo bom, depois tecnologia; "merda entra, merda sai" (SWIml-z0V6k [05:00]; 8S0QHkpi_H8 [05:34]).
  2. Desenhar o processo entrevistando quem faz e pôr número em cada etapa, porque a memória mente (yvbSC4Byw1g [46:52]).
  3. Tecnologia nos 20% de processos que tomam 80% do trabalho; não automatizar o 1% (yvbSC4Byw1g [46:21] [50:06]).
  4. Montar as duas saídas com conta: medir o tempo da tarefa, converter horas em pessoas e reais, comparar com a ferramenta (Kav8EBXyndA [24:07]; iVJAjGWEzP8 [25:21]).
  5. Parar no "suficiente pelos olhos do cliente": às vezes uma semana resolve 90% (8S0QHkpi_H8 [26:05]).
  6. Para toda tecnologia nova, testar para dentro (eficiência) e para fora (aquisição) (5cG0gLGW3Vg [01:38]).
  7. Ferramenta na mão de quem está na ponta e conhece a dor, com guard rails criados pelo líder (_voDD17RmuM [05:23]; z5MfqDuamVE [20:19]).
  8. O tempo liberado é realocado, não demitido (hyVNGorpJeA [26:54]).
  9. Segurança proporcional à exposição: o que vai para fora ou toca o core recebe revisão funda (z5MfqDuamVE [05:35]).
- **Conta:** pré-vendas (K9); horas em gente (K10); Pareto da automação (K11); corrigir antes de multiplicar (K12).
- **Quando não vale:** IA em processo ruim não adianta (SWIml-z0V6k [01:10]); fazer você mesmo, comprar ou contratar implementação depende de momento, dinheiro e tempo (yvbSC4Byw1g [37:34]); ferramenta de automação simples serve para baixo volume, escala pede API oficial (5cG0gLGW3Vg [12:28]); nem toda empresa tem time de tecnologia por trás (z5MfqDuamVE [14:16]).
- **Evidência:** SWIml-z0V6k [05:00]; yvbSC4Byw1g [46:21] [50:06]; Kav8EBXyndA [24:07]; iVJAjGWEzP8 [25:21]; 8S0QHkpi_H8 [26:05]; 5cG0gLGW3Vg [01:38].
- **Viés:** a maior parte da evidência vem da série que vende o G4 OS (Parte 1).
- **Versão mínima (1–5 pessoas):** antes de automatizar, contar quantas vezes por mês aquilo roda e ter feito na mão o bastante para saber que é o processo certo.

#### G13 — Pilotar pequeno, errar barato, expandir depois (18 vídeos)
- **Pergunta:** qual é o menor teste que prova que isso funciona antes de eu montar estrutura para o tamanho maior?
- **Método:**
  1. Pilotar com 2 pessoas, iterar, ir para 3–6, depois para todos (Kav8EBXyndA [24:39]).
  2. Corrigir nas partes antes de multiplicar (iVJAjGWEzP8 [18:19]).
  3. Validar em escada: o sucesso de cada degrau autoriza o próximo, como evento de 400–500 pessoas, depois 4 mil, depois 10 mil (-zVYWoCwygg [09:26]).
  4. Testar canal ou tendência cedo e barato, escalar enquanto dura a assimetria, saber que a janela fecha (I1Y6spiHGq0 [25:54]).
  5. Testar num recorte, não na base inteira (gReurHYmHF0 [27:29]).
  6. No começo, plantar muitas sementes e iterar por trimestre; quando a rota aparece, matar as que não vingam (cLAKUNtKvVk [05:33]).
  7. Tratar tendência como experimento com métrica, não como certeza (1SfQauluDgo [22:30]); largar o que não tem "suco" (uqCh5BUwDl4 [55:25]).
  8. Na primeira vez, o objetivo é terminar com segurança, não performance (RoX_YQvUVwo [08:53]). *Apoio em ciclismo amador.*
- **Conta:** teste de canal (K26).
- **Quando não vale:** se algo grande deu certo de primeira, desconfie (AIgSty23sY0 [20:44]); dinheiro de menos não deixa testar, dinheiro demais faz jogar dinheiro no problema (EIlBAYJhnsM [14:31]).
- **Evidência:** Kav8EBXyndA [24:39]; iVJAjGWEzP8 [18:19]; -zVYWoCwygg [09:26]; I1Y6spiHGq0 [25:54]; cLAKUNtKvVk [05:33]; gReurHYmHF0 [27:29].
- **Versão mínima (1–5 pessoas):** toda mudança roda uma vez, num evento, num aluno ou num cliente, com o número que conta como sucesso escrito antes.

### F. Dinheiro

#### G14 — Caixa, custo e risco (27 vídeos)
- **Pergunta:** quanto sobra no caixa, a operação gera caixa sozinha, e quão perto do limite eu estou?
- **Método:**
  1. Faturamento é métrica de vaidade; valem caixa e lucro, e o objetivo diz os dois (6XhB-6BIE3s [02:49]; Kav8EBXyndA [04:58]).
  2. Dá para vender bem em lucro e mal em caixa: quem paga fornecedor antes de receber quebra crescendo (XNzDryoZz78 [51:36]; YvDneR_w7YU [13:26]).
  3. Com margem baixa, economizar é mais fácil que vender o volume equivalente (aVtQdP7kiR8 [11:41]; jyrtcf1yEbM [21:10]).
  4. Custo é como unha: cresce sozinho; fórum recorrente com dono por pacote e limite por ferramenta (jyrtcf1yEbM [01:07] [11:24]).
  5. Não fazer economia burra: comparar o custo do item por cliente com o valor que o cliente vê nele (jyrtcf1yEbM [22:15] [23:54]).
  6. Antecedência reduz custo e vira poder de barganha (jyrtcf1yEbM [13:35]).
  7. Teste de recuperabilidade: se o crédito novo sumisse amanhã, a operação paga fornecedor, equipe e dívida? Cada expansão devolve mais caixa do que consome? (nWv8osSsuY0 [13:12] [14:50]).
  8. Captar só com uso claro do dinheiro; "no bolso só cabe ego ou dinheiro"; fazer a conta do payback (vCjFXJ44Y50 [33:13]).
  9. Perguntar quanto erro de gestão o negócio aguenta: margem curta e entrada fácil exigem o dono em cima (L7x6qDUbXhs [60:25]).
  10. Olhar o caixa todo dia; diante de desembolso grande, contas a pagar do maior para o menor (YvDneR_w7YU [35:23]).
  11. Crescer em valor, não em volume: receita e última linha, não número de clientes (SWIml-z0V6k [23:09]).
- **Conta:** payback do CAC (K1); economizar × vender (K3); compra centralizada (K18); custo × valor percebido (K19); turmas e estoque (K13, K14).
- **Quando não vale:** queimar caixa vale para um número muito pequeno de empresas (NJAzPz3oMsg [11:33]); crescer com crédito não é problema em si, o alerta é expansão que nunca se paga (nWv8osSsuY0 [13:12]); o peso do controle depende da margem e do posicionamento (jyrtcf1yEbM [21:43]). Ele mesmo só olha a posição diária e não faria a projeção de caixa de 3 anos que o convidado prega (aVtQdP7kiR8 [35:13]).
- **Evidência:** 6XhB-6BIE3s [02:49]; XNzDryoZz78 [51:36]; aVtQdP7kiR8 [11:41]; jyrtcf1yEbM [01:07] [22:15]; nWv8osSsuY0 [14:50]; vCjFXJ44Y50 [33:13]; TvB1aT2AXx8 [08:48] [16:30].
- **Versão mínima (1–5 pessoas):** um olhar semanal no caixa de cada frente e uma lista de custos recorrentes (assinaturas, ferramentas, APIs) com data de revisão.

### G. Cliente

Fronteira: boa parte desta família é comercial e já está no `/conselheiro-comercial`. Aqui fica o que decide como a operação se organiza em volta do cliente.

#### G15 — Quem é o cliente e onde ele vê valor (47 vídeos)
- **Pergunta:** quem é e quem não é meu cliente, o que ele vê como valor a ponto de pagar mais, e a minha capacidade está casada com isso?
- **Método:**
  1. Perguntar quem é realmente o cliente, a dor, a dúvida e o desejo; saber quem você não quer servir é parte do resultado (0_blvaZpYfE [01:38]; 6XhB-6BIE3s [01:45]).
  2. Listar tipos de valor (preço, prazo, customização, velocidade), cruzar com o que a empresa faz bem e escolher a quem servir (Kav8EBXyndA [03:16]).
  3. Ouvir direto, no ambiente do cliente: no 0→1, 30–40 conversas em B2B e 100–300 em B2C (hD4R6NUL0wk [03:56]).
  4. Gerar valor antes de capturar, e medir a captura em margem de contribuição (NJAzPz3oMsg [13:47]).
  5. Estratificar a base: achar os melhores clientes, por que ficam, e buscar mais gente parecida (yvbSC4Byw1g [26:29]; gReurHYmHF0 [18:35]).
  6. O cliente precisa tangibilizar o valor: registrar o objetivo dele na entrada e mostrar o progresso; "não basta ser bom, precisa parecer bom" (fHxqy_EtoYk [10:27]; yvbSC4Byw1g [30:26]).
  7. Capacidade perecível: vaga vazia é margem perdida; condensar turmas em vez de rodar meia lotação; sobra não se resolve derrubando preço (yvbSC4Byw1g [51:12]; muhbnJVFpGc [08:13]; FrpKk5o8mC0 [14:09]).
  8. Preço como regulador: agenda cheia, sobe o preço da hora; a melhor forma de demitir cliente que só quer preço é subir o preço (SWIml-z0V6k [23:41]; Kav8EBXyndA [05:29]).
  9. Política comercial é regra, não favor de fim de mês; condição de última hora é ocasional e com piso (FrpKk5o8mC0 [16:17]; yvbSC4Byw1g [52:16]).
  10. Perguntar que jogo é: margem curta pede eficiência e o dono perto da compra; premium pede valor e experiência (ECfCYCTaxBU [45:47]).
  11. Achar o ativo e criar produto novo para quem já está dentro (YClOq4GqA-4 [61:00]); patrocinador quer a audiência, então ativar vale mais que a cota (Su3NNL02zKA [18:31]).
  12. Diante de concorrente mais barato, descobrir de onde vem a diferença (forma de produzir, tecnologia, condição temporária, escolha de margem) antes de responder com desconto; desconto sem diagnóstico consome caixa e deixa o problema intacto (TvB1aT2AXx8 [15:24]).
  13. Antes de expandir capacidade em cenário incerto, segmentar a base por quem paga e por que compra, estimar quem corta primeiro e garantir a retenção dos atuais (MeUQ3reqcxc [31:18] [32:23]).
- **Conta:** desconto à vista pelo juro (K27); valor por tipo de lead (K23).
- **Quando não vale:** "gerar mais valor" depende do que aquele cliente vê como valor (9nhKXbmulTA [03:50]); amostra de data promocional não serve para varejo em que o cliente busca preço (hBeZrz8D3cA [06:10]); venda relacional não escala (oWRBta-3kNg [15:16]).
- **Evidência:** Kav8EBXyndA [03:16]; 0_blvaZpYfE [01:38]; hD4R6NUL0wk [03:56]; NJAzPz3oMsg [13:47]; yvbSC4Byw1g [26:29] [51:12]; fHxqy_EtoYk [10:27]; Kt-XZR66F8M [21:16] [23:20]; 7QV5LPufWFM [04:12].
- **Versão mínima (1–5 pessoas):** ter conversado com cinco clientes no último trimestre e saber dizer, em uma frase, por que os melhores ficam.

---

## Parte 4 — As contas

Fórmulas que ele usa, com o exemplo que ele dá. ✓ marca as que têm todos os números para um script reproduzir. Contas de convidado (funil de inside sales do Heitor, bônus de faixa da Mari, saving de mensageria) ficam de fora porque não são `[A]`. Onde a conta dele não fecha, está dito; o número dele não foi corrigido.

| # | Conta | Fórmula | Exemplo dele | Fonte | ✓ |
|---|---|---|---|---|---|
| K1 | Payback do CAC | CAC ÷ (ticket mensal × margem bruta) | R$2.000 ÷ R$200 = 10 meses de receita; com margem de ~85%, ele diz ~12–13 meses (a conta dá 11,8) | vCjFXJ44Y50 [33:13] | ✓ |
| K2 | Custo da contratação errada | recrutar + rampa + decidir demitir | 1–3 meses + rampa + 6 meses a 1 ano ≈ 1 ano (AzE6jGUqmcc [17:11]); outra versão: 2–3 meses para perceber + 1–2 para desligar e reabrir = "6–9 meses" (a soma dá 3–5) | _qjGH6oIfrs [22:02] | |
| K3 | Economizar × vender | lucro = vendas × margem; corte de custo equivalente = venda ÷ margem | margem 10%: R$100 de lucro pede R$1.000 de venda; economizar R$100 costuma ser mais fácil | jyrtcf1yEbM [21:10]; aVtQdP7kiR8 [11:41] | ✓ |
| K4 | Teoria das restrições | saída = mín(capacidade de cada etapa) | máquinas 100 / 50 / 100 → saída 50; levar B a 100 dobra a saída | muhbnJVFpGc [02:15] | ✓ |
| K5 | Linha de montagem | gargalo = etapa com entrada > saída | capacidade 10 carros/dia, saída 7; resolve, sobe para 8, 9, 10; próxima meta 12, 14 | fpLgITtFVs0 [03:51] | ✓ |
| K6 | Tempo do dono por fase | % operacional / tático / estratégico | 0→1: 80–90 / ~10 / ~5 (a soma passa de 100 na ponta alta); 50 pessoas: ~50 / 40 / 10–15 | Kav8EBXyndA [13:07] [13:40] | |
| K7 | Reunião diária até 10 pessoas | minutos por pessoa × pessoas | 2–3 min por pessoa, "30–45 min no total" (com 10 pessoas a conta dá 20–30) | Kav8EBXyndA [09:55] | |
| K8 | Span de controle | 1 h de 1:1 a cada 15 dias por liderado | ideal 7–8 liderados, máximo 10–12 | Kav8EBXyndA [16:30] | |
| K9 | Tecnologia × contratação | tempo por unidade antes ÷ depois; contra contratar | ligação 15 min + 7 de notas = "21" (a soma dá 22) → 7 min, ~3x; alternativa era contratar ~30 pré-vendedores | Kav8EBXyndA [21:58] [24:07] | ✓ |
| K10 | Horas em gente | horas/mês ÷ jornada → pessoas × custo | 80 h/mês de legenda = "~2 pessoas" = R$15–16 mil/mês (com jornada cheia, 80 h é meia pessoa; não diz a jornada que usou) | iVJAjGWEzP8 [25:21] | |
| K11 | Pareto da automação | automatizar os 20% que tomam 80% | ganho de 5–10x com o mesmo time; não automatizar o 1% | yvbSC4Byw1g [46:21] [50:06]; 8S0QHkpi_H8 [05:34] | |
| K12 | Corrigir antes de multiplicar | soma das partes × produto das combinações | 10 + 10 + 10 = 30 peças a corrigir contra 1.000 combinações | iVJAjGWEzP8 [18:19] | ✓ |
| K13 | Turmas × demanda | custo fixo por turma × turmas | 6 turmas planejadas, demanda para 3 → 3 cheias pagam mentor, buffet e espaço 3 vezes, não 6 | muhbnJVFpGc [08:13] | ✓ |
| K14 | Queimar estoque | desconto em degraus medindo velocidade | 5%, 10%, 15% cedo, em vez de 50% depois de 6 meses | muhbnJVFpGc [16:54] | |
| K15 | Fato, causa, ação | gap = meta − realizado; 3–5 ações por causa; 5–7 maiores desvios | meta 100, realizado 80, gap 20 | hCOp_oYAo-M [02:42] [03:16] | ✓ |
| K16 | Decomposição da receita | receita = vendas × ticket; vendas = leads × conversão; ticket = mix × ticket do produto − desconto | receita 100 ÷ ticket 25 = 4 vendas | mKwzm7R6_fg [06:02] | ✓ |
| K17 | Meta acima do Excel | meta = resultado racional × 1,2 | meta de R$116 mi em nov/2025, batida em R$116,3 mi; ele admite que "fazendo conta não batia" | KgQHoiC4ADA [57:13] | ✓ |
| K18 | Compra centralizada | diferença de preço × volume | lata a R$7 contra R$10: R$3 × 10.000 latas = R$30.000 | jyrtcf1yEbM [07:01] | ✓ |
| K19 | Custo × valor percebido | custo do item ÷ clientes, contra o desconto que o cliente aceitaria sem ele | fogos ~US$150 mil/dia ÷ ~50 mil visitantes = ~US$3; o público aceitaria ~US$15 de desconto sem fogos: custa 3, vale 15, manter | jyrtcf1yEbM [23:54] | ✓ |
| K20 | Ganho da ferramenta | pagar pelo ganho do indivíduo, não da ferramenta | R$1 por prego, 200 pregos = R$200; com martelo pneumático 400–600; pagar 250–300, não 600 | Jna4zCIjVVM [03:21] [03:56] | ✓ |
| K21 | Custo do vendedor sobre a meta | remuneração ÷ meta | R$10 mil ÷ R$100 mil = 10%; R$30 mil ÷ R$1 mi = 3% | Jna4zCIjVVM [09:25] | ✓ |
| K22 | Variável e acelerador | gatilho em 70%, linear de 70% a 100%; acima, pontos × 1,3 | meta 100 mil, vendeu 60 mil → só fixo; 90% → R$1.800 dos R$2 mil; 120% → 20 × 1,3 = 26 → 126% de R$2 mil = +R$520 | Jna4zCIjVVM [14:22] [17:06] | ✓ |
| K23 | Valor por tipo de lead | receita esperada por classe → CAC aceitável por classe | lead A ~10.000, K ~200 (fictícios): pagar mais caro pelo A | qq6eQzW_IHA [11:53] | |
| K24 | Barco de remadores | velocidade por alinhamento | 2 = 10 km/h, 3 = 12, 4 = 14; 3 a favor e 1 contra = 8 (ilustrativo, sem fórmula) | peeUDMkFeYE [12:53] | |
| K25 | Faixas de meta corporativa | 80 / 100 / 120% de receita e caixa | receita 600 / 750 / 900 mi; caixa 120 / 150 / 180 mi; abaixo de 600 mi ninguém ganha bônus | HCvt5LbzDfs [07:08] | ✓ |
| K26 | Teste de canal | custo do teste contra receita rastreada | R$300 em cupom para um canal de skate no YouTube, link tagueado; o canal chegou a 40% da receita do site | I1Y6spiHGq0 [25:54] | |
| K27 | Desconto à vista | desconto ∝ custo do dinheiro no tempo | com juro de 14%, à vista vale mais; a 2%, antecipar custava só o MDR | FrpKk5o8mC0 [16:17] | |
| K28 | Prazo de empreender | prazo real = imaginado × 2 a 3 | — | eku1oE8mhJ4 [21:19] | |
| K29 | Funil de iniciativas | testadas → 1→10 → core | ~10 → ~5 → 2–3 | gReurHYmHF0 [23:03] | |
| K30 | Curva de maturidade | esforço por ponto de melhoria | 0→80% rápido; 80→90, 90→93, 93→95 custam o mesmo esforço cada | huGyclCxiiU [12:47] | |
| K31 | Contribuição e payback de ativo | assentos × preço − custo variável; investimento ÷ contribuição | 6 × ~US$600 mil = US$3,6 mi; custo ~US$600 mil; contribuição ~US$3 mi; nave ~US$40 mi ÷ 3 ≈ 12–14 voos; o gargalo é o turnaround, não a demanda | WGdejlWQA2M [19:26] [10:28] | ✓ |
| K32 | Demitir o mediano × contratar | média = soma_vendas ÷ n; comparar +1 bom contra −1 fraco (e realocação de leads) | 3 × R$100 mil + 1 × R$20 mil = média R$80 mil; +1 de R$100 mil → R$84 mil; demitir o de R$20 mil → R$100 mil (além de parar de queimar CAC em quem converte 5x menos) | bbKf1U5z6uM [04:42] [05:20] | ✓ |
| K33 | Conta da divisão (sucessão) | lucro_por_herdeiro = lucro ÷ filhos^gerações; crescimento real anual para manter padrão | 1 → 3 filhos → 9 netos (1/9 do lucro) → 27 bisnetos; triplicar a cada ~25 anos pede 4,5% de crescimento real ao ano por 100 anos | -rZT4MfuOQs [06:17] | ✓ |

Números que ele cita mas que não sustentam conta: o salto do G4 de R$132 mi para R$508 mi com time +10% (GNwSBJg64sM [25:43]) é atribuído ora à IA, ora ao sistema de gestão, sem isolar fatores; a conversão que cai de 45% para 17% quando o fundador sai da venda, com alvo realista de ~30% (oWRBta-3kNg [06:52]); quem consumiu conteúdo converte 70% mais (h4cVH3xy_iw [08:37]); financeiro bom é a primeira contratação a partir de R$5–12 mi de faturamento (oWRBta-3kNg [32:41]).

---

## Parte 5 — Contradições, mudanças de opinião e o que mudou da doutrina antiga

Use isso para não aplicar uma frase dele fora da fase ou do contexto em que ela vale.

**Mudanças e contradições datadas**

- **Pressão e meta.** Ago/2024: endossa como "maior aprendizado" subir a meta sempre que ela é batida, para revelar gargalo (L1e8mX45UdE [37:48]). Dez/2024: pressão tem curva em sino, acima do pico vem burnout (itkeX4hWjcg [40:50]). Jul/2025: meta batida no último segundo é fundamento fraco (CroK29CWljM [01:08]). Dez/2025: celebra o fechamento de R$116 mi no último dia e a meta 20% acima do Excel (KgQHoiC4ADA [57:13]). Fev/2026: curva em sino de novo (NJAzPz3oMsg [10:28]). Nov/2026: fecha o vídeo do Results dizendo que a pressão faz o time alcançar o que nem imaginava e faz a criatividade aparecer, com a ressalva genérica de pressão "suficientemente saudável" e sem a curva em sino (uxX_3gILSaU [17:56] [19:04]). Leitura útil: oscila a ênfase com o tema do vídeo; a regra que sobra é subir a pressão em degraus e ter hora para aliviar.
- **Equilíbrio trabalho e vida.** Jun/2024: abriu mão da saúde e não sabe se teria chegado lá equilibrando mais (va7CPHUY9Ys [52:41]). Jul/2024: "já errou isso e sofreu" (BlbOocte-JY [65:48]). Set/2024: desequilíbrio intencional, combinado com a família (uv1sHJTIFxA [55:22]). Trajetória: de sacrifício não planejado para desequilíbrio escolhido com limite.
- **Liberar IA para todos ou processo antes.** Mar/2026: liberar para todo mundo e compensar com guard rails (z5MfqDuamVE [00:36]). Jun e jul/2026: de nada adianta IA em processo ruim, pessoas e processo primeiro, não automatizar o 1% (SWIml-z0V6k [01:10]; yvbSC4Byw1g [50:06]). Não é reversão declarada, mas a dose muda.
- **O dono e a ferramenta.** Até 2025 usava IA como "Google melhorado" e deixava a execução com sócio especialista; em mar/2026 defende que o líder ponha a mão na ferramenta (5cG0gLGW3Vg [05:24] [21:49]). Delegar a execução continua; delegar o entendimento deixa de valer.
- **Sistema de gestão desde o começo ou depois.** Jun e jul/2026: progresso e ordem, não organizar o que nem se sabe se continua (SWIml-z0V6k [05:35]). Ago/2026: sistema de gestão vale para qualquer tamanho (cLAKUNtKvVk [00:03]), conciliado no mesmo vídeo com plano simples nos primeiros anos e formal só no fim de 2023 (cLAKUNtKvVk [01:42]).
- **A que se atribui o salto do G4.** Mar e jul/2026: IA e automação, com time +10% (_voDD17RmuM [04:19]; GNwSBJg64sM [25:43]). Ago/2026: o sistema de gestão e o acompanhamento (cLAKUNtKvVk [00:35]). Nenhum vídeo isola fatores.
- **Perfeição ou bom o bastante.** Jul/2026: o diferencial está em passar de 90% (huGyclCxiiU [15:28]). Set/2026: aderência ao playbook nota 7 já basta (1pt91-anDIA [09:41]). Coexistem sem ele separar barra operacional de vantagem competitiva.
- **Desconto de última hora.** Abr/2026: política comercial não se dobra no último dia (QotXqB3VIa4 [29:17], atribuição provável). Jul/2026: condição de última hora existe para vaga perecível, "não é sempre" e com piso (FrpKk5o8mC0 [15:15]; yvbSC4Byw1g [52:16]).
- **Remuneração de vendedor.** Mai/2025: o denominador comum é fixo bem pago (zAWli18RINQ [23:09]). Dez/2025: credita o fechamento a variável relevante e prêmios (KgQHoiC4ADA [44:11]). Não declarada como mudança.
- **Foco ou ambidestria.** Ago/2023: não abrir frente até o core ficar muito maior (4MrHla6jgb8 [46:02]). Abr/2024: defende organização ambidestra, que melhora o core e cria adjacentes (gReurHYmHF0 [28:32]). A diferença é o porte (Ambev, iFood). Ele próprio "plantou muitas sementes" antes de cortar tudo pelo G4 (8S0QHkpi_H8 [73:43]).
- **Dono ativo ou dono que sai do caminho.** No mesmo vídeo de mai/2024: você escala por outras pessoas e dono em toda reunião vira gargalo (L7x6qDUbXhs [41:46]); e o dono ativo não larga a operação (L7x6qDUbXhs [48:21]). Ele resolve pela troca de papel, sem dizer o que o dono mantém.
- **Medir ou decidir.** Dez/2023: muita busca de dado é medo de decidir (FtiETVB1-Yc [57:22]). Mar/2024: "se mede, gerencia" (YvDneR_w7YU [62:14]).
- **Réguas que mudam sem ele marcar.** Fases por pessoas: 0–10 / 10–50 / 50–300 / 300+ (vCjFXJ44Y50 [05:30]); 1→10 = 50 a 70 pessoas (fpLgITtFVs0 [10:10]); passagem 1→10 de 10 a 40 (oWRBta-3kNg [09:01]); 10 / 50 / 150 / 500 (Kav8EBXyndA [08:46]). Custo de contratar errado: 6–9 meses em fev/2024 (_qjGH6oIfrs [22:02]), ~1 ano em mai/2024 (AzE6jGUqmcc [17:11]). Júnior: em set/2024 só a régua de acompanhamento (D26Poskbh9U [06:41]); em jan/2025 acrescenta não contratar júnior no começo de crescimento rápido (hD4R6NUL0wk [26:27]).
- **Progressão no esporte.** Mai/2025 desaconselha pular degraus (BJ_p0oGKgM4 [06:36]) depois de ter feito exatamente isso nos meses anteriores. Pesa contra usar G04 passo 7 como regra testada.
- **Home office.** Jun/2026: o G4 escolheu não oferecer (SWIml-z0V6k [17:40]). Jul/2026: é contra, mas libera caso pontual para quem entrega (yvbSC4Byw1g [42:29]).
- **Filtro na contratação ou na experiência.** Mai/2024: foca em reduzir a chance de erro antes de contratar (funil maior, referência, conta de ~1 ano perdido em AzE6jGUqmcc [17:11]). Nov/2026: defende inverter o modelo "universidade pública" para uma porta de entrada um pouco mais aberta — por desconfiar de 2 entrevistas e 1 case — combinada com régua firme e corte rápido nos 90 dias de experiência CLT (45 + 45, check nos dias 40 e 80) (bbKf1U5z6uM [06:43] [07:23]).

**O que mudou em relação à doutrina antiga (`sistema-de-gestao-bruno-nardon.md`, 07/10/2026)**

- **Caiu como linha [A]: antiga G4 "prioridade se conta por cabeça"** (3 a 5 por pessoa, projeto despriorizado não se rediscute). No corpus inteiro, essa mecânica é do Chico (cLAKUNtKvVk [11:26] [11:57]), não dele. O que sobra com voz dele é o "dizer não ao bom" (G02). Foi para a Parte 7.
- **Caiu como linha [A]: antiga G9 "incerteza tem preço: excesso, falta e pressa".** A "pizza da incerteza" é do convidado (muhbnJVFpGc [06:04]). Com voz dele ficam "antecedência reduz custo" e "não faça economia burra", agora dentro de G14.
- **Ganhou ressalva: antiga G3 "progresso antes de ordem".** Continua (G00 e G12), mas agora convive com a tese de liberar IA para todos (Parte 5, primeira mudança acima) e com o "sistema de gestão para qualquer tamanho".
- **Ganhou ressalva: antiga G1 "preço antes de réplica".** Continua em G15 (preço como regulador), com a condição que ele mesmo dá: se a expectativa do cliente foi setada com a sua presença total, mudar antes (SWIml-z0V6k [29:14]).
- **Ganhou ressalva: antiga G13 "referência entra por último".** Virou G16 e cresceu de 3 para 29 vídeos, mas agora inclui "aprender com quem já errou", que é a tese de venda do G4 Club e da mentoria.
- **Mudou de tamanho: o Passo 0.** Era 6 vídeos, agora 48. Continua sendo a linha mais recorrente.
- **Linhas novas sem equivalente antigo:** G01 inteira (tempo e saúde do dono), G08 (pessoa certa para a fase), G13 (pilotar pequeno), G14 (caixa), G15 (cliente), G18 (sócios e decisão). Vêm quase todas do Papo de Gestão de 2023–2024 e dos vlogs, que a doutrina antiga deixou de fora.
- **Subiu de "observação de menor confiança" para linha:** curva em sino da pressão (G06, várias datas), crescer com caixa próprio (G14), reter pelo que a pessoa valoriza (G09).
- As antigas G2, G5, G6, G7, G8, G10, G11 e G12 seguem com o mesmo sentido em G10, G06, G05, G07, G07, G11, G17 e G09.

---

## Parte 6 — O que não transpõe, e como usar num negócio pequeno

**Maquinaria do G4, e a pergunta que sobra dela**

| Maquinaria | Para que serve lá | Pergunta que sobra |
|---|---|---|
| Painel de 59 indicadores no mapa estratégico, revisto em 3 h por mês (hCOp_oYAo-M [01:05], voz do Heitor) | alinhar 500 pessoas que não se falam | qual é o único número desta frente que, se piorar, eu quero saber na semana? |
| Comitês e fóruns semanais (WBR, budget hub, comitê de receita, war room) | cadência entre áreas | quando é o meu encontro fixo para comparar combinado com feito? |
| Bônus em fórmula: salário × multiplicador × card × fator, faixas de 80/100/120% (HCvt5LbzDfs [07:08] [20:53]) | fazer o todo buscar a mesma meta | o que cada pessoa envolvida ganha e perde se a frente for bem? |
| S&OP: casar venda e capacidade de entrega por turma (Od2iyPzgbKM, voz do analista) | não vender sem entregar, não pagar por vazio | a capacidade que eu pago (data, sala, horário, freela) está cheia? |
| OTE em níveis, ranking de vendedor por média móvel, lead scoring A–K | distribuir lead caro entre dezenas de vendedores | quem atende o melhor lead, e o lead ruim precisa passar por gente? |
| Matriz aprova/decide/recomenda/informado com alçadas (zlbupor8SKA [14:40]) | governança com conselho e família | o sócio e eu sabemos quem decide o quê? |
| Cobrança por dor (shame list, cartão vermelho, comissão que zera) | gente que depende de salário e bônus dali | que alavanca eu tenho de verdade com quem não é funcionário? |

**Cobrança por dor precisa de folha de pagamento.** Com voluntário, freela ou parceiro, a mecânica de punição não existe e o efeito provável é a pessoa ir embora. De G11 fica a leitura do incentivo; de G09, dizer cedo e não chamar de novo.

**Sozinho, você é dono e executor da própria meta.** G04 prevê o que acontece: a régua desce. A doutrina não resolve isso, porque no G4 o dono é outra pessoa. *Leitura do sistema, não dele:* alguém de fora olha o número antes de ele valer.

**Regra de uso:** rodar a pergunta de cada linha do zero para a frente em questão, com os números dela. Citar o vídeo só quando o raciocínio dele acrescenta algo que a pergunta sozinha não dá. Antes de qualquer resposta, o Passo 0.

---

## Parte 7 — Raciocínio de convidados que ele endossa ou contesta

Só os mais úteis para as frentes acima. A posição do Nardon vem do trecho `[A]` do mesmo fichamento.

| Convidado | Vídeo | Raciocínio | Posição do Nardon |
|---|---|---|---|
| Alessio Alionco (Pipefy) | 8S0QHkpi_H8 [18:21] | Só automatizar problema relevante e frequente | Endossa e acrescenta parar no "suficiente pelos olhos do cliente" (8S0QHkpi_H8 [26:05]) |
| Chico (COO, G4) | cLAKUNtKvVk [11:26] | Prioridade P1/P2/P3, no máximo 5 por líder, projeto despriorizado não se rediscute | Endossa e dá a versão para empresa pequena: objetivo de 3–5 anos e um Excel (cLAKUNtKvVk [22:38]) |
| Misa (CEO, G4) | HCvt5LbzDfs [26:24] | Sofisticação do bônus nem precoce nem tardia; com 5–10 pessoas, bônus quase empírico basta | Concorda e faz as contas do card (HCvt5LbzDfs [20:53]) |
| Heitor (chief of staff, G4) | hCOp_oYAo-M [29:39] | As primeiras reuniões serão ruins; disciplina é que as torna boas. O número vem de time neutro, não do dono (mKwzm7R6_fg [15:51]) | Concorda e reforça o fórum com data fixa (hCOp_oYAo-M [31:15]) |
| Henrique e Heitor (S&OP) | muhbnJVFpGc [06:04] | Pizza da incerteza: custo do excesso, da falta e da pressa; o gargalo nunca some, muda de lugar | Concorda e acrescenta a teoria das restrições (muhbnJVFpGc [02:15]) |
| Rafa (audiovisual, G4) | T6g1rRZ-gsM [04:55] | Padronizar a captação para poder automatizar o corte e revisar só onde a máquina erra | Endossa e reformula: corrigir nas partes antes de multiplicar (iVJAjGWEzP8 [18:19]) |
| Ricardo Basaglia | _qjGH6oIfrs [19:18] | Sempre tirar referência antes de contratar | Concorda, com a conta de 6–9 meses perdidos (_qjGH6oIfrs [22:02]) |
| Paula Pimenta | l5LLlA8HvMY [26:00] | Sem pessoa dedicada, meia pessoa olhando o cliente; top 1, 2, 3 em vez de tudo de uma vez | Concorda: progresso, depois ordem (l5LLlA8HvMY [22:06]) |
| Gabriel Porto (Sem Parar) | gReurHYmHF0 [26:57] | Fake door para priorizar o que construir | Concorda com ressalva: abrir para um recorte, não para a base inteira (gReurHYmHF0 [27:29]) |
| Dener Lippert (V4) | YClOq4GqA-4 [70:19] | Conselho ao jovem Dener: focar em produto mais que em aquisição | Contesta em parte: provar que vende primeiro, arrumar o produto depois (YClOq4GqA-4 [70:52]) |
| Yago Martins | itkeX4hWjcg [17:04] | Começar pela decisão, não pelo CRM; pressão alta e sem teto de comissão | Endossa a primeira parte (vira o "dia ao contrário") e contesta a pressão sem limite com a curva em sino (itkeX4hWjcg [40:50]) |
| Philip (sic?), dono de equipe de ciclismo | pRp2hSPX4jI [11:31] | Atleta está ali pela performance, não por rede social | Contesta reenquadrando: abrir uma camada de patrocínio pequena e pulverizada abaixo do master (pRp2hSPX4jI [12:37]), sem resolver a objeção |
| João Vítor (IA, G4) | vsq_TPbfS2w [13:30] [14:11] | Teste do verificável (delegar a agente o que duas pessoas com checklist julgam igual), combinar `if/else` rígido com agente, e operar só por API oficial com propriedade da empresa | Endossa e reforça o risco de gambiarra/banimento fora de API oficial (vsq_TPbfS2w [16:55]) |
