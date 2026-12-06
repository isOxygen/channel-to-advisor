# Método de social media — Gary Vaynerchuk

Fonte: canal https://www.youtube.com/@garyvee, recorte dos 192 vídeos publicados de 05/11/2024 a 27/11/2026 (cerca de 95 horas), de um total de 3.113 vídeos no canal (2007–2026, ~1.046 h). Registrado em 03/11/2026 como base da skill `/conselheiro-social-media`.

Como foi feito, e onde conferir:

- **Recorte:** só os últimos 24 meses, porque conselho de plataforma envelhece rápido (Vine, Snapchat clássico, Musical.ly, Facebook orgânico de 2014 são tática morta). Dois vídeos da janela são gravações antigas republicadas e valem só como histórico: XB6nE0WII8k (gravação de 2012, publicada em 20/01/2026), que o `consolidar.py` tira da contagem, e TDWFU_uEexc (palestra no Brasil de ago/2023, publicada em 19/02/2026), que entra na contagem mas aparece sempre marcada "histórico, 2023".
- **Transcrição:** legenda automática do YouTube (`en`/`en-orig`), baixada com yt-dlp e convertida em texto com carimbo `[mm:ss]` a cada ~30 s. Fica em `transcricoes/`. As legendas brutas foram apagadas; `_build/baixar.sh` refaz.
- **Fichamento:** um arquivo por vídeo em `fichamentos/<id>.md`, com pergunta, raciocínio passo a passo, regras, números, tensões e uma seção extra de táticas de plataforma datadas. Cada item traz a voz: `[A]` é o Gary, `[C: nome]` é convidado ou plateia. Só `[A]` conta como evidência de linha. Pela marcação, 140 vídeos são de voz dele e 48 mistos; nenhum é só de convidado. Os minutos de cada ficha foram conferidos contra a transcrição por `_build/conferir_fichas.py`.
- **Síntese:** o canal foi lido em quatro fatias cronológicas de 47 vídeos (`_build/sintese-parte1..4.md`), cada uma com linhas recorrentes, contas, conceitos, mudanças de opinião, isoladas, viés, convidados e táticas de plataforma.
- **Consolidação:** as 126 linhas das fatias foram fundidas nas 20 linhas abaixo (S00 a S19) por `_build/consolidar.py`. O dicionário `MAP` diz quais linhas de fatia formam cada linha; `_build/consolidado-ids.json` lista os vídeos distintos de cada uma, e o número entre parênteses no título de cada linha é o tamanho dessa lista. Nenhuma linha de fatia ficou sem destino.
- **Inventário:** `inventario.tsv` (data, id, duração, views, palavras, título).

Para checar qualquer afirmação daqui: pegar o `id [mm:ss]`, abrir o fichamento e, se precisar, a transcrição no mesmo minuto.

Convenção de nomes: **linha S00–S19** (sempre com dois dígitos) é uma linha de raciocínio; **conta K1–K32** é uma linha da tabela da Parte 4.

---

## Parte 1 — De onde vem e com que viés

Gary Vaynerchuk dirige a VaynerX (holding da agência VaynerMedia e de outras empresas de marketing e produção), é dono da VeeFriends (personagens, cards, quadrinhos, gummies, merch) e ficou conhecido por transformar a loja de vinhos do pai, a Wine Library, com vídeo na internet entre 2006 e 2011. No recorte, o canal tem quatro formatos: o "Tea with GaryVee" (lives de perguntas transmitidas no Whatnot e, a partir de nov/2025, no TikTok Live), palestras pagas em eventos de empresas, podcasts de terceiros em que ele é o entrevistado e vlogs de lançamento da VeeFriends. Quase tudo é ele falando; o problema não é a voz alheia, é o que ele vende e a escala de onde fala.

Seis coisas para ter na cabeça ao usar o resto:

1. **Ele fala de uma escala que nenhum negócio pequeno tem.** A agência tem, conforme o vídeo, 200 (umoG3CRYgJ0 [07:56]; NiJvQBWJwvQ [25:59]), 2.000 (0OuXdCXxOl4 [01:08]; BvuP5kzmSUU [02:45]), 2.500 (CD4aLYMWHUE [22:04]), 3.000 (Qac6E9be7mE [01:17]; TjdPqUI6Vjs [29:51]) ou 3.500 pessoas (X4tgfKUPVrI [32:56]). A conta dele no TikTok tem 15 milhões de seguidores e ele usa "55 milhões" somando as redes (OQwHXDgKaT8 [33:25]; zqkPBIaIGjQ [01:08]). Os posts por dia dele são 343 (YH_SOcajo7g [05:26]), 412 (78C3TNRbVyY [28:20]) ou 472 (Sio8lkFXiMY [40:27]), feitos com cerca de 30 pessoas só no conteúdo dele (UrjU_vNbquM [08:00]). Ele mesmo reconhece que nunca precisou monetizar a própria audiência (AGofxM7xM2A [17:50]). Essa ressalva virou o Passo 0.
2. **O canal vende, e as linhas mais insistentes coincidem com o que ele vende.**
   - **VeeFriends:** venda ou sorteio de cards em quase todo Tea with GaryVee, vlogs inteiros de lançamento e pedido explícito de compra no meio de vídeo que prega "dar antes de pedir" (j7v79rGV7G8 [07:41]).
   - **Whatnot e TikTok Shop:** a live dele roda lá; ele diz não ter participação no Whatnot (uxF24GFhxlg [22:40]; Ixnnf_Ie50Y [45:54]), mas é onde fatura a VeeFriends ao vivo (US$ 50–100 mil por noite, umoG3CRYgJ0 [27:18]).
   - **Stan Store:** ele e o irmão são investidores e conselheiros; há episódio inteiro de pitch (RF2AD_kk7Qs [00:02]) e inserção paga em dezenas de episódios de set/2025 a mar/2026.
   - **VaynerMedia:** palestras para plateias de compradores de mídia (Samsung, Bayer, Microsoft, Fiserv, Intercom) em que o conselho é exatamente o serviço da agência: 20% do orçamento em criativo orgânico, criativo e mídia sob o mesmo teto, "máquina diária de criativo social em escala" (GihIvrqLA3Y [05:35]).
   - **Livros e palestras:** Day Trading Attention com deck grátis, citado em mais de 40 vídeos; Individual Empire anunciado em 2026; palestras pagas (o elogio ao atendimento humano em bQmcuDtp9yw é para a plateia pagante da Intercom).
3. **Os números dele mudam entre vídeos, e ele não marca.** A Wine Library cresceu de US$ 4 para 65 milhões (_OXhYJDG1B0 [29:17]), de 3 para 65 (RJ3ujlMYlus [16:17]), de 3 para 50 (Sxfp-g4alNU [14:53]), de 3 para 60 (cYHiaPN5pJA [08:17]) ou de 3,8 para 60 (ojfFp_kq3uQ [08:19]), e o canal que fez isso foi ora "site, e-mail, AdWords e vídeo" (BvuP5kzmSUU [16:59]), ora "foi o e-mail" (Bz2UQzxZnyU [38:06]). O tamanho da empresa e os posts por dia variam como no item 1. A data em que o alcance se descolou do seguidor é "12 meses" (69ZS60GXpL8 [02:54]), "2 anos" (5qFhlG5TNMg [00:02]), "3 anos" (18lZjngSsAw [01:05]) ou "3–4 anos" (zeRhuSXS3bc [01:10]). Nenhum desses números sustenta conta; servem de ilustração.
4. **Ele faz previsão com prazo e diz que não faz previsão.** Diz que não gosta de adivinhar (CD4aLYMWHUE [12:43]), que previsão de IA é "palpite completo" (V0miJA_uz_k [01:09]) e que não faria vídeo de previsão (GihIvrqLA3Y [08:23]). No mesmo período: live shopping vai ser 5–20% do For You em 1–2 anos (sDin-3lMSXI [01:04]), 10–30% do feed em 5 anos (lT4qPFs_qRo [27:52]), "monstro em 4–5 anos" (TjdPqUI6Vjs [38:36]); o Google é a Página Amarela de 1999 com 24 meses até estar em apuros (OQwHXDgKaT8 [41:11]), vai colapsar em 36 meses (MWVq5zpjgaA [07:22]) ou vira Página Amarela "em 7 anos" (0WoNQp3emhc [11:12]); os óculos substituem o celular em 6 a 20 anos conforme o vídeo (Parte 8). Toda previsão dele entra aqui como hipótese, nunca como premissa.
5. **Quantidade contra qualidade é a tensão central, e ele oscila.** "Quantidade não é debatível, qualidade é" (QP09WB_ESFs [28:50]; HPNMn1Qd16c [00:01]) convive com "qualidade e quantidade conforme o talento" (6xbaNNxPPqM [14:33]), com a troca explícita por "quality-quantity ratio, 40 por dia só se você consegue" em 31/08/2026 (RqZe-GMU_cE [06:37]) e com a volta a "demonizar quantidade é a grande vulnerabilidade" três semanas depois (HPNMn1Qd16c [00:34]). O que fica estável: volume é o número de tentativas; qualidade, para ele, é "o que performa", não acabamento.
6. **A prova é quase sempre a conta dele ou um caso de plateia.** O caso típico é a conta nova sem seguidor que faz milhões de views (aCw9gmDlDtc [01:39]) ou o participante que fatura com Whatnot. Não há grupo de controle; os casos são os que deram certo. Ele mesmo admite que o próprio time "stinks at TikTok" (qUeh0gyiQnw [63:50]) e que a conta dele caiu meses por desleixo (cKPiQ0fS2YM [24:54]).

**Linhas que parecem moldadas pelo que ele vende:**
- **S16 (vender ao vivo)** é a mais contaminada. Ele a empurra quase sempre de dentro de uma live do Whatnot vendendo VeeFriends; a ressalva "só item físico, serviço não, não force porque eu estou empolgado" só aparece a partir de fev/2025 (uWyEjctLtY4 [04:28]; 3ags3zIWOBs [26:48]) e convive depois com "não existe categoria que não venda em live" (GihIvrqLA3Y [16:39]).
- **S05 e S15 na versão de grande empresa** (20% do orçamento em criativo social, "mid funnel", "toda empresa é empresa de mídia", dezenas de handles) é o modelo operacional que a VaynerMedia vende. A pergunta por trás (só pôr dinheiro no que o orgânico provou) é boa; a maquinaria é dela.
- **S10 na parte de monetização** ("tenha a estrutura pronta antes do viral", "gratuito para atenção, pago para monetizar", comunidade por assinatura) coincide com a Stan Store, em que ele investe (RF2AD_kk7Qs [25:33]).
- **S15 na parte de colecionável** ("ponha um colecionável dentro do produto", rsiLl1_6-yA [27:09]) e "todo humano está no negócio de IP" justificam a VeeFriends.
- **S18 na parte "não assuma que o jovem da família sabe fazer social"** (OQwHXDgKaT8 [07:16]) e "pague para fazer, não para consultar" (0WoNQp3emhc [58:26]) valorizam o serviço profissional que a agência vende. A régua que ele dá junto (views contra o seu baseline) é boa de qualquer forma.

**Linhas menos contaminadas:** a peça decide o alcance (S00), olhar o criativo antes de culpar o algoritmo (S01), amostra mínima antes de julgar (S09), sobre o que postar (S07), dar antes de pedir (S10 na parte de proporção), comunidade um a um (S13) e a régua de medir quem faz (S18). São também as linhas em que ele dá versão para quem começa sozinho, e é delas que sai a "versão mínima" da Parte 3.

---

## Parte 2 — A ótica em uma página

Ele não trabalha com plano editorial nem com funil desenhado antes. A ordem aparece inteira nas palestras para empresas (_OXhYJDG1B0, eoLg14LEFVQ, 78C3TNRbVyY, 83r8orCLOyg) e em pedaços nos Q&As: o feed distribui por interesse, então cada peça é uma aposta; faça muitas, no idioma de cada plataforma; leia qual delas passou da sua média; ponha dinheiro só nela; e não confunda views com negócio.

**Passo 0 · Isto é do tamanho da frente?** Ele fala de uma agência de milhares de pessoas, de uma conta com dezenas de milhões de seguidores e de 400+ posts por dia. Antes de qualquer resposta: quantas peças por semana a frente aguenta com quem existe hoje (o usuário, um sócio, um freela), e o que está sendo proposto foi pensado para outra escala? A versão dele para pequeno é a única que entra direto: um post por dia distribuído em sete plataformas como piso de quem "está indo de verdade" (Sio8lkFXiMY [40:59]; YH_SOcajo7g [05:58]), "se consegue 40 por dia, poste; se não, não force" (RqZe-GMU_cE [06:37]), fazer menos dá resultado proporcional a menos e é escolha legítima (-b0qT0C-1CE [16:48]). Tudo acima disso precisa dizer de onde vem o tempo.

**Passo 1 · Para que serve a peça, e para quem?** Atenção (alcance), comunidade (gente que volta) ou conversão (retirada, aula, venda). A peça de venda sempre alcança menos e isso não é erro; a maior parte do conteúdo dá algo antes de pedir. (S10, S07)

**Passo 2 · A peça merece alcance?** O feed entrega por interesse, não por seguidor; o que decide é a peça: gancho, primeiros segundos, thumbnail, copy, a língua da plataforma. Antes de culpar o algoritmo, olhar o criativo. (S00, S01, S04)

**Passo 3 · Onde está a atenção barata para esse público, e quanto volume cabe?** Onde o público passa o tempo hoje, quanto custa estar lá, e quantas tentativas a frente consegue fazer. Variar tema e formato até o público aparecer. (S03, S02, S08)

**Passo 4 · O que o resultado diz, e a amostra já basta?** Views conquistadas contra a média da própria conta, não contra o viral alheio; e o número de negócio separado do número de criativo. Nada de veredito com 3 ou 12 posts. (S06, S09)

**Passo 5 · Pago entra? Só no que o orgânico já provou.** Impulsionar o vencedor, nunca o perdedor; para negócio local, raio curto. (S05, S14)

**Passo 6 · Quem aparece e quem faz?** A pessoa por trás aparece, no formato que ela aguenta fazer sempre; quem faz por ela é julgado pelas views que gera contra o baseline. (S11, S12, S18)

Depois desses sete, a pergunta específica cai numa das famílias da Parte 3. Quatro lentes de checagem fecham qualquer conselho: **existe gesto um a um que o conteúdo não substitui?** (S13); **isto constrói algo que fica, ou só alcance?** (S15); **a frente vende produto físico, ou estou importando live shopping por empolgação dele?** (S16); **a tática depende de uma plataforma que muda em semanas?** (S17 e Parte 8).

---

## Parte 3 — As linhas de raciocínio

Cada linha traz a pergunta que ele faz, o método, a conta quando houver, quando ele mesmo diz que não vale, a evidência e a versão mínima para uma frente de 1 a 5 pessoas sem time de mídia. O número entre parênteses é a quantidade de vídeos distintos com raciocínio `[A]` na linha. A versão mínima é tradução deste arquivo a partir do que ele recomenda para quem começa ou está sozinho; quando é leitura do sistema e não dele, está dito.

### A. A peça e o alcance

#### S00 — A peça decide o alcance, não o seguidor (68 vídeos)
- **Pergunta:** se o feed é montado pelo interesse de quem vê e não por quem segue, o que decide se esta peça vai ser vista?
- **Método:**
  1. Constatar a mudança de regime: até ~2018 rede social funcionava como e-mail marketing, com 20–40% dos seguidores vendo cada post (umoG3CRYgJ0 [05:05]); com o TikTok, todas passaram a distribuir por interesse (RJ3ujlMYlus [03:24]; OQwHXDgKaT8 [08:54]).
  2. Tratar cada post como aposta própria: vai primeiro para 12–15 pessoas e, se elas reagem, segue (Ehp0Rjl5wf4 [02:48]); um post fraco não contamina o próximo (JNrrTU2ePbo [01:40]).
  3. Julgar pelo mérito da peça, "the merit is on the individual piece of content" (0WoNQp3emhc [00:02]); "the content finds the audience" (OQwHXDgKaT8 [48:51]).
  4. Falar fundo e específico, porque o algoritmo transcreve e distribui pelas palavras (pKuOAv1UiPA [18:34]).
  5. Diante de "junto contas? abro outra? volto para a antiga?": tecnicamente tanto faz; a escolha costuma ser emocional (lEbac7YwqDA [03:22]; -b0qT0C-1CE [07:59]). Em 2026 ele vira a chave: abrir conta nova por tema, que há 5 anos era o pior conselho, hoje é o melhor (yHjHVG6mBg0 [35:19]; iq5VjE31Eig [00:34]).
  6. Prova que ele usa: conta nova sem seguidor faz 8,2 mi de views no primeiro post contra 300 mil do mesmo vídeo na conta de 15 mi (aCw9gmDlDtc [01:39]); conta de 461 seguidores bate a principal (We8bJnfGXb4 [00:02]).
- **Conta:** conta nova × conta grande (Parte 4, nota à K3).
- **Quando não vale:** seguidor ainda dá "alguma" vantagem (HPNMn1Qd16c [06:40]; aP7msE4tJqU [01:37]); para quem já tem base, seguidor é equidade de marca (fwOLZKyJ-Ik [14:14]); o post fora do tema morre se as primeiras 12–15 pessoas não reagem (We8bJnfGXb4 [01:05]); a janela de alcance sem seguidor é temporária (ZT4kiDO_g7M [08:43]).
- **Evidência:** umoG3CRYgJ0 [05:05]; RJ3ujlMYlus [03:24]; Ehp0Rjl5wf4 [02:48]; 0WoNQp3emhc [00:02]; aCw9gmDlDtc [01:39]; HIJdb-EiNzY [10:29]; -lMZ1CHH6-4 [00:00] [25:59].
- **Versão mínima (1–5 pessoas):** perfil pequeno não é desvantagem para alcance; a decisão de abrir conta nova, juntar ou arquivar é sobre o que a frente quer acumular (marca, comunidade), não sobre o algoritmo. Cada peça é julgada sozinha.

#### S01 — Antes de culpar o algoritmo, olhe o criativo (61 vídeos)
- **Pergunta:** a peça não performou por causa da plataforma ou porque ela não interessou a quem viu?
- **Método:**
  1. Recusar as explicações externas (shadowban, saturação, "o algoritmo mudou"): você foi superado por quem fez melhor (r-ixOxiTUnI [02:49]; RU08r8-yF6E [06:01]).
  2. Tratar o algoritmo como a reação das pessoas: "o algoritmo é: o conteúdo é bom?" (cKPiQ0fS2YM [23:46]); "não mudou ninguém, expôs todo mundo" (GihIvrqLA3Y [09:30]).
  3. Revisar o ofício na ordem: thumbnail, gancho, 3 primeiros segundos, marca dos 10 s, copy, energia; é o que ele revisou quando a conta dele caiu (cKPiQ0fS2YM [24:54]).
  4. Perguntar antes de postar: por que alguém veria isso? (YH_SOcajo7g [03:18]).
  5. Estudar o ofício de 10 a 20 horas antes de cobrar resultado de consistência (IWuVEcQexWo [48:36]; jr9xEtBJs2s [05:32]).
  6. Com segmentação virando commodity pela IA das plataformas, o criativo gera o alcance e escolhe o cliente que chega (rYwO2aSzvNE [17:07]; 3ags3zIWOBs [13:17]); no pago, "a matemática virou commodity, a arte é a variável" (83r8orCLOyg [01:42]).
  7. Plataforma vazia pede bom; plataforma lotada pede ótimo (d2KgF5OCKkg [02:44]).
  8. Ficar contente de saber que é ruim: o flop é informação, e "o custo do flop é menor que o custo de não fazer nada" (j7v79rGV7G8 [03:50]).
- **Quando não vale:** o algoritmo "importa", só não é o problema principal (cKPiQ0fS2YM [23:46]); saber que é possível não é saber como (rE9XFvr83Lo [02:40]); ele não sabe prever qual vídeo vai estourar (UZqi_G5e9l4 [02:48]); ignorar o feedback por tempo demais pode ser delírio (CFRVzBMAqtA [06:31]); há teto de talento (TDWFU_uEexc [13:36], histórico 2023).
- **Evidência:** r-ixOxiTUnI [02:49]; cKPiQ0fS2YM [23:46] [24:54]; GihIvrqLA3Y [09:30]; IWuVEcQexWo [48:36]; rYwO2aSzvNE [17:07]; j7v79rGV7G8 [03:50]; -lMZ1CHH6-4 [21:09] [32:04].
- **Tensão:** "se não funcionou, você é ruim nisso" (zeRhuSXS3bc [09:00]) convive com ele admitindo que não sabe por que um vídeo estoura e com flops recentes na própria conta (uWyEjctLtY4 [01:42]).
- **Versão mínima (1–5 pessoas):** quando uma peça afunda, abrir a própria peça antes de qualquer teoria: o primeiro segundo prende? a capa diz o que é? a legenda está na língua da plataforma? Só depois disso olhar horário, hashtag ou "o algoritmo".

#### S04 — O ofício da peça, adaptado a cada plataforma (46 vídeos)
- **Pergunta:** esta peça está feita no idioma desta plataforma?
- **Método:**
  1. Trabalhar thumbnail, 3 primeiros segundos, título e copy, que pesam mais que valor de produção: "that's the game" (OQwHXDgKaT8 [14:54]; SzcU1gX3eRg [02:49]).
  2. O 10º segundo ficou tão importante quanto os 3 primeiros (fwOLZKyJ-Ik [20:16]); a anatomia que o time testa é parar em 1 s, segurar 3–5 s e planejar o que acontece aos 5, 10 e 15 s (YTPEgJGp0HY [30:41]).
  3. O mínimo é o mesmo vídeo com a mesma copy em todas (yHjHVG6mBg0 [24:53]), que custa 2 minutos a mais por plataforma (HPNMn1Qd16c [29:45]); o melhor é ajustar gancho, capa e copy à cabeça de quem está em cada uma (OQwHXDgKaT8 [38:25]; Bz2UQzxZnyU [40:46]).
  4. Ler PAC antes do criativo: plataforma, algoritmo e cultura de cada lugar (0H5OQSNV6U8 [05:14]; nEI9xrI0_7Y [02:09]); "best practices" é maquiagem (fwOLZKyJ-Ik [19:11]).
  5. YouTube pede título pensado para busca (uxF24GFhxlg [07:13]); LinkedIn, a dor de quem trabalha (GihIvrqLA3Y [12:47]).
  6. Aceitar que é habilidade difícil e diferente em cada plataforma (rYwO2aSzvNE [38:43]).
- **Conta:** tempo de adaptação por plataforma (K11).
- **Quando não vale:** no começo, sem time, pode postar o mesmo (OQwHXDgKaT8 [38:57]); nem o time dele adapta 100% das peças (rYwO2aSzvNE [38:43]); thumbnail e 3 s são tática, a essência é trazer valor (MWVq5zpjgaA [17:30]); ele ainda não sabe se o ponto crítico é aos 3, 4, 5 ou 8 s (YTPEgJGp0HY [30:41]).
- **Evidência:** OQwHXDgKaT8 [14:54] [38:25]; fwOLZKyJ-Ik [20:16]; YTPEgJGp0HY [30:41]; HPNMn1Qd16c [29:45]; Bz2UQzxZnyU [40:46]; 0H5OQSNV6U8 [05:14].
- **Tensão:** "não use os mesmos vídeos para crescer numa segunda rede; use a primeira para mandar gente para a segunda" (8egCkXBQNP0 [09:54]) é outra receita que ele dá sem conciliar com o cross-post adaptado.
- **Versão mínima (1–5 pessoas):** um corte, uma capa, três legendas (uma por família de plataforma), e o primeiro segundo revisto antes de subir. O resto da adaptação só quando houver tempo sobrando.

### B. Quanto e onde

#### S02 — Volume: quantidade é tentativa (52 vídeos)
- **Pergunta:** o volume que a frente põe no ar dá chance real de acerto?
- **Método:**
  1. Quantidade é objetiva, qualidade é subjetiva; para ele, qualidade é "o que performa", não produção (QP09WB_ESFs [28:50]; HPNMn1Qd16c [00:01]).
  2. Viral não sai sob encomenda: é número de tentativas; cada peça é um "at bat" (ZT4kiDO_g7M [08:10]); marca grande faz um post por semana que só existe para tentar estourar (iITqZVtzbl8 [10:27]).
  3. Mais peças somam chances: 3 vídeos de 8 mil dão 24 mil contra 1 de 8 mil (rYwO2aSzvNE [40:21]).
  4. Volume sem superexposição: cada peça com outro assunto ou outra pessoa atinge outro público (a7lAxhjFqrc [01:40]); o erro de quem não vence é não variar o bastante (OQwHXDgKaT8 [49:58]).
  5. Calibrar pelo que o talento aguenta: maximizar a razão entre quantidade e qualidade (6xbaNNxPPqM [14:33]; RqZe-GMU_cE [06:37]).
  6. Postar é o começo do trabalho, depois vem responder (YH_SOcajo7g [06:30]).
- **Conta:** volume soma chances (K1); tentativas por ano (K2); peças a partir de um pilar (K11); tempo do dono em conteúdo (K12).
- **Quando não vale:** sem o que dizer, poste menos (6xbaNNxPPqM [14:33]); quantidade não basta, tem gente com 10 mil peças que não chega (ZT4kiDO_g7M [08:10]); dá para vencer com uma peça de qualidade (HPNMn1Qd16c [10:29]); o conselho de postar muito sem seguidor era ruim antes do regime de interesse (RJ3ujlMYlus [03:58]); a pessoa física pode escolher não estar em tudo, o negócio não (_TdzXnYJuSY [12:16]); o número que ele dá é "empático", o real seria maior (_TdzXnYJuSY [09:01]).
- **Evidência:** QP09WB_ESFs [28:50]; rYwO2aSzvNE [40:21]; a7lAxhjFqrc [01:40]; 6xbaNNxPPqM [14:33]; HPNMn1Qd16c [00:01]; Sio8lkFXiMY [40:59]; -lMZ1CHH6-4 [19:45] [32:04].
- **Tensão:** o número por dia muda com a plateia: 20–30 para empresa grande (DlNAM0M4WNE [02:49]), ~10 para B2C (RJ3ujlMYlus [00:37]), 8–12 (0H5OQSNV6U8 [06:51]), 50 (qFeu2oF1A-o [02:43]), mínimo de 2 por dia (0WoNQp3emhc [06:45]), um por dia em sete plataformas (Sio8lkFXiMY [40:59]). E ele admite ter postado pouco em 2024–25 para operar (a7lAxhjFqrc [50:04]). Parte 5.
- **Versão mínima (1–5 pessoas):** fixar um número de peças por semana que a frente sustenta por 3 meses sem parar, e tirar o volume de material que já existe (set gravado, evento, aula), não de produção nova. Crescer o número só quando o atual estiver estável.

#### S03 — Onde a atenção está barata agora (66 vídeos)
- **Pergunta:** onde o público passa o tempo hoje, quanto custa estar lá, e o que ninguém está fazendo que vai importar em 24 meses?
- **Método:**
  1. Descartar a própria opinião sobre a plataforma: sua opinião é vulnerabilidade diante do que o consumidor faz (fTpWTUW2Wco [04:24]; UrjU_vNbquM [04:10]).
  2. Comparar o preço da atenção: não existe mídia morta, existe mídia cara para o comportamento atual (fTpWTUW2Wco [04:24]); o post orgânico é a única mídia grátis (lT4qPFs_qRo [31:14]).
  3. Procurar pouca oferta de conteúdo para muita demanda: plataforma nova ou "mal posicionada" pelo próprio dono (83r8orCLOyg [10:36]); comprar o bairro antes de ele valorizar (rE9XFvr83Lo [04:52]).
  4. Separar recurso novo de plataforma nova: no recurso novo a plataforma empurra para coletar dado, adote cedo; na plataforma nova a vantagem é oferta e demanda (sDin-3lMSXI [03:15]).
  5. Não ficar "high on your own supply": o que funciona hoje é o que vai te tirar do negócio (n-vRG1nUnJM [13:10]; 6IiNBOXnlZk [04:22]); mas o canal velho não morre, fica caro (HtbbkA0780c [04:52]).
  6. Mapear onde o cliente está: B2B no LinkedIn (RJ3ujlMYlus [00:37]), 50–80 anos no Facebook (eoLg14LEFVQ [20:28]); para negócio local, viralizar fora da região não ajuda (0WoNQp3emhc [46:56]).
  7. Pergunta dos 24 meses: o que ninguém nesta sala faz hoje e vai importar mais daqui a dois anos (VMumHwVEfFs [02:44]).
- **Conta:** custo por mil views (K7).
- **Quando não vale:** "anything could work", é questão de preço (fTpWTUW2Wco [04:24]); não há plataforma certa sem objetivo e público (iITqZVtzbl8 [01:40]); em 2026 não há nada "astonishing" como 2007 ou 2017, só micro oportunidades (ZoLFRqwT4vU [06:44]); ele já esteve em vários apps que morreram (iITqZVtzbl8 [12:39]); chegar cedo demais também é errar (pKuOAv1UiPA [07:42]).
- **Evidência:** fTpWTUW2Wco [04:24]; lT4qPFs_qRo [31:14]; 83r8orCLOyg [10:36]; sDin-3lMSXI [03:15]; n-vRG1nUnJM [13:10]; 0WoNQp3emhc [46:56]; -lMZ1CHH6-4 [18:56] [23:15]; hk9wTQAWhFY [00:41] [02:05].
- **Tensão:** "nada revolucionário agora" (ZoLFRqwT4vU, fev/2026) contra o tom de "maior oportunidade" para live shopping no mesmo mês (rsiLl1_6-yA). O que ele chama de atenção barata a cada mês está na Parte 8.
- **Versão mínima (1–5 pessoas):** escolher plataforma pelo lugar em que o público da frente já está e em que a frente consegue alimentar, não pela que está na moda; uma vez por trimestre, perguntar se existe um formato ou plataforma em que o público está e quase ninguém do nicho posta.

#### S08 — Nicho é a pessoa; variar até o público aparecer (39 vídeos)
- **Pergunta:** preciso escolher um tema antes de postar, ou posso falar de várias coisas?
- **Método:**
  1. Não escolher antes: produzir com variedade e deixar os grupos de público aparecerem; cada peça mira um recorte (QP09WB_ESFs [18:20]; JNrrTU2ePbo [05:29]).
  2. "You are the niche": o único nicho que você tem é a combinação de interesses que só você tem (Ehp0Rjl5wf4 [00:02]; UZqi_G5e9l4 [08:25]); mercado lotado pede ir mais nicho por essa combinação (_hmZYKGCkVs [04:23]).
  3. Postar também curiosidades fora do tema, ancoradas em interesse real, porque o algoritmo entrega por interesse (-9iDW7Zgv1Q [05:31]); deixar os dados dizerem qual é o nicho (IWuVEcQexWo [46:26]; We8bJnfGXb4 [02:42]).
  4. Consistência: 80% no que funciona, 20% de tiro longo (AGofxM7xM2A [10:19]).
  5. Travado? Fazer 10 peças totalmente diferentes do que já fez (oecwD4j3Tu8 [07:12]).
  6. Fazer parte do conteúdo (25%) só para colher insight nos comentários (RqZe-GMU_cE [07:10]).
- **Quando não vale:** produto nicho demais não se vende para público amplo (JNrrTU2ePbo [16:00]); disperso no começo é ok, depois um tema por um ano (HIJdb-EiNzY [23:11]); a maioria não é criativa o bastante para postar algo aleatório todo dia (RF2AD_kk7Qs [24:58]); "você é o nicho" custou a ele o YouTube longo, que premia produção programática (AGofxM7xM2A [15:05]); política faz perder seguidor (yHjHVG6mBg0 [36:59]).
- **Evidência:** QP09WB_ESFs [18:20]; Ehp0Rjl5wf4 [00:02]; UZqi_G5e9l4 [08:25]; -9iDW7Zgv1Q [05:31]; AGofxM7xM2A [10:19]; RqZe-GMU_cE [07:10]; zdjXvH3_u-Q [03:23].
- **Tensão:** revisa o próprio Crush It (escolher um nicho de paixão) para a "economia do aleatório" (-9iDW7Zgv1Q [04:24]); "o erro é não variar o bastante" (OQwHXDgKaT8 [49:58]) contra 80% de consistência (AGofxM7xM2A [10:19]); "vá mais nicho" (_hmZYKGCkVs) contra "poste de tudo" (We8bJnfGXb4).
- **Versão mínima (1–5 pessoas):** um núcleo fixo que diz o que a frente é, e uma fatia de cerca de uma peça em cinco para testar assunto ou formato novo, anotando o que se testou para não repetir o teste sem saber.

### C. Sobre o que, e quem aparece

#### S07 — Sobre o que postar: o que você faz, sabe ou está vivendo (51 vídeos)
- **Pergunta:** de onde sai assunto todo dia sem estúdio, sem roteiro e sem posar de especialista?
- **Método:**
  1. Três fontes: algo que você ama, algo que sabe, ou a jornada de aprender; documentar em vez de criar (t6hw_llkIAc [02:47]; We8bJnfGXb4 [04:18]; j7v79rGV7G8 [16:59]).
  2. Falar do que você pratica; não dar conselho se não tem conselho, compartilhar a jornada (rCMTWVaNkM4 [06:29]; ytB7ISyuqgk [21:15]).
  3. Filmar tudo, o mundano vende (AGofxM7xM2A [00:34]); todo evento, live e estande é dia de produção (jZ2V1IeObiE [16:04]; 78C3TNRbVyY [19:51]; HtbbkA0780c [05:59]); "the best studio in the world is the world", grave dentro do próprio negócio (qD1CsMWJyQY [13:42]; L5--2swWZrs [03:49]).
  4. Tirar pauta da comunidade: live de perguntas recortada, mensagens e comentários como insumo da próxima peça (QYh-Yt_lY14 [10:57]; AGofxM7xM2A [27:02]).
  5. Acompanhar a cultura do nicho: 1–3 h por dia de pesquisa para quem toca a marca; pegar os momentos pequenos para estar na água quando vier a onda grande (JNmufoaKGl8 [02:44]; fwOLZKyJ-Ik [26:14]).
  6. Diante do que viralizou e você não entende, perguntar "por quê" em vez de desprezar (sucTHezI2Jw [02:16]; qUeh0gyiQnw [32:24]).
  7. Para carreira: post diário no LinkedIn sobre o próprio trabalho é a porta para emprego novo; régua de cem posts em seis meses (pXF2KzGQovk [01:09] [04:28]; lT4qPFs_qRo [44:03]).
  8. Primeiro post: conte sua história (YH_SOcajo7g [07:33]).
- **Conta:** peças a partir de um pilar (K11).
- **Quando não vale:** quem regurgita conteúdo alheio posando de especialista vai ser exposto (t6hw_llkIAc [03:18]); jornada só funciona se for real (We8bJnfGXb4 [03:45]); "document, don't create" com dispersão o fez perder no YouTube longo, e ele anuncia "produce with purpose" para 2026 (AGofxM7xM2A [15:05]); não poste a vida pessoal por like (0H5OQSNV6U8 [11:50]).
- **Evidência:** t6hw_llkIAc [02:47]; j7v79rGV7G8 [16:59]; jZ2V1IeObiE [16:04]; 78C3TNRbVyY [19:51]; qD1CsMWJyQY [13:42]; pXF2KzGQovk [04:28]; -lMZ1CHH6-4 [55:34] [56:54]; hk9wTQAWhFY [01:25].
- **Versão mínima (1–5 pessoas):** a pauta da semana sai do que a frente já fez na semana (set, evento, aula, bastidor, pergunta que chegou no direct); toda vez que algo acontece ao vivo, alguém filma pensando em cortes.

#### S11 — Quem aparece: a pessoa por trás, e quanto dela (35 vídeos)
- **Pergunta:** as pessoas conhecem quem está por trás, ou só o produto, e o que dessa pessoa deve ou não aparecer?
- **Método:**
  1. Não ser unidimensional: as pessoas querem conhecer a pessoa (uxF24GFhxlg [00:35]); "people just follow people" (V0miJA_uz_k [14:05]).
  2. Marca pessoal não é pré-requisito, mas é fosso, o ativo que não se commoditiza (M7gWXHPD414 [01:08]; pKuOAv1UiPA [13:09]); "the ultimate funnel is a personal brand" (OQwHXDgKaT8 [23:31]).
  3. Perfil pessoal e perfil da empresa juntos, com collab entre eles, e não um ou outro (M7avgFBqpto [17:44]; iITqZVtzbl8 [15:58]); fundador vai forte nos dois (Sxfp-g4alNU [09:23]).
  4. Não precisa ser o rosto: pode tornar a empresa famosa, ou contratar quem apareça (DlNAM0M4WNE [02:16]).
  5. O que você ainda não mostrou de si é o que tem mais upside; perfeito demais parece falso (rweBX3sO_8c [11:54]; cCAPi1UKVTA [06:03]).
  6. Não postar ostentação, porque não traz valor e machuca quem assiste (pAS56Kw4RVg [27:26]; OQwHXDgKaT8 [52:42]); não expor relacionamento, filhos ou pets por like (yHjHVG6mBg0 [32:04]).
  7. Errou em público: assuma 100%, peça desculpa em vídeo e não repita (cKPiQ0fS2YM [16:34]).
- **Quando não vale:** operador nato tem teto baixo de marca pessoal (Kw1x1yRMpW4 [18:28]); ele não abre a vida pessoal (18lZjngSsAw [13:50]; t6hw_llkIAc [65:16]); sem carisma, só conhecimento profundo carrega (pKuOAv1UiPA [16:56]); querer estar sempre presente é ego, escala-se construindo outros (8HuHWwngWSM [03:21]).
- **Evidência:** uxF24GFhxlg [00:35]; M7gWXHPD414 [01:08]; OQwHXDgKaT8 [23:31]; M7avgFBqpto [17:44]; rweBX3sO_8c [11:54]; pAS56Kw4RVg [27:26]; -lMZ1CHH6-4 [48:37] [50:48]; hk9wTQAWhFY [01:25].
- **Tensão:** "não precisa ser o rosto" (DlNAM0M4WNE, mai/2025; TDWFU_uEexc [13:02], histórico 2023) contra "marca pessoal é o único fosso" (L5--2swWZrs [01:39], jul/2026).
- **Versão mínima (1–5 pessoas):** decidir quem é a pessoa reconhecível de cada frente e o que dela entra (trabalho, bastidor, opinião) e o que não entra (família, dinheiro, vida privada), por escrito, antes de a dúvida aparecer no meio de um post.

#### S12 — Medo, tempo e o formato que se aguenta (40 vídeos)
- **Pergunta:** o que está impedindo de postar é estratégia, falta de tempo ou medo do que vão pensar?
- **Método:**
  1. Nomear a trava como insegurança, não falta de recurso: grid perfeito não importa, produção é disfarce, um celular basta (SzcU1gX3eRg [02:49]; RJ3ujlMYlus [23:55]); "ninguém liga para o seu sumiço, seu recomeço ou seus fracassos" (lEbac7YwqDA [03:56]).
  2. Baixar o custo do primeiro post: "Hi, I'm Karen" serve (cYHiaPN5pJA [09:23]); expor o defeito antes do crítico (WHqVS3uh1KE [05:03]).
  3. Escolher o meio que você domina e consegue fazer sempre: texto, áudio ou vídeo; "não amar vídeo é ok, mentir para si não" (Qac6E9be7mE [32:03]; UrjU_vNbquM [13:05]; n-vRG1nUnJM [11:34]).
  4. Soluções práticas para quem não quer a câmera: grave fazendo e narre em off depois (30KtDTAv6hw [08:51]); venda com as mãos (NiJvQBWJwvQ [42:42]); monótono também entrega (diNff-eQo7A [07:41]). Quem escreve bem ou prefere ditar pode apostar em texto longo autoral (Substack, Beehiiv, LinkedIn, X) gravando áudios ou usando um redator com perfil jornalístico que ouve falas longas, faz ~15 perguntas de aprofundamento e publica o artigo multiplataforma (hk9wTQAWhFY [00:00] [02:05] [02:42] [03:22]).
  5. Falta de tempo: antes de tirar horas do que rende, auditar as outras horas do dia (t6hw_llkIAc [60:25]); consumir o feed com propósito em vez de rolar (0H5OQSNV6U8 [22:48]); reunião de 15 minutos em vez de 1 hora libera a hora diária de conteúdo (OQwHXDgKaT8 [46:07]).
  6. Comentário ruim e poucas views não decidem: comentário negativo é sobre quem escreve (rsiLl1_6-yA [17:04]); não amarrar autoestima a 25 views (UZqi_G5e9l4 [12:47]).
- **Conta:** tempo de feed liberado (K13); tempo do dono em conteúdo (K12).
- **Quando não vale:** postar positividade exige estômago para o retorno negativo (BYnRvxeHMPY [51:41]); medo profundo pode pedir terapia (t6hw_llkIAc [04:56]); ele não prega excesso de trabalho (VMumHwVEfFs [19:11]); vídeo ainda é maior que texto e áudio (iITqZVtzbl8 [18:38]).
- **Evidência:** SzcU1gX3eRg [02:49]; lEbac7YwqDA [03:56]; Qac6E9be7mE [32:03]; 30KtDTAv6hw [08:51]; t6hw_llkIAc [60:25]; OQwHXDgKaT8 [46:07]; 3rO6h5C6z5Q [04:27]; -lMZ1CHH6-4 [27:52] [61:01]; hk9wTQAWhFY [00:00] [03:22] [04:01].
- **Tensão:** "não pense, poste" contra ele admitindo ser "incapaz de não pensar demais" (iITqZVtzbl8 [27:25]).
- **Versão mínima (1–5 pessoas):** para cada pessoa que aparece, escolher o formato que ela faria toda semana sem sofrer (áudio, narração por cima, texto, câmera) e travar um horário fixo curto para isso, tirado de uma reunião ou de rolagem.

### D. Ler o resultado

#### S06 — O que medir e como ler (36 vídeos)
- **Pergunta:** o que de fato mostra que esta peça funcionou, e para quê?
- **Método:**
  1. Antes de tudo, perguntar qual é o objetivo de negócio: o que você quer que as pessoas façam (iITqZVtzbl8 [00:34]; 30KtDTAv6hw [07:12]).
  2. Para o criativo: views conquistadas organicamente, no total e por post, somando as redes (eoLg14LEFVQ [05:16]; GihIvrqLA3Y [06:07]).
  3. Comparar com a média da própria conta, não com o viral alheio; não perseguir viral, perseguir a média subindo (_TdzXnYJuSY [11:44]; yHjHVG6mBg0 [24:20]).
  4. Pagar por alcance realizado, nunca potencial (GRP, impressão, CPM barato de banner) (lTP-HzyBxZY [22:14]; 78C3TNRbVyY [04:26]).
  5. Para o negócio, a métrica é venda, não alcance: "meça vendas, não vaidade" (eoLg14LEFVQ [08:01]); um post de 110 mil views com 400 compras vale mais que 800 mil–1 mi de views sem venda (Bz2UQzxZnyU [59:28]); a KPI não pode ser só awareness (Bz2UQzxZnyU [57:48]).
  6. Perguntar que tipo de pessoa a ação traz: nem toda view vale igual (_N4Bxzv_u34 [09:17]); antes de qualquer ação de growth, que usuário ela traz (Bz2UQzxZnyU [54:26]).
  7. Ler os comentários como insight; desativar comentário custa afinidade e insight (umoG3CRYgJ0 [40:37]).
- **Conta:** sobre-indexar contra a média (K3); compras por mil views (K9).
- **Quando não vale:** medir marca nunca é preto no branco e venda nem sempre vem na hora (eoLg14LEFVQ [08:35]); quem constrói marca não analisa venda todo dia (AGofxM7xM2A [17:18]); não tente medir o imensurável (GihIvrqLA3Y [04:29]); em B2B, alcance não é a métrica, um cliente pode bastar (8BudazwJ5bU [12:04]).
- **Evidência:** eoLg14LEFVQ [05:16] [08:01]; _TdzXnYJuSY [11:44]; yHjHVG6mBg0 [24:20]; Bz2UQzxZnyU [59:28]; lTP-HzyBxZY [22:14]; _N4Bxzv_u34 [09:17]; -lMZ1CHH6-4 [57:40] [58:20].
- **Tensão:** "views orgânicas, nothing else" (eoLg14LEFVQ [05:16]) contra "views não são comunidade" (V0miJA_uz_k [00:02]) e contra o cineasta da plateia que fechou US$ 125 mil com um vídeo de 200 views (ZoLFRqwT4vU [48:51]). A conciliação dele: views são a régua do criativo, venda é a régua do negócio.
- **Versão mínima (1–5 pessoas):** dois números por peça, anotados juntos: views contra a média das últimas 10 peças da mesma conta, e o resultado de negócio que ela devia gerar (retirada, DM, aula marcada, pedido). Uma peça boa num número e ruim no outro diz coisas diferentes.

#### S09 — Insistir ou largar: amostra antes de veredito (43 vídeos)
- **Pergunta:** já fiz o suficiente para saber se isso não funciona?
- **Método:**
  1. Não decidir com dois ou três dados: 12 posts não são teste, faça mais 200 (Q7mhzMOA1Go [08:08]); três temas que foram pior que o normal não refutam nada, a amostra que conta é 100 (Ehp0Rjl5wf4 [03:52]; We8bJnfGXb4 [04:52]).
  2. Fixar o tamanho da amostra por formato: cem posts em seis meses no LinkedIn (pXF2KzGQovk [04:28]); 150 lives de 2 h antes de julgar live (e-6WApR1sGM [07:39]); tema que foi mal, repetir 5 a 10 vezes antes de largar (iITqZVtzbl8 [24:01]).
  3. Testar o formato atual e um novo em paralelo, sem trocar um pelo outro (Q7mhzMOA1Go [07:01]).
  4. Aceitar perder views ao mudar: o medo de cair da faixa habitual é o que prende (lEbac7YwqDA [01:08]); mudar de assunto na conta principal custa um passo para trás por cinco para frente (yHjHVG6mBg0 [34:46]).
  5. Separar ritmo de veredito: "macro patience, micro speed" (AGofxM7xM2A [31:32]); três semanas de social não é teste (mTUs-1ExtnI [14:14]).
  6. Para decidir se insiste: você gosta, e por quanto tempo aguenta sem dar certo? (a7lAxhjFqrc [31:38]; 6IiNBOXnlZk [01:07]).
  7. Depois da amostra, mudar o conteúdo, não necessariamente o canal (MWxcdsyPfKg [29:02]).
- **Conta:** amostra mínima (K10).
- **Quando não vale:** saber a hora de largar também existe (I7fgjfuiBF4 [11:34]); depois de 3–4 meses com tudo e nada, pode não ser para você (qFeu2oF1A-o [18:13]); cinco anos sem tração, o negócio é ruim (CFRVzBMAqtA [13:44]); para negócio, teto de 3 anos (sKAgRXY7ZGU [01:11]).
- **Evidência:** Q7mhzMOA1Go [08:08]; Ehp0Rjl5wf4 [03:52]; pXF2KzGQovk [04:28]; e-6WApR1sGM [07:39]; lEbac7YwqDA [01:08]; AGofxM7xM2A [31:32].
- **Tensão:** a unidade muda sem regra comum (posts, lives, meses, anos): 100 posts (We8bJnfGXb4), 2 anos (_hmZYKGCkVs [03:16]), "poste 800 vezes por mês durante 13 anos antes de reclamar" (qh3_JJFxDmQ [50:11]). Ele próprio vai de "Mr. Never pull the plug" a teto de 3 anos (sKAgRXY7ZGU [00:36]).
- **Versão mínima (1–5 pessoas):** antes de começar um formato, escrever quantas peças ele vai ter antes de ser julgado e em que data, e qual número conta como "funcionou". Sem isso, a frente larga no primeiro flop ou insiste para sempre.

### E. Dinheiro de mídia

#### S05 — Orgânico testa, pago só amplifica o vencedor (51 vídeos)
- **Pergunta:** em que peça eu ponho dinheiro de mídia?
- **Método:**
  1. Inverter a ordem: próprio, depois conquistado, depois pago; o post "ganha o direito" de receber mídia (eoLg14LEFVQ [01:06]; umoG3CRYgJ0 [04:31]).
  2. Postar todo criativo no orgânico primeiro, inclusive o feito para anúncio (Sio8lkFXiMY [11:20]; aCw9gmDlDtc [10:27]); o orgânico substitui o focus group e o teste A/B pago, encerrado com o iOS 14.5 (IjBOnKfX3sk [21:39]; MWVq5zpjgaA [16:23]).
  3. Pôr dinheiro só na peça que sobre-indexou contra a média da conta (_TdzXnYJuSY [11:44]; 78C3TNRbVyY [25:32]); nunca impulsionar o que foi mal, "impulsionar perdedor é insegurança" (fwOLZKyJ-Ik [01:42]).
  4. Reeditar o vencedor com o mínimo: não mexer nos 3 primeiros segundos, trocar a copy, pôr CTA, telefone ou oferta no fim (M7gWXHPD414 [07:51]; fwOLZKyJ-Ik [07:08]; GihIvrqLA3Y [11:08]).
  5. Mídia serve para amplificar criativo bom, não para esconder criativo ruim (Kw1x1yRMpW4 [16:13]; GihIvrqLA3Y [13:54]); "paid hides" (umoG3CRYgJ0 [30:38]).
  6. Se o orgânico não funciona, não vai para o pago: só amplificaria conteúdo ruim (M7gWXHPD414 [00:02]).
  7. Produção cara só depois da validação orgânica (83r8orCLOyg [05:34]).
  8. ROAS caindo com escala pede criativo novo, não ajuste de lance (e-6WApR1sGM [01:06]).
- **Conta:** sobre-indexar contra a média (K3); orçamento 20/80 (K5).
- **Quando não vale:** o modelo puro só era aceito por 10–20% dos clientes da agência (Kw1x1yRMpW4 [16:47]); sem controlar mídia e criativo juntos é mais difícil provar resultado (eoLg14LEFVQ [12:50]); impulsionar não mata o orgânico (oecwD4j3Tu8 [06:39]), mas testes de anúncio "bagunçaram o algoritmo" da conta dele (Ixnnf_Ie50Y [22:51]); o orgânico atinge gente fora da região, então serve para medir ressonância, não para vender local (e07AGICvnds [06:31]).
- **Evidência:** eoLg14LEFVQ [01:06]; IjBOnKfX3sk [21:39]; _TdzXnYJuSY [11:44]; fwOLZKyJ-Ik [01:42]; M7gWXHPD414 [07:51]; Kw1x1yRMpW4 [16:13]; -lMZ1CHH6-4 [28:36].
- **Viés:** a versão de empresa (20% do orçamento em criativo, "mid funnel" para CTV) é o serviço da VaynerMedia (Parte 1).
- **Tensão:** para negócio local de balcão ele recomenda anúncio em raio como maior alavanca sem a ressalva do teste orgânico (L5--2swWZrs [02:44]; ZT4kiDO_g7M [03:17]); diz que não pensa em CAC, LTV ou ROAS (VMumHwVEfFs [04:56]) e usa esses números para validar o vencedor (78C3TNRbVyY [25:32]).
- **Versão mínima (1–5 pessoas):** nenhum real em anúncio de peça que não passou da média orgânica da conta; quando passar, a mesma peça vira anúncio com a oferta no fim, verba pequena e data de leitura marcada.

#### S14 — Negócio local: conteúdo da cidade e anúncio em raio curto (27 vídeos)
- **Pergunta:** como um negócio que só atende num raio usa uma rede que distribui para o mundo, com pouco dinheiro?
- **Método:**
  1. Primeiro, conteúdo: seja o "prefeito" da cidade, fale da cidade e de você (L5--2swWZrs [00:01]; ZT4kiDO_g7M [00:01]).
  2. Diga a cidade no vídeo e no nome da conta para a distribuição local (iq5VjE31Eig [01:40]).
  3. O dono aparece no vídeo, com telefone e e-mail na copy (rYwO2aSzvNE [46:22]; OQwHXDgKaT8 [62:45]).
  4. Pegar a peça que foi bem no orgânico e impulsionar num raio curto em volta do negócio, com pouca verba; ampliar o raio se responder (zeRhuSXS3bc [14:33]; SzcU1gX3eRg [06:36]; ru4Q-HvRfTc [06:31]).
  5. Maximizar o mercado atual antes de expandir (V0miJA_uz_k [05:06]).
  6. Achar os criadores locais pela busca da cidade no Instagram (SvL1FbDsZM4 [01:36]; oecwD4j3Tu8 [03:18]).
  7. Usar o anúncio para pré-vender a temporada antes de ela chegar (VBaP-e-hYCA [25:46]).
- **Conta:** anúncio local em raio (K14); pré-venda (K24).
- **Quando não vale:** só "se você é um negócio local que as pessoas visitam" (L5--2swWZrs [02:44]); a lógica do raio barato depende de área confinada (rYwO2aSzvNE [11:05]); replicar evento físico em outra cidade não funciona (rYwO2aSzvNE [45:17]); "o anúncio é tão bom quanto quem o opera" (SzcU1gX3eRg [07:10]); a live ainda não segmenta por raio (spzSmr_M4Rs [14:17]).
- **Evidência:** L5--2swWZrs [00:01] [02:44]; iq5VjE31Eig [01:40]; zeRhuSXS3bc [14:33]; SzcU1gX3eRg [06:36]; V0miJA_uz_k [05:06]; SvL1FbDsZM4 [01:36]; -lMZ1CHH6-4 [28:36] [59:39].
- **Tensão:** o raio e a verba variam de 5 a 40 milhas e de US$ 25 a 200 sem critério explícito além de "quanto você topa dirigir" (WmIx-3VDRj4 [11:40]).
- **Versão mínima (1–5 pessoas):** a cidade dita no vídeo e na legenda; a peça local que passou da média vira anúncio para quem mora a uma distância que se dirige até o evento ou o negócio, com verba pequena por semana e leitura em data marcada.

### F. Da atenção ao negócio

#### S10 — Dar antes de pedir, e ter onde converter (66 vídeos)
- **Pergunta:** quanto do conteúdo pode pedir a compra, e se esta peça estourar, onde a pessoa age?
- **Método:**
  1. A maior parte do conteúdo dá valor (educa, entretém); o pedido vem depois (IjBOnKfX3sk [22:50]; j7v79rGV7G8 [09:22]). Proporção: 95/5, e no começo um ano só de valor (Bz2UQzxZnyU [60:32]).
  2. Definir o propósito de cada peça: marca (alcance) ou venda; aceitar que a peça de venda sempre alcança menos (zeRhuSXS3bc [29:22]; uWyEjctLtY4 [05:34]).
  3. Pedir com clareza, sem disfarce, com PS ou end card até no entretenimento (ODodsc3jmno [27:01]); o pedido não é errado, ele nocauteia, o erro é só ter ele (Sio8lkFXiMY [08:33]; aCw9gmDlDtc [08:13]).
  4. O jab de quem presta serviço é ensinar a resolver sozinho o que ele conserta ("não me contrate") (Sio8lkFXiMY [07:26]; pH5lYq1KJLc [04:28]).
  5. Diagnóstico de platô: conteúdo egoísta cai, conteúdo que dá valor cresce (yHjHVG6mBg0 [03:57]; SqMcqr1RgAM [02:49]).
  6. Ter a conversão pronta antes do viral: bio com o que se vende e um contato, um link só (RF2AD_kk7Qs [25:33]; -9iDW7Zgv1Q [08:16]; 18lZjngSsAw [26:08]); viralizar não é nada sem saber monetizar (tiZjnAP9rCg [16:42]).
  7. Impressão sem venda: conferir valor mostrado, produto, preço frente à categoria e habilidade de vender (30KtDTAv6hw [47:32]).
  8. Antes de buscar ferramenta ou canal novo, quadruplicar o que já gerou o primeiro dinheiro (t6hw_llkIAc [59:22]).
- **Conta:** proporção dar/pedir (K8); compras por mil views (K9); comunidade paga (K23).
- **Quando não vale:** não tenha medo do right hook, vender não é nojento (rweBX3sO_8c [14:36]); "you're allowed to sell, people are allowed to not buy" (ODodsc3jmno [27:33]); conta separada só de venda também funciona (JNrrTU2ePbo [00:34]); depoimento em pequena dose, não 70–90% do conteúdo (rweBX3sO_8c [14:04]).
- **Evidência:** IjBOnKfX3sk [22:50]; Bz2UQzxZnyU [60:32]; ODodsc3jmno [27:01]; Sio8lkFXiMY [07:26]; yHjHVG6mBg0 [03:57]; RF2AD_kk7Qs [25:33]; hk9wTQAWhFY [01:25].
- **Viés:** a parte de monetização ("estrutura pronta", comunidade paga) coincide com a Stan Store (Parte 1); e ele pede compra de VeeFriends no mesmo vídeo em que prega dar antes (j7v79rGV7G8 [07:41]).
- **Tensão:** "quanto menos venda e mais valor, mais dinheiro" (zeRhuSXS3bc [29:22]) contra "selling shit makes money" (8egCkXBQNP0 [17:37]); a proporção vai de 50/50 a 99/1 conforme o vídeo (Parte 5).
- **Versão mínima (1–5 pessoas):** de cada cinco peças, no máximo uma pede algo, e essa pede uma coisa só, com o caminho dito na peça e na bio. Antes de cobrar conversão do conteúdo, conferir se o caminho existe e funciona no celular.
- **Correção do back-test (leitura do sistema, não dele, 03/11/2026):** "a peça de venda sempre alcança menos" vale quando o pedido custa algo a quem vê. Quando o que se pede é grátis e já desejado pela base (ingresso grátis com prazo, link de retirada), o pedido é o próprio valor e pode alcançar mais que a peça de marca: o Reels de lote grátis do 4 Anos teve mais alcance e compartilhamento que o save the date (`validacao.md`, caso 1). Nesses casos, não descontar alcance pelo pedido; o que decide é o pedido aparecer no primeiro segundo e o caminho até a retirada.

#### S13 — Um a um: comunidade, ex-cliente e abordagem direta (51 vídeos)
- **Pergunta:** o que eu faço com quem já reagiu, e enquanto o conteúdo não traz demanda sozinho?
- **Método:**
  1. Views sem venda indicam que a audiência sente que você não está com ela (V0miJA_uz_k [00:02] [09:38]).
  2. Responder todo comentário e DM de fã real, inclusive os antigos, sem terceirizar fingindo ser você (iLmDUuKuGn4 [09:25]; AGofxM7xM2A [27:02]); no Instagram, os comentários são o "social" que sobrou (Ehp0Rjl5wf4 [00:34]).
  3. Com poucos seguidores, a live pequena deixa ir fundo com cada um (Q7mhzMOA1Go [13:09]; YTPEgJGp0HY [05:58]).
  4. Fazer em volume o gesto que não escala: ligar para ex-cliente só para agradecer, sem buscar venda; mimo ligado ao que a pessoa gosta (Sio8lkFXiMY [20:48]; 6IiNBOXnlZk [04:55]; 99bwA2ZbVlo [01:40]); filmar a ação física e transformar em conteúdo (rYwO2aSzvNE [08:54]).
  5. Abordagem direta em volume e personalizada: olhar o perfil alguns minutos, nunca pedir na primeira mensagem, oferecer valor; 7.000 contatos, não 7 (VBaP-e-hYCA [05:35] [06:08]; ODodsc3jmno [17:09]).
  6. Sem cliente: mandar vídeo pessoal a todos os contatos pedindo indicação, não contratação (Sxfp-g4alNU [07:09]; cYHiaPN5pJA [02:46]).
  7. Podcast e palco: convidar quem você quer conhecer é a melhor versão da ligação fria (eoLg14LEFVQ [26:34]; 3ags3zIWOBs [03:19]).
  8. Comentar com qualidade em posts que estão indo bem no seu tema (uWyEjctLtY4 [02:49]; YH_SOcajo7g [05:58]).
  9. Usar o digital como porta de entrada para o presencial ("gateway drug to IRL"): pela teoria do haltere, quanto mais IA e digitalização, maior o apetite por encontro real; convidar direto em vídeo 6–8 pessoas a cada duas semanas para jantar, clube de corrida ou evento físico (-lMZ1CHH6-4 [13:47] [33:23] [41:58]; zdjXvH3_u-Q [00:45] [02:47] [06:07]).
- **Conta:** prospecção por volume (K19); mercado restante (K20); ex-clientes (K21); comentários (K22).
- **Quando não vale:** responder tudo só até virar matematicamente impossível (YH_SOcajo7g [06:30]); o retorno do gesto é indireto e atrasado, e o caso dele é a melhor história entre várias tentativas (99bwA2ZbVlo [04:25]); parte dos ex-clientes não gosta de você (Sio8lkFXiMY [25:13]); DM para marca é divertido para ele, não para todo mundo (18lZjngSsAw [16:05]).
- **Evidência:** V0miJA_uz_k [00:02]; iLmDUuKuGn4 [09:25]; Q7mhzMOA1Go [13:09]; Sio8lkFXiMY [20:48]; VBaP-e-hYCA [05:35]; ODodsc3jmno [17:09]; -lMZ1CHH6-4 [33:23] [41:58]; zdjXvH3_u-Q [04:44] [06:07].
- **Tensão:** com 10–45 mil DMs por dia ele usa IA para resumir e analisar sentimento (AGofxM7xM2A [27:02]; X4tgfKUPVrI [39:40]), o que relativiza o "não terceirize"; "publique e deixe a demanda vir" (CFRVzBMAqtA [21:59]) no mesmo vídeo que manda fazer DM [07:39].
- **Versão mínima (1–5 pessoas):** um bloco curto por dia para responder comentário e DM com nome e assunto, e uma lista de gente que já esteve com a frente (quem foi a evento, ex-aluno, ex-cliente) para um contato pessoal por semana, sem pedir nada.

#### S15 — Marca é o que fica; toda frente é uma pequena empresa de mídia (53 vídeos)
- **Pergunta:** o que me protege quando tecnologia, IA e concorrente maior comoditizam tudo, e estou fazendo programa ou comercial?
- **Método:**
  1. Tudo vira commodity, menos marca; quem vende só por CAC e LTV será copiado (rYwO2aSzvNE [18:13]; bQmcuDtp9yw [40:08]).
  2. Com IA e agente intermediando a compra, quem está no meio cobra pedágio, e só a marca pedida pelo nome escapa (DlNAM0M4WNE [01:08]; PSEBZmO7oos [02:43]; OQwHXDgKaT8 [18:09]).
  3. Produto antes do marketing: marketing bom só expõe produto ruim mais rápido (IjBOnKfX3sk [24:26]; -b0qT0C-1CE [12:59]).
  4. Fazer programa, não comercial: o grid não é anúncio de revista nem do Super Bowl (6IiNBOXnlZk [04:55]; 78C3TNRbVyY [29:59]); marca é centrada no consumidor, não "autêntica" (CrCFYUX0Dfk [03:20]).
  5. Decidir criativo pelo comportamento do consumidor, não pela opinião da sala: lançar é saber, debater é chutar (umoG3CRYgJ0 [07:20]; MWVq5zpjgaA [09:35]); debater conteúdo custa mais que postar (78C3TNRbVyY [31:06]).
  6. Relevância para vários grupos com uma mensagem-mãe e execuções diferentes (umoG3CRYgJ0 [01:42]); consistência "on brand" era certa para a mídia de 1950–1990 (umoG3CRYgJ0 [01:09]).
  7. Ficar calado na internet é má decisão estratégica mesmo sem motivo comercial imediato (n-vRG1nUnJM [00:02]).
- **Conta:** orçamento 20/80 (K5); mídia sobre criativo ruim (K6).
- **Quando não vale:** "dizer que algo é a única coisa já não é verdade", precisa do básico financeiro (0OuXdCXxOl4 [03:57]); quem desconfia de branding tem razão parcial, é cinza e demora (ojfFp_kq3uQ [01:43]); ser relevante para muitos tem custo de parecer fora da marca (ojfFp_kq3uQ [19:30]).
- **Evidência:** rYwO2aSzvNE [18:13]; DlNAM0M4WNE [01:08]; IjBOnKfX3sk [24:26]; 6IiNBOXnlZk [04:55]; umoG3CRYgJ0 [07:20]; n-vRG1nUnJM [00:02]; zdjXvH3_u-Q [03:23] [04:00].
- **Viés:** "toda empresa é uma empresa de mídia", 20% do orçamento em produção e colecionável no produto são o que VaynerMedia e VeeFriends vendem (Parte 1).
- **Tensão:** "seguidor não importa" contra "só a marca é defensável", e marca pressupõe acúmulo (diNff-eQo7A [05:28]); "sales is what you do when you're not good at branding" (fwOLZKyJ-Ik [09:18]) contra o entusiasmo por live shopping, que é venda pura.
- **Versão mínima (1–5 pessoas):** a pergunta de marca vira uma frase por frente que diz o que ela é e por que alguém a pediria pelo nome, relida antes de cada série de posts. O que não reforça essa frase precisa de outro motivo para sair.

#### S16 — Vender ao vivo: só se couber no que a frente vende (53 vídeos)
- **Pergunta:** vender ao vivo serve para esta frente agora, em que plataforma, e como sei se funciona?
- **Método:**
  1. Filtrar pelo que se vende: serviço vende mal ao vivo, item físico vende (3ags3zIWOBs [26:48]; qD1CsMWJyQY [15:49]; Sio8lkFXiMY [42:04]); e pelo gosto de quem vende, "DNA de venda" (nEI9xrI0_7Y [05:29]; _TbNM_9juMw [00:01]).
  2. Separar descoberta de audiência própria: TikTok Live aparece para quem não te segue; Whatnot só mostra a quem você leva (JNrrTU2ePbo [02:45]; spzSmr_M4Rs [00:36]).
  3. Levar a própria audiência: avisar os contatos um a um com o link na véspera, sorteio anunciado, DM a cada comprador durante a live, clipes da live nas outras redes (ru4Q-HvRfTc [12:06]; OQwHXDgKaT8 [33:25]; spzSmr_M4Rs [01:42]).
  4. Medir o tamanho da live pela proporção dos seus seguidores, não em absoluto (OQwHXDgKaT8 [33:25]).
  5. Vender com educação e entretenimento, produto fixado na tela enquanto ensina, lembrete a cada ~20 min (rsiLl1_6-yA [02:44]; YTPEgJGp0HY [31:48]).
  6. Antes do apresentador, atendimento e cadeia (estoque, entrega, devolução) (uMFT-leyKnc [09:57]).
  7. Toda live é dia de produção: recortar os melhores 40 s (PW8dS-UnYkg [02:16]).
  8. Julgar depois de 150 lives de 2 h (e-6WApR1sGM [07:39]); se vende por hora, escalar horas (uhxwGDczaRo [01:37]).
- **Conta:** live × anúncio (K15); receita por hora de live (K16); margem por item ao vivo (K17); proporção da live (K18); perda ao mandar para fora (K26).
- **Quando não vale:** serviços ainda não (rsiLl1_6-yA [01:41]; pXF2KzGQovk [41:48]); álcool não pode nos EUA (rsiLl1_6-yA [03:16]); imóvel não, até haver raio (spzSmr_M4Rs [14:17]); quem tem medo de câmera trava (69ZS60GXpL8 [01:47]); desconto mais 11% de taxa inviabilizam serviço (3ags3zIWOBs [26:17]); "estamos muito cedo" (spzSmr_M4Rs [04:26]).
- **Evidência:** 3ags3zIWOBs [26:48]; qD1CsMWJyQY [15:49]; ru4Q-HvRfTc [12:06]; OQwHXDgKaT8 [33:25]; uMFT-leyKnc [09:57]; e-6WApR1sGM [07:39]; -lMZ1CHH6-4 [45:17] [46:36]; zdjXvH3_u-Q [04:00].
- **Viés:** a linha mais moldada pelo que ele vende (Parte 1). Das 51 aparições, a maioria sai de dentro de uma live dele vendendo VeeFriends.
- **Tensão:** "todo negócio deveria ser varejista via social shopping" (-b0qT0C-1CE [25:43], dez/2024) e "não existe categoria que não venda em live" (GihIvrqLA3Y [16:39], fev/2026) contra "só item físico" (CFRVzBMAqtA [28:05]) e "serviços ainda não" (rsiLl1_6-yA [01:41]) no mesmo mês.
- **Versão mínima (1–5 pessoas):** só entra se a frente tiver produto físico com margem para pagar taxa de plataforma (merch, bebida, item de coleção) e alguém que goste de vender ao vivo; nesse caso, uma live por semana anunciada aos contatos, julgada depois de um número de lives fixado antes. Para serviço e para ingresso grátis, a live é conteúdo e comunidade, não loja.

#### S19 — B2B, serviço e setor regulado (13 vídeos)
- **Pergunta:** se quem compra é empresa, ou se o que vendo é serviço que exige confiança, onde e como faço conteúdo?
- **Método:**
  1. Postar todo dia no LinkedIn, vídeo e opinião real sobre o seu setor; ele o compara ao Facebook de 2012 (zeRhuSXS3bc [03:55]; IjBOnKfX3sk [20:32]).
  2. Anunciar segmentado em cima do que funcionou (cargo, funcionários das empresas-alvo) e fazer abordagem direta aos decisores; quem recebe a mensagem fria clica no seu rosto e vê o conteúdo (uxF24GFhxlg [30:22]; JNrrTU2ePbo [17:08]).
  3. Conteúdo "não me contrate": ensinar quando o cliente não precisa de você; "the number one way to do business is trust" (Sxfp-g4alNU [11:34] [12:44]; pH5lYq1KJLc [04:28]).
  4. Setor regulado: compliance atrasa o post, não impede o conteúdo; produzir adiantado com a defasagem contada (sucTHezI2Jw [18:44]; qUeh0gyiQnw [55:04]).
  5. Não fazer afirmação que não pode fazer (0WoNQp3emhc [45:21]).
- **Conta:** compliance (K29).
- **Quando não vale:** B2B é mais venda que marketing (Qac6E9be7mE [01:48]); empreiteiro pequeno não fica no LinkedIn o dia todo, mas tem que testar (zeRhuSXS3bc [24:57]); B2B tem 3 a 5 plataformas úteis, não 7 a 10 (78C3TNRbVyY [18:12]).
- **Evidência:** zeRhuSXS3bc [03:55]; uxF24GFhxlg [30:22]; Sxfp-g4alNU [11:34]; pH5lYq1KJLc [04:28]; sucTHezI2Jw [18:44]; qUeh0gyiQnw [55:04].
- **Versão mínima (1–5 pessoas):** para serviço vendido a empresa, o canal é o perfil pessoal de quem vende, com uma peça por semana que ensina algo que o cliente faria sozinho; a abordagem direta aponta para esse perfil.

### G. Quem faz, e a ferramenta nova

#### S17 — Tecnologia e plataforma nova: usar antes de opinar (46 vídeos)
- **Pergunta:** como não ficar para trás numa onda de tecnologia ou plataforma sem fingir que sei, e sem largar o que já dá dinheiro?
- **Método:**
  1. Baixar e usar no dia em que aparece; só falar em profundidade do que praticou (cMQVNT2an5g [05:02] [08:50]).
  2. Orçamento de horas: 1 hora por dia de IA (lT4qPFs_qRo [06:19]; jZ2V1IeObiE [01:10]) ou 50–100 horas em 6 meses (OQwHXDgKaT8 [01:41]).
  3. Usar a própria IA para aprender IA, por voz e com contexto, não como buscador (qajArCH2yvE [02:48]; KWJaESBbgm8 [02:13]); calibrar a confiança testando em assunto que você domina (X4tgfKUPVrI [27:31]).
  4. Perguntar à IA todo o operacional antes de perguntar a uma pessoa; "não sei como" deixou de ser desculpa (ZoLFRqwT4vU [10:33]; 30KtDTAv6hw [18:54]).
  5. Não se prender a contrato longo de ferramenta: o líder muda toda semana (4RfG3I4pANM [09:54]); não pagar ferramenta externa de IA para social, ela vem embutida na plataforma (X4tgfKUPVrI [34:00]).
  6. "E, não ou": IA e gente, não IA no lugar de gente (t6hw_llkIAc [17:36]; aP7msE4tJqU [03:48]).
  7. Diante do novo, "talvez" com aposta pequena que se pode perder, nunca "não" por reflexo (RTRWfj2yka4 [08:43] [13:02]; PSEBZmO7oos [09:46]).
- **Quando não vale:** quem já fatura deve quadruplicar o que gerou dinheiro antes de buscar ferramenta nova (t6hw_llkIAc [59:22]); pequeno negócio só adota quando a dor chega (bQmcuDtp9yw [37:57]); ele mesmo é raso em IA (cMQVNT2an5g [04:30]); a aposta tem de ser de quantia que se pode perder (RTRWfj2yka4 [13:37]).
- **Evidência:** cMQVNT2an5g [05:02]; lT4qPFs_qRo [06:19]; qajArCH2yvE [02:48]; 4RfG3I4pANM [09:54]; X4tgfKUPVrI [34:00]; t6hw_llkIAc [59:22]; -lMZ1CHH6-4 [37:12] [39:19]; hk9wTQAWhFY [00:41] [05:17].
- **Tensão:** começando hoje, gastaria horas em ferramenta de IA e não em estudar thumbnail (t6hw_llkIAc [01:09]), e no mesmo vídeo manda não pular para ferramenta nova [59:22]; em ago/2025 trocaria toda a pregação de social por 1 h/dia de IA para profissionais de serviço (0WoNQp3emhc [13:27]).
- **Versão mínima (1–5 pessoas):** ferramenta nova entra resolvendo um gargalo de produção que existe (cortar, legendar, traduzir, responder), testada numa semana e comparada com o jeito atual; recurso novo de plataforma, testar cedo porque a plataforma empurra.

#### S18 — Quem faz o social, e como julgar quem faz (32 vídeos)
- **Pergunta:** eu entendo o bastante para julgar quem vai fazer por mim, e com que régua?
- **Método:**
  1. O dono aprende a plataforma antes de delegar: horas de estudo, rodar o anúncio você mesmo uma vez (zeRhuSXS3bc [05:40]; e07AGICvnds [05:26]); só terceirizar conteúdo se entende o suficiente para avaliar (IWuVEcQexWo [45:52]).
  2. Não assumir que o jovem da família sabe: é uma das habilidades mais difíceis (OQwHXDgKaT8 [07:16]).
  3. Julgar pelas views orgânicas que o conteúdo da pessoa gera para você contra o seu baseline (OQwHXDgKaT8 [13:49]; 0WoNQp3emhc [58:26]); baseline de 30 dias se a conta nunca postou (0WoNQp3emhc [58:58]).
  4. Pagar para fazer, não para consultar (0WoNQp3emhc [58:26]); julgar quem aconselha: praticante ou comentarista? (cMQVNT2an5g [08:17]; OQwHXDgKaT8 [50:30]).
  5. Contratar primeiro para o que você não gosta de fazer; burnout de criador vem de não contratar alavanca (rweBX3sO_8c [17:12] [22:33]).
  6. Quem ganha dinheiro com conteúdo deve contratar redator, não só cinegrafista (yHjHVG6mBg0 [10:34]).
  7. Contratar é chute, demitir é saber; exigir cláusula de saída de 30 dias da agência (TjdPqUI6Vjs [18:16]).
  8. Criador contratado é mídia: comprar pelo preço da atenção e pela consistência do tema, nunca por seguidor; mirar 100–500 mil, que ainda leem DM (umoG3CRYgJ0 [17:57] [19:37]; 3SYLhvqeEMU [11:33]).
- **Conta:** avaliar quem faz (K4).
- **Quando não vale:** in-house é bom para quem sabe social; o problema é o sistema (qFeu2oF1A-o [30:16]); contratar não basta, tem de contratar certo e aprender a ser chefe (rweBX3sO_8c [24:52]); quem se aposenta em 5 anos pode descontar o discurso (zeRhuSXS3bc [18:56]).
- **Evidência:** zeRhuSXS3bc [05:40]; IWuVEcQexWo [45:52]; OQwHXDgKaT8 [07:16] [13:49]; 0WoNQp3emhc [58:26]; rweBX3sO_8c [17:12]; umoG3CRYgJ0 [17:57]; hk9wTQAWhFY [02:42] [03:22].
- **Viés:** a valorização do profissional e o "pague para fazer" coincidem com o serviço da agência (Parte 1).
- **Versão mínima (1–5 pessoas):** quem posta pela frente (freela, sócio, voluntário) é julgado pela média de views orgânicas das peças dele contra a média das 10 anteriores à entrada dele, depois de um número de peças combinado; o dono publica pelo menos uma vez por mês com as próprias mãos para não perder o contexto.

---

## Parte 4 — As contas

Fórmulas que ele usa, com o exemplo que ele dá. ✓ marca as que têm todos os números para um script reproduzir; essas rodam em `.claude/skills/conselheiro-social-media/contas.py`. Contas de convidado (o "10 vídeos, 2 melhores, 10 mil contra 200" do Neil em j7v79rGV7G8 [01:41], os números de live do CEO do QVC em uMFT-leyKnc) ficam de fora porque não são `[A]`. Onde a aritmética dele não fecha, está dito e a calculadora faz a conta certa; o número dele não foi copiado.

Ele quase nunca faz conta de negócio completa. A maior parte do que segue é razão simples (peça contra média, espectador contra seguidor) e ilustração. Os valores estão em dólar, como ele dá; a calculadora aceita qualquer moeda.

| # | Conta | Fórmula | Exemplo dele | Fonte | ✓ |
|---|---|---|---|---|---|
| K1 | Volume soma chances | views totais = peças × views médias | 1 vídeo de 8 mil contra 3 de 8 mil = 24 mil | rYwO2aSzvNE [40:21] | ✓ |
| K2 | Tentativas por ano | tentativas = frequência × períodos | um post por semana fora da curva = 52 tentativas no ano. A "presença total" de 3 peças/dia × 7 plataformas × 15 anos (e07AGICvnds [42:05]) ele não multiplica; dá 114.975 peças, outra escala | iITqZVtzbl8 [10:27] | ✓ |
| K3 | Sobre-indexar contra a média | razão = views da peça ÷ média da conta | 50 posts a 80 views, o 81º a 8.000 = 100×; B2B: média 500, uma peça a 47.000 = 94× (78C3TNRbVyY [25:32]); consumo: média 800, uma a 57 mil = 71× (VMumHwVEfFs [14:16]). Ele nunca dá um limiar numérico: o critério é "muito acima da média" | _TdzXnYJuSY [11:44] | ✓ |
| K4 | Avaliar quem faz | mesma razão de K3, com o baseline da conta antes da pessoa | baseline de 100 views; profissional que traz 40.000 = 400×; a filha que traz 80 = 0,8×; conta que nunca postou, baseline de 30 dias (0WoNQp3emhc [58:58]) | OQwHXDgKaT8 [14:21] | ✓ |
| K5 | Orçamento 20/80 | criativo orgânico = 20% do marketing; os 80% amplificam o vencedor | marca de US$ 100 mi deveria pôr US$ 20 mi e põe US$ 500 mil (0,5%); ele diz que o número é inventado | _OXhYJDG1B0 [10:57] [13:46]; eoLg14LEFVQ [15:32] | ✓ |
| K6 | Mídia sobre criativo ruim | total = produção + mídia | 4 peças "no chute" + US$ 8 mi de mídia = perder US$ 10 mi; a produção implícita é US$ 2 mi, os mesmos 20/80 de K5 | 3YiaidPLsnE [04:29] | ✓ |
| K7 | Custo por mil views (e views por real) | CPM = custo ÷ views × 1.000; views por unidade de dinheiro = 1.000 ÷ CPM | 40 mi de views = US$ 2 mi de mídia "antigamente" → CPM implícito de US$ 50; Super Bowl, US$ 8 mi por 130 mi de pessoas → ~US$ 62 por mil, que ele chama de "a melhor compra de mídia do mundo" (QP09WB_ESFs [18:53]); banner a US$ 3 de CPM é "lixo" (eoLg14LEFVQ [32:41]). O CPM sozinho não decide: ele compra atenção vista, não impressão | 5qFhlG5TNMg [01:39] | ✓ |
| K8 | Proporção dar/pedir | % de pedido = tempo (ou peças) de pedido ÷ total | 95/5 (Bz2UQzxZnyU [60:32]); depois de 4 mil conteúdos para os outros, três pedidos para si = 0,075% (Bz2UQzxZnyU [62:11]); live de 4 h com "3h52 de conselho e 2 min pedindo" (uxF24GFhxlg [13:18]): **a soma não fecha**, 3h52 + 2 min = 3h54, faltam 6 min; o pedido é 2 ÷ 240 = 0,8% | Bz2UQzxZnyU [60:32] | ✓ |
| K9 | Compras por mil views | compras ÷ views × 1.000 | 110 mil views com 400 compras = 3,6 por mil, melhor que 800 mil–1 mi de views sem venda (Bz2UQzxZnyU [59:28]); 100 views com 3 clientes = 30 por mil; viral de 17 mi com PS e 6 clientes = 0,00035 por mil | ODodsc3jmno [28:04] [29:10] | ✓ |
| K10 | Amostra mínima | peças até julgar ÷ ritmo = semanas; lives × duração = horas | cem posts em seis meses = ~3,8 por semana (pXF2KzGQovk [04:28]); 150 lives × 2 h = 300 h (e-6WApR1sGM [07:39]); 12 posts não é teste, faça mais 200 (Q7mhzMOA1Go [08:08]) | Ehp0Rjl5wf4 [03:52] | ✓ |
| K11 | Peças a partir de um pilar | peças = pilares × cortes; tempo extra = peças × plataformas extras × 2 min | programa ao vivo 3–4 vezes por semana × 19 cortes = 57–76 cortes por semana; publicar em mais uma plataforma custa 2 min (HPNMn1Qd16c [29:45]); podcast, 25–40 cortes por episódio (Sio8lkFXiMY [32:20]); 7 posts por dia tirados de 1–3 vídeos (OQwHXDgKaT8 [25:11]) | HPNMn1Qd16c [29:12] | ✓ |
| K12 | Tempo do dono em conteúdo | % = horas de conteúdo ÷ horas de trabalho | 5–6 h de 45–52 h por semana (~10–13%, ele diz ~10%) → dobrar para 20% = 9–10 h | j7v79rGV7G8 [27:23] | ✓ |
| K13 | Tempo de feed liberado | livre = consumo atual − consumo necessário | 3 h de rolagem contra 30 min necessários = 2h30 = 45 min de treino + 1h45 de negócio | 0H5OQSNV6U8 [23:53] | ✓ |
| K14 | Anúncio local em raio | verba por raio, sem fórmula | US$ 50 em 5 milhas (zeRhuSXS3bc [14:33]); US$ 25 em 10 milhas como piso (0WoNQp3emhc [01:09]); US$ 100 por semana em 10 milhas (ru4Q-HvRfTc [00:01]); US$ 150 em 25–40 milhas (WmIx-3VDRj4 [11:40]). O raio muda sem critério além de "quanto você topa dirigir" | SzcU1gX3eRg [06:36] | |
| K15 | Live × anúncio | razão = venda na live ÷ venda estimada com o melhor anúncio | US$ 40 mil em 2 h de live contra ~US$ 3 mil com o melhor anúncio não-live = ~13× (a estimativa dos 3 mil é dele, sem teste) | Jw3NVMHll8w [02:45] | ✓ |
| K16 | Receita por hora de live | receita ÷ horas; projeção = horas × receita por hora | 1h30 por dia ≈ 10 h/semana ≈ 40 h/mês para US$ 10 mil = US$ 250/h; 100 h/semana com apresentadores, se a receita por hora se mantivesse, = US$ 25 mil/semana. Ele arredonda 45 h para 40 e supõe que a hora contratada vende igual à da dona | uhxwGDczaRo [01:06] [01:37] | ✓ |
| K17 | Margem por item ao vivo | lucro = preço − custo − preço × taxa da plataforma | "compre por 5 o que ninguém vende por menos de 9" = 4 de margem bruta (gcQtaeUIR6Y [02:47]); flip de US$ 20 → US$ 50 (69ZS60GXpL8 [01:12]); taxa do Whatnot 11% (8HuHWwngWSM [08:25]), TikTok Shop ~8% + ~3% (Jw3NVMHll8w [03:54]). Ele não desconta a taxa nas contas de margem; com 11%, o item de 5→9 deixa 3,01 | gcQtaeUIR6Y [02:47] | ✓ |
| K18 | Proporção da live | espectadores ÷ seguidores | ele: 300 na live com 55 mi de seguidores (0,0005%); ela: 18 com 8–9 mil (~0,2%), "já é sucesso" | OQwHXDgKaT8 [33:25] | ✓ |
| K19 | Prospecção por volume | respostas esperadas = contatos ÷ (contatos por sim) | 7.000 contatos, precisa de 1 em 180–250 → 28 a 39 sins | ODodsc3jmno [16:37] [17:09] | ✓ |
| K20 | Mercado restante | restante = mercado − contatados | 30 ligações num mercado de 200 mil empresas: "liga pra mais 199.900". **A conta não fecha:** sobram 199.970. O argumento (você mal começou) não muda | IjBOnKfX3sk [36:14] | ✓ |
| K21 | Ex-clientes que indicam | indicações = ex-clientes contatados × 0,2 | ligar para quem trabalhou com você só para agradecer: 2 em 10 respondem com indicação | 6IiNBOXnlZk [04:55] | ✓ |
| K22 | Comentário como presença | 90 comentários por dia × "dois centavos" = US$ 1,80 | a "estratégia de US$ 1,80": comentar com qualidade 90 vezes por dia | YH_SOcajo7g [05:58] | ✓ |
| K23 | Comunidade paga (improviso) | receita = assinantes × preço; conversão implícita = assinantes ÷ views | 1.000 × US$ 2 = US$ 2.000/mês, caindo para 1.300 sem alimentar (RF2AD_kk7Qs [67:30]); vídeo de 13 mi de views → guia a US$ 4/mês → US$ 900/mês, ou seja, 225 assinantes, 0,0017% das views (RF2AD_kk7Qs [43:03]). Ele avisa que é improviso, e é episódio de pitch da Stan | RF2AD_kk7Qs [67:30] | ✓ |
| K24 | Pré-venda local | receita = preço × reservas | caso de plateia que ele usa como prova: US$ 699 por garagem × 16 garagens num mês via anúncio local = US$ 11.184; regra dele: pré-vender a temporada antes de largar o emprego | VBaP-e-hYCA [21:54] [25:46] | ✓ |
| K25 | Gesto que volta | custo do gesto contra o pedido que veio depois | pedido de US$ 100 com ~US$ 39 de margem + camisa de ~US$ 400 → pedido indicado de US$ 6.000 um mês depois. Sem a margem do pedido de 6 mil não dá para fechar o retorno; e é o melhor caso entre várias tentativas (99bwA2ZbVlo [04:25]) | 99bwA2ZbVlo [02:47] [04:56] | |
| K26 | Live: gente nova e perda ao mandar para fora | % novos = novos ÷ presentes; perda = 1 − depois ÷ antes | a cada ~40 min, ~100 de 1.000 na live nunca o viram (~10%) (t6hw_llkIAc [54:30]); ao mandar "vai pro site", a live caiu de 1.000 para 600 (−40%) (t6hw_llkIAc [61:32]); Instagram Live notifica seguidores e cai de 100 para 12 (rweBX3sO_8c [08:39]) | t6hw_llkIAc [54:30] | ✓ |
| K27 | Tempo liberado pela IA | livre = tempo antes − tempo depois; trabalhos extras = livre ÷ tempo depois | designer: 4 h → 7 min = 3h53 livres "ou 70 clientes a mais". **A conta não fecha:** 233 min ÷ 7 min = 33 trabalhos a mais no mesmo bloco de 4 h | THiTLWXLGbs [07:08] [07:40] | ✓ |
| K28 | Custo do clique | custo por lead antes × depois | AdWords de US$ 4 → US$ 18 por lead (umoG3CRYgJ0 [10:11]); Shorts diário derrubaria o CAC do Google de US$ 219 para US$ 113 em 6 meses (zeRhuSXS3bc [21:39]), afirmação sem base mostrada | umoG3CRYgJ0 [10:11] | |
| K29 | Compliance | defasagem de produção = tempo máximo de aprovação + folga | aprovação de 3 a 9 dias → produzir com 9–11 dias de antecedência e postar todo dia mesmo assim | sucTHezI2Jw [18:44] | |
| K30 | Preço por nãos | subir até juntar 7 a 10 nãos | palestra de US$ 5 mil a teto de US$ 25 mil, recusas a 30, 35 e 40 mil. É conta comercial; detalhe no `/conselheiro-comercial` | DlNAM0M4WNE [09:29] | |
| K31 | ROAS e criativo novo | sem fórmula | anúncio bom até ~US$ 10 mil/mês, depois metade do retorno → resposta é 50 vídeos e imagens novos, não ajuste de lance | e-6WApR1sGM [00:33] [01:06] | |
| K32 | Time de marketing | % do faturamento em marketing → pessoas | empresa de US$ 50 mi, 8–9% em marketing → 4 a 7 pessoas (quem filma e edita, um líder cobrável, community manager, pessoa de ideias). Não transpõe (Parte 6) | X4tgfKUPVrI [35:05] | |

Números que ele cita mas que não sustentam conta: a Wine Library de 3 (ou 3,8, ou 4) para 50, 60 ou 65 milhões (Parte 1); "habilidade de 7,8 para 8,8 dobra a receita de US$ 2 para 4 mi" (rYwO2aSzvNE [30:26]), sem medida da nota; conta nova com 8,2 mi de views contra 300 mil na principal (aCw9gmDlDtc [01:39]), um caso só, usado como regra; o Facebook com vídeo de 1 segundo alcançando ~100 mil contra ~8 mil como foto (Kw1x1yRMpW4 [10:05]), tática datada (Parte 8); "em 24 meses um único post orgânico vai superar em leads tudo o que o funil fez" (OQwHXDgKaT8 [25:47]), previsão; o caso pet care de US$ 30 mil para 250 mil com 15 posts por mês (ru4Q-HvRfTc [04:22]), sem isolar o que causou.

---

## Parte 5 — Contradições, mudanças de opinião e números que mudam

Use isso para não aplicar uma frase dele fora da data ou do contexto em que ela vale.

**Mudanças que ele declara**

- **Teste de criativo.** Antes do iOS 14.5: teste A/B com mídia de US$ 50, 100, 500; depois, o teste é o orgânico (IjBOnKfX3sk [21:39], nov/2024). A era do "teste ABCD com CAC/LTV" do Facebook de 2015–17 acabou (X4tgfKUPVrI [05:27], dez/2025; 83r8orCLOyg [09:30], set/2026). Lembrado pelo convidado: em 2018–19 ele dizia "era de ouro dos anúncios sociais, gaste" (sDin-3lMSXI [20:16]).
- **Conta nova.** "Há 5 anos era o pior conselho, hoje é o melhor" (yHjHVG6mBg0 [35:19], mar/2026; iq5VjE31Eig [00:34], jul/2026). Em mar/2025 ainda mandava pessoa física postar na principal (HIJdb-EiNzY [11:04]).
- **Nicho.** Do Crush It (escolher um nicho de paixão e insistir) para "poste curiosidades fora do nicho" e "economia do aleatório" (-9iDW7Zgv1Q [04:24], set/2025; RF2AD_kk7Qs [37:33]).
- **Documentar.** "Document, don't create" com dispersão o fez perder no YouTube longo; anuncia "produce with purpose" para 2026 (AGofxM7xM2A [15:05], ago/2025).
- **Consistência de marca.** "On brand" era certo para a mídia de 1950–1990; hoje, execuções diferentes por segmento (umoG3CRYgJ0 [01:09], out/2025).
- **Live shopping para serviço.** "Para tudo, inclusive serviço" (j7v79rGV7G8 [19:10], abr/2025) → "serviço, como a VaynerMedia, não funciona" (qD1CsMWJyQY [15:49], jul/2025).
- **IA acima de social.** Em abr/2025 se diz raso e fala só do macro (cMQVNT2an5g [04:30]); em ago/2025 trocaria toda a pregação de social por 1 h/dia de IA para profissionais de serviço (0WoNQp3emhc [13:27]).
- **LinkedIn.** Há 6 meses vídeo ruim tinha view porque a plataforma queria dado de vídeo; agora favorece imagem (78C3TNRbVyY [22:15], abr/2026).
- **O próprio livro de 2013.** Mais de 80% do Jab, Jab, Jab, Right Hook precisa de atualização (r-ixOxiTUnI [10:39], nov/2024).
- **Hustle.** "Você não está burnt out, levou um soco" (ODodsc3jmno [19:22], jan/2025) → "acho que exagerei nos 20 anos" (e07AGICvnds [43:50], mar/2025); ainda assim manda dobrar para 10–12 h (8egCkXBQNP0 [01:38], fev/2025).
- **Insistir.** "Mr. Never pull the plug" passa a dar teto de 3 anos sem tração (sKAgRXY7ZGU [00:36] [01:11], out/2025).
- **Criativo social de agência.** Admite que o negócio principal que construiu em 15 anos (agência global de criativo social) será totalmente comoditizado em 36–48 meses porque as próprias plataformas farão o criativo; por isso redireciona a produtora Vayner para marketing experiencial (eventos reais) e produção de live shopping, mesmo reconhecendo que a IA também chegará ao live (zdjXvH3_u-Q [03:23] [04:00], nov/2026).

**Mudanças e contradições que ele não marca**

- **Quantidade e qualidade.** "Quadruplique, poste o máximo todo dia" (inv3cuQEIJc [06:45], jan/2025) × "qualidade e quantidade conforme o talento" (6xbaNNxPPqM [14:33], nov/2024) × "quality-quantity ratio, 40 por dia só se consegue" (RqZe-GMU_cE [06:37], 31/08/2026) × "demonizar quantidade é a grande vulnerabilidade" (HPNMn1Qd16c [00:34], 25/09/2026). Leitura útil: o número é o que a pessoa sustenta; a régua que não muda é "mais tentativas do que você faz hoje".
- **Posts por dia, conforme a plateia.** 20–30 para empresa grande (DlNAM0M4WNE [02:49], mai/2025), ~10 B2C e 1–3 no LinkedIn (RJ3ujlMYlus [00:37], mai/2025), 2 por dia mínimo (0WoNQp3emhc [06:45], ago/2025), 8–12 (0H5OQSNV6U8 [06:51], set/2025), 50 (qFeu2oF1A-o [02:43], set/2025), 3 no LinkedIn (MWVq5zpjgaA [16:23], nov/2025), um por dia em sete plataformas (Sio8lkFXiMY [40:59], mar/2026).
- **Seguidor.** "Followers are done" (SzcU1gX3eRg, abr/2025), "social media is fully dead" (pKuOAv1UiPA, jun/2025), "não importam mais, abra outra página" (6IiNBOXnlZk [00:35], ago/2026) → "ainda dão alguma vantagem" (HPNMn1Qd16c [06:40], set/2026; aP7msE4tJqU [01:37], out/2026). E usa os 55 mi como credencial (zqkPBIaIGjQ [01:08]).
- **Live shopping para todos ou só item físico.** "Todo negócio deveria ser varejista via social shopping" (-b0qT0C-1CE [25:43], dez/2024) → "não force porque o Gary está empolgado" (uWyEjctLtY4 [04:28], fev/2025) → "não existe categoria que não venda em live" (GihIvrqLA3Y [16:39], fev/2026) → "serviços ainda não" (rsiLl1_6-yA [01:41], fev/2026) → "imóvel não, falta raio" (spzSmr_M4Rs [14:17], set/2026) → 3 lives por semana no TikTok Live até para negócio local e imóveis com 0 seguidores (-lMZ1CHH6-4 [45:17] [46:36] [49:17], nov/2026).
- **Prazo do live shopping.** 5–20% do For You em 1–2 anos (sDin-3lMSXI [01:04], jan/2025) → grande em 3–4 anos (Qac6E9be7mE [36:01], jan/2025) → janela de 36–48 meses (_RiVvFwZ2sw [20:40], abr/2025) → 30% de todo e-commerce em 15 anos (jKvwdPfJO3Q [04:21], mai/2025) → saturação do Whatnot em ~3 meses (cYHiaPN5pJA [04:29], jul/2025) → tendência maciça de 2027–28 (Ixnnf_Ie50Y [23:24], set/2025) → monstro em 4–5 anos (TjdPqUI6Vjs [38:36], jan/2026). Sem trajetória.
- **Google.** Em risco em 5 anos (IjBOnKfX3sk [21:06], nov/2024) → "dented, não morto" (SzcU1gX3eRg [08:47], abr/2025) → Página Amarela de 1999 com 24 meses até estar em apuros (OQwHXDgKaT8 [41:11], 12/08/2025) → Página Amarela "em 7 anos" (0WoNQp3emhc [11:12], 19/08/2025) → colapso em 36 meses (MWVq5zpjgaA [07:22], nov/2025) → já é a Página Amarela de 2001 (aCw9gmDlDtc [09:55], out/2026) → 5–10 anos (-lMZ1CHH6-4 [03:28], nov/2026). O prazo oscila de 24 meses a 7 anos em uma semana.
- **Facebook.** "O maior de todos e abandonado" (18lZjngSsAw [35:24], nov/2024) → "público de avós" (iITqZVtzbl8 [01:40], fev/2025) → "classic Facebook exploding again" (_RiVvFwZ2sw [18:28], abr/2025) → talvez a plataforma mais importante, 45–80 anos com dinheiro (_TdzXnYJuSY [09:33], jun/2025) → subestimado entre 22–32 anos (Bz2UQzxZnyU [39:09], dez/2025).
- **Threads, com 8 dias de diferença.** "Quente, vá com tudo" (18lZjngSsAw [03:15], 11/11/2024) → "usuários caindo, na prateleira" (rYwO2aSzvNE [49:07], 19/11/2024).
- **Instagram.** Saturado, exige ser "remarkable" (d2KgF5OCKkg [02:44], jan/2026) → "chegou no teto", menos views que há 2 anos (jr9xEtBJs2s [04:59], jun/2026).
- **Mídia só no que sobre-indexou.** Aceito por 10–20% dos clientes (Kw1x1yRMpW4 [16:47], jul/2025) → todos os negócios dele já operam assim (eoLg14LEFVQ [03:26], ago/2025).
- **Marca pessoal.** "Não é pré-requisito, CEO não precisa" (M7gWXHPD414 [01:08], mai/2025) → "o funil definitivo é a marca pessoal" (OQwHXDgKaT8 [23:31], ago/2025) → "único fosso" (L5--2swWZrs [01:39], jul/2026).
- **Medir.** "Meça vendas" (eoLg14LEFVQ [08:01]) contra "quem constrói marca não analisa venda todo dia, mês ou ano" (AGofxM7xM2A [17:18]); "dado contextualiza a ideação, não deixe a matemática decidir" (3YiaidPLsnE [01:44]) contra "decida a próxima peça pelos dados de hoje" (_TdzXnYJuSY [09:01]).
- **Responder todo mundo.** Respondia 7–11 h por dia no Twitter de 2007–2011 e hoje diz que um agente de IA faria (bQmcuDtp9yw [14:10], out/2025), enquanto manda não terceirizar fingindo ser você (AGofxM7xM2A [27:02]).
- **Orçamento 20%: para quem?** "Abaixo de US$ 100 mi de faturamento, mais" (VMumHwVEfFs [13:43]) e "marcas de 100 milhões, mais" (hYQ86zg2DmI [02:10]).
- **Previsão.** "Não faria vídeo de previsão" (GihIvrqLA3Y [08:23]) e prevê números de Substack para a plateia na mesma semana (ZoLFRqwT4vU [08:22]).

**Números que mudam entre vídeos sem ele marcar:** tamanho da VaynerMedia (200, 2.000, 2.500, 3.000, 3.500), Wine Library (3, 3,8 ou 4 → 50, 60 ou 65 mi), posts por dia dele (343, 412, 472; 913–931 com IA, -lMZ1CHH6-4 [06:05]; zdjXvH3_u-Q [05:26]), handles (81 em 10 plataformas, 78C3TNRbVyY [28:20]; "mais de mil até o fim do ano", Sio8lkFXiMY [12:41]), horas de estudo de IA (1 h/dia, 100 de 1.000, 50–100), GMV do Whatnot (US$ 7–12 bi conforme o vídeo, ZoLFRqwT4vU [10:00]; HtbbkA0780c [02:42]), fatia do live no e-commerce chinês (30%, 38%, 40–50%). Fontes na Parte 1 e na Parte 8.

---

## Parte 6 — O que não transpõe para um negócio pequeno

**Maquinaria dele, e a pergunta que sobra**

| Maquinaria | Para que serve lá | Pergunta que sobra |
|---|---|---|
| 343–472 posts por dia, 81 handles em 10 plataformas, "P&H" (78C3TNRbVyY [28:20]) | dar 400 tentativas diárias a uma conta de dezenas de milhões | quantas tentativas por semana a frente faz hoje, e de onde sai uma a mais sem produção nova? |
| 20% do orçamento de marketing em criativo orgânico, 80% amplificando (_OXhYJDG1B0 [10:57]) | realocar orçamento de marca de US$ 100 mi | a frente gasta algum real em anúncio de peça que o orgânico não provou? |
| "Mid funnel": vencedor desce para performance ou sobe para CTV e campanha (VMumHwVEfFs [14:16]) | casar time de criativo com compra de mídia de grande marca | a peça que passou da média recebeu a próxima ação (anúncio, repost, versão nova)? |
| Time de conteúdo de 4–7 pessoas, ~30 só no conteúdo dele (X4tgfKUPVrI [35:05]; UrjU_vNbquM [08:00]) | produção diária em escala | quem filma, quem corta e quem responde, e quanto cada um aguenta por semana? |
| Live shopping no Whatnot e TikTok Shop com cards e colecionáveis | vender VeeFriends para colecionador | a frente tem item físico com margem para taxa, e alguém que gosta de vender ao vivo? |
| Anúncio em raio de 5–40 milhas no Facebook dos EUA | trazer gente de carro até a loja | a que distância as pessoas vêm até o evento ou o negócio, e o anúncio está dentro disso? |
| Influenciador de IA próprio, IP e colecionável no produto | construir o "próximo Pokémon" | existe um personagem, uma série ou um objeto da frente que as pessoas querem colecionar ou repetir? |
| Programa de afiliado do TikTok Shop, Stan Store, comunidade por assinatura | monetizar a audiência de criador | a frente quer monetizar a audiência, ou a audiência serve a outra coisa (retirada, aluno, contratação)? |

**Atenção ≠ negócio, e a frente pode ter o gargalo em outro lugar.** Todo o método dele parte de que o problema é atenção. Em muito negócio pequeno o gargalo é conversão, oferta ou presença, e conteúdo a mais não resolve. Antes de rodar a Parte 3, perguntar se o problema é de conteúdo; se não for, dizer na primeira linha e mandar para a skill certa (`/conselheiro-comercial`, `/conselheiro-gestao`, `/conselheiro-empreendedor`).

**Grátis não é preço zero de esforço.** A tese do "orgânico é a única mídia grátis" esquece que o custo é o tempo de quem produz. Numa frente de 1 a 5 pessoas, o tempo é o recurso que falta; o volume dele só cabe se sai de material que já existe.

**Moeda e plataforma.** As verbas são em dólar e as plataformas são as dos EUA. TikTok Shop, Whatnot e o comportamento do Facebook por idade não foram conferidos para o Brasil. *Leitura do sistema, não dele:* toda tática da Parte 8 que entrar numa resposta precisa ser conferida no Brasil antes.

**Regra de uso:** rodar a pergunta de cada linha do zero para a frente em questão, com os números dela. Citar o vídeo só quando o raciocínio dele acrescenta algo que a pergunta sozinha não dá. Antes de qualquer resposta, o Passo 0; antes de qualquer tática, a data dela na Parte 8.

---

## Parte 7 — Raciocínio de convidados que ele endossa ou contesta

Só os mais úteis para as frentes acima. A posição do Gary vem do trecho `[A]` do mesmo fichamento.

| Convidado | Vídeo | Raciocínio | Posição do Gary |
|---|---|---|---|
| Neil (comunidade Forward) | j7v79rGV7G8 [01:41] | De 10 vídeos, 2 vão melhor; o de 10 mil contra a média de 200 vira anúncio, nem que só mude a legenda e ponha um botão. Retargeting de quem viu o orgânico | Concorda; é a versão para pequeno criador da regra dele de mídia só no vencedor |
| Allison Ellsworth (Poppi) | ojfFp_kq3uQ [12:50] | 80% do orçamento planejado, 20% para momento cultural sem ROI prévio; alcançar público novo fora do feed principal para não chocar a comunidade | Concilia: prefere relevância em escala mesmo parecendo fora da marca (ojfFp_kq3uQ [19:30]) e aceita a saída pelo "Reels only" fora do grid |
| Allison Ellsworth (Poppi) | ojfFp_kq3uQ [32:28] | Fundador que não quer aparecer contrata quem apareça | Contrasta com ele: introvertido não precisa ser o rosto (qFeu2oF1A-o [28:03]) |
| Hosts do Iced Coffee Hour | a7lAxhjFqrc [31:05] | Postar menos e mais especial | Contesta (a média por vídeo sobe, a awareness líquida cai), mas aceita como válido |
| John (fundador da Stan) | RF2AD_kk7Qs [64:49] | Viral sem constância não vira receita recorrente; nos dados da Stan, quem posta todo dia é quem consegue | Concorda ("com o palito de dente, o infoproduto morre"). Viés: ele investe na Stan |
| Anfitriões do Money Buys Happiness | _N4Bxzv_u34 [04:58] | Campanha de dinheiro escondido: 5 mil na lista de SMS e 2 mi de views em 6 semanas; vão "all in"? | Contesta: "campaign energy" traz volume que não sustenta marca; serve como microcomunidade, não como negócio (_N4Bxzv_u34 [10:22]) |
| Apresentadoras do The Burnouts | Bz2UQzxZnyU [54:26] | Bolsa Birkin em Times Square com sorteio por download | Contesta pela pergunta "que usuário isso traz" (Bz2UQzxZnyU [55:32]) |
| Amanda (psicóloga, podcast) | KVg3nJbDvh0 [08:08] | 365 dias seguidos de Facebook Live a partir de 200 seguidores, falando com quem estiver | Concorda; casa com a métrica dele de mover 3 de 4 milhões (KVg3nJbDvh0 [07:37]) |
| Waseem (plateia) | Q7mhzMOA1Go [06:30] | 12 Reels travados em 200 views; troca o formato? | Contesta: 12 é nada, mantenha e acrescente outro, faça mais 200 (Q7mhzMOA1Go [08:08]) |
| Terapeuta com membership (plateia) | t6hw_llkIAc [58:17] | Quer partir para IA com US$ 8 mil de receita | Contesta: quadruplique o que gerou os 8 mil antes (t6hw_llkIAc [59:22]) |
| Participante da live de lousa | t6hw_llkIAc [56:40] | Vendeu 100+ cursos em live com pitch só no fim | Contesta em parte: pitch só no fim perde gente (t6hw_llkIAc [57:44]) |
| Ben (transmissão de esporte escolar local) | 30KtDTAv6hw [48:04] | Anúncio de US$ 500 dentro da transmissão local alcança mais que US$ 500 direto na rede | Endossa e acrescenta: quem pede o serviço traz o patrocínio, peça o dobro do equilíbrio (30KtDTAv6hw [51:24]) |
| Mike Lazerow | pAS56Kw4RVg [08:51] | Social não vende até a relação estar muito próxima, mesmo com CTA e mídia | Só ouve; noutro vídeo sustenta que um TikTok viral vende mais que TV |
| Cineasta argentino (plateia) | ZoLFRqwT4vU [47:43] | Série de rua com 200 views rendeu contrato de US$ 125 mil | Endossa como prova de execução, sem notar que contradiz a régua de views |
| Codie Sanchez | qD1CsMWJyQY [14:14] | Lavanderia de uma unidade grava dentro do negócio ("store studio") | Endossa ("the best studio in the world is the world") |
| Recrutadora B2B (consultoria ao vivo) | Sxfp-g4alNU [10:29] | Um vídeo cru superou a média em 3× | Usa o relato para reforçar "mostre o humano" |

---

## Parte 8 — Táticas de plataforma datadas

Tudo aqui tem validade curta. É o que ele afirma, com a data do vídeo; a maior parte é dos EUA e muda em semanas. Antes de recomendar qualquer item, conferir se ainda vale e se vale no Brasil. Quando ele muda de ideia sobre a mesma plataforma, está marcado.

**TikTok**
- Mudou a distribuição para interesse e o modelo se espalhou para as outras redes (zeRhuSXS3bc [01:10], dez/2024).
- Conta nova sem seguidor pode bater a de 15 mi (aCw9gmDlDtc [01:39], out/2026); o post fora do tema vai primeiro para 12–15 pessoas (We8bJnfGXb4 [01:05], set/2026).
- A IA lê a cidade dita no vídeo e no nome da conta e distribui localmente (iq5VjE31Eig [01:40], jul/2026).
- É a descoberta real da música; A&R vive lá (ZT4kiDO_g7M [07:05], out/2026).
- Mencionar outra plataforma "machuca" o alcance (YTPEgJGp0HY [27:57], dez/2025).
- O próprio time "stinks at TikTok" (qUeh0gyiQnw [63:50], abr/2025).
- Ban nos EUA: administrável (ODodsc3jmno [04:30], dez/2024) → risco nos próximos 90 dias (8egCkXBQNP0 [08:50], fev/2025). **Mudou de tom.**

**TikTok Live**
- A única live com descoberta: entra no For You de quem não te segue (JNrrTU2ePbo [00:01], fev/2025; spzSmr_M4Rs [00:36], set/2026); com poucos seguidores, quase toda a audiência é nova (YTPEgJGp0HY [05:58], dez/2025).
- A partir do ep. 95 o Tea with GaryVee sai do Whatnot para o TikTok Live (30KtDTAv6hw [02:14], nov/2025); ele mira 2 h por dia (t6hw_llkIAc [54:30], fev/2026).
- Mandar o público para fora derruba a live (1.000 → 600); peça compartilhamento (t6hw_llkIAc [61:32]); palavrão pode derrubar o alcance (TjdPqUI6Vjs [23:15], jan/2026).
- Passa a recomendar 3 lives/semana até para negócio local/imóveis com 0 seguidores, apostando no boca a boca indireto (-lMZ1CHH6-4 [46:36] [49:17], nov/2026) — **mudou** frente a "imóvel não, falta raio" (spzSmr_M4Rs [14:17], set/2026).

**TikTok Shop, Whatnot e live shopping**
- Taxas: Whatnot 11% (8HuHWwngWSM [08:25], nov/2024); TikTok Shop ~8% + ~3% (Jw3NVMHll8w [03:54], jan/2025).
- Exigência de seguidores para vender ao vivo no TikTok Shop: 5.000 (8egCkXBQNP0 [08:50], fev/2025) → ~1.000 para live e ~5.000 para loja, "sem certeza" (ru4Q-HvRfTc [11:32], jul/2025) → caiu para muito menos, 90% do Shop é afiliado (UZqi_G5e9l4 [01:07], fev/2026). **Mudou.**
- Whatnot não dá audiência, você leva (8egCkXBQNP0 [08:18], fev/2025; ru4Q-HvRfTc [12:06], jul/2025).
- Produto fixado no rodapé da tela durante a live (rsiLl1_6-yA [02:44], fev/2026).
- Serviços ainda não; álcool não pode nos EUA (rsiLl1_6-yA [01:41] [03:16], fev/2026); imóvel não, falta raio (spzSmr_M4Rs [14:17], set/2026).
- Para quem serve e quando: ver S16 e Parte 5 (o horizonte muda a cada vídeo).

**Instagram**
- Grid irrelevante; conta nova pode ter alcance no primeiro post (SzcU1gX3eRg [01:42], abr/2025); grid é menos de 3% (ojfFp_kq3uQ [24:29], dez/2025) ou menos de 5% do consumo (cCAPi1UKVTA [04:26], out/2026).
- Foto postada como vídeo de 1 segundo alcança mais (uxF24GFhxlg [05:00], nov/2024) → "às vezes inverte" (iITqZVtzbl8 [01:07], fev/2025). **Mudou.**
- Boost de Reels não reduz o orgânico (Ixnnf_Ie50Y [15:09], set/2025) e, no mesmo vídeo, testes de anúncio "bagunçaram o algoritmo" da conta dele (Ixnnf_Ie50Y [22:51]). **Contradição no mesmo vídeo.**
- Comentários são o "social" que sobrou (Ehp0Rjl5wf4 [00:34], out/2025); thumbnail decide o alcance (MWVq5zpjgaA [14:40], nov/2025).
- Hipótese dele: pode estar valorizando carrossel acima de vídeo e vídeo curto acima de longo (YTPEgJGp0HY [30:07], dez/2025).
- "Reels only" fora do grid para alcançar outro público sem chocar a comunidade (ojfFp_kq3uQ [24:29], dez/2025).
- Instagram Live notifica seguidores e o público despenca (rweBX3sO_8c [08:39], mar/2026).
- Saturado, exige ser "remarkable" (d2KgF5OCKkg [02:44], jan/2026) → "chegou no teto" (jr9xEtBJs2s [04:59], jun/2026). **Mudou de tom.**
- Busca por cidade acha criador local (SvL1FbDsZM4 [01:36], ago/2025).
- Stories descartáveis não devem ser contados na cota de conteúdo; só posts de feed com propósito (-lMZ1CHH6-4 [19:45], nov/2026).

**Facebook e Meta Ads**
- O tom sobre o Facebook muda cinco vezes em um ano (Parte 5). O que se repete: público mais velho e com dinheiro, pouca concorrência de criador (_TdzXnYJuSY [09:33], jun/2025; eoLg14LEFVQ [19:54], ago/2025).
- Vídeo de 1 segundo em vez de foto: ~8.000 → ~100.000 (Kw1x1yRMpW4 [10:05], jul/2025), repetido como dica em ago/2025 (AGofxM7xM2A [32:04]).
- Anúncio local em raio: ver K14 (nov/2024 a out/2026).
- ROAS cai com escala e pede volume de criativo, não ajuste de lance (e-6WApR1sGM [00:33], out/2025).

**YouTube e Shorts**
- YouTube é o segundo maior buscador; título explícito para cauda longa (pKuOAv1UiPA [14:15], jun/2025).
- YouTube longo premia produção programática; disperso perde; Shorts segue bom (AGofxM7xM2A [15:05], ago/2025).
- Shorts alimentam o Gemini e as respostas de IA; poste lá o mesmo do Instagram e TikTok (yHjHVG6mBg0 [08:56], mar/2026).
- Thumbnail é a habilidade decisiva (d2KgF5OCKkg [04:54], jan/2026).

**LinkedIn**
- "O Facebook de 2012", quase ninguém posta 1–3 vezes por dia (zeRhuSXS3bc [03:55], dez/2024) → "como o Facebook em 2015" (X4tgfKUPVrI [04:53], dez/2025).
- Funciona por constância de vários posts, não por um post que muda tudo (RJ3ujlMYlus [10:42], mai/2025).
- Post orgânico que chega a 100 views vira anúncio segmentado por cargo (OQwHXDgKaT8 [64:57], ago/2025).
- Passou a favorecer imagem sobre vídeo (78C3TNRbVyY [22:15], abr/2026). **Mudança registrada por ele.**

**Snapchat Spotlight e X**
- Spotlight: muita atenção, pouca concorrência, "vai acordar em 2–3 anos" (18lZjngSsAw [32:41], nov/2024); dito no palco do próprio Snap (83r8orCLOyg [11:08], set/2026), viés.
- X: vai virar forte em vídeo "nas próximas semanas" (rYwO2aSzvNE [35:31], nov/2024); bom para marca, "não tão bom" para venda (rYwO2aSzvNE [36:04]).

**Threads, Pinterest, Substack, streaming ao vivo**
- Threads: "quente" → "na prateleira" em 8 dias (Parte 5).
- Substack e texto longo: em fase de "YouTube 2006" (n-vRG1nUnJM [11:34], set/2026).
- Substack / Beehiiv / LinkedIn / X: Substack com assinaturas pagas (US$ 3,99–9,99/mês) avançando sobre o X, acompanhado de Beehiiv, LinkedIn obrigatório e X long form "em explosão" (hk9wTQAWhFY [00:41] [02:05] [03:22], nov/2026); para negócio local, artigo no Substack + US$ 150 em Facebook Ads num raio de 5 milhas (-lMZ1CHH6-4 [27:52] [28:36], nov/2026).
- Streaming IRL (Twitch, Kick) subestimado para pequeno negócio (SvL1FbDsZM4 [01:05], ago/2025).

**Busca e IA**
- Google: ver Parte 5 (prazo oscila de 24 meses a 7 anos).
- Aparecer em chatbot e agente de IA (SEO, não SEM) (OQwHXDgKaT8 [17:05], ago/2025); "AI SEO" ainda não decifrado (e07AGICvnds [32:47], mar/2025).
- Ferramentas nativas de IA das plataformas devem superar ferramentas externas porque conhecem a propensão de engajamento (4RfG3I4pANM [03:13], jun/2025); não pague ferramenta externa para social (X4tgfKUPVrI [34:00], dez/2025).
- Ferramentas de corte longo → curto citadas em out/2025 (JNmufoaKGl8 [07:08]), com o aviso dele de que "vão mudar".
- Influenciadores de IA: indistinguíveis em 18 meses (pKuOAv1UiPA [08:45], jun/2025); "em 7 anos estará lá" (cuR_kFyT2IA [01:05], out/2025). **Prazos incompatíveis.**
- Óculos substituem o celular em 7–8 anos (IjBOnKfX3sk [40:08], nov/2024), ~6 anos (pKuOAv1UiPA [34:05], jun/2025), 20 anos (_OXhYJDG1B0 [01:38], abr/2025), 10–15 anos (pXF2KzGQovk [09:33], dez/2025). **O prazo oscila sem direção.** A consequência que ele tira (o post grátis acaba quando o celular deixar de ser o aparelho principal) é a única parte estável.
- AEO/GEO (ChatGPT, Claude) teria como fator nº 1 o volume diário de conteúdo social (-lMZ1CHH6-4 [03:28] [04:08], nov/2026); criativo social de agência comoditizado em 36–48 meses (zdjXvH3_u-Q [04:00], nov/2026); avatares de IA capturando atenção local (-lMZ1CHH6-4 [54:57], nov/2026).

**Histórico, não posição atual:** XB6nE0WII8k (2012) e TDWFU_uEexc (ago/2023). Nada deles entra como tática.
