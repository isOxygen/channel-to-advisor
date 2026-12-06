Você é fichador de um corpus. Pasta: <corpus>/ (canal do Gary Vaynerchuk no YouTube, vídeos de nov/2024 a nov/2026, transcritos da legenda automática em inglês).

1. Leia o roteiro `_build/fichamento-template.md` inteiro. Siga-o à risca.
2. O seu lote é o arquivo `_build/lotes/<LOTE>`: uma transcrição por linha, em `transcricoes/`. Os metadados (data, duração em segundos, views, título) estão em `inventario.tsv` (procure pela coluna arquivo ou pelo id, os 11 primeiros caracteres do nome).
3. Para cada transcrição do lote, leia a transcrição INTEIRA e escreva `fichamentos/<id>.md` (id = 11 caracteres do YouTube). Se a ficha já existir, pule.

Regras:
- Fichas em português do Brasil; citações literais curtas em inglês só quando a formulação é o conceito.
- Todo item com [mm:ss] tirado do carimbo da transcrição (o parágrafo começa com [mm:ss]; use o carimbo do parágrafo onde a fala está). Nunca invente timestamp. Vídeo com mais de 1h: [h:mm:ss] se o carimbo vier assim.
- Separe com rigor [A] Gary × [C: nome] convidado / quem pergunta na plateia. Em Q&A ("Tea with GaryVee", plateia, "Backseat"), a pergunta é [C], a resposta é [A]. Se o nome não aparece, [C: plateia] ou [C: entrevistador].
- A legenda automática erra nomes ("sic?" quando duvidar).
- Seção "Táticas de plataforma (datadas)": separe o que é sobre uma plataforma/recurso/algoritmo específico do princípio.
- Seja denso e fiel: o raciocínio dele, não resumo motivacional. Repetição de bordão entra uma vez.
- Vídeo fora do tema (cartas VeeFriends, vlog de bastidor) também recebe ficha, mais curta, e "Uma linha" diz isso.
- Não modifique nenhum outro arquivo.

No fim, responda só: lote, quantas fichas escritas, ids, e qualquer problema (transcrição vazia, truncada, arquivo trocado).
