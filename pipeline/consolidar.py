# Funde as linhas das 4 sínteses do GaryVee em linhas consolidadas e conta vídeos distintos (só voz [A]).
# Uso: python3 -I consolidar.py  (rodar de <corpus>/_build)
import re, json, collections
MAP = {
 'S00-a-peca-decide-o-alcance': ['A peça decide o alcance','O alcance é da peça','Seguidor não decide o alcance','O post vale pelo mérito'],
 'S01-criativo-e-a-variavel': ['Se não performou','O criativo é a variável','Sem resultado: você ainda é ruim','O algoritmo é a reação','Criativo é a variável que move','Antes de culpar o algoritmo'],
 'S02-volume': ['Volume, na medida','Volume diário em todas','Volume sem superexposição','Volume é o gargalo','Quanto postar'],
 'S03-onde-a-atencao-esta-barata': ['Escolher onde estar pela atenção','Quando entrar numa plataforma','Preço da atenção','Em que plataforma estar','Contraciclo','Onde a atenção está subprecificada','Onde a atenção está barata','Canal novo soma'],
 'S04-oficio-da-peca-por-plataforma': ['Quantas plataformas','O ofício da peça','Gancho','Falar a língua','Técnica de retenção','Onde postar'],
 'S05-organico-testa-pago-amplifica': ['Orgânico como base','O orgânico decide','Views orgânicas são a régua','Pago entra por último','Orgânico como teste'],
 'S06-o-que-medir-e-como-ler': ['Medir views','Pergunte "por quê"','Qualidade do público','Que métrica olhar','Decidir pelo comportamento'],
 'S07-sobre-o-que-postar': ['Fale do que você pratica','A comunidade como fonte de pauta','Documentar em vez de criar','Conteúdo sobre o que você faz','Cultura pop','Destaque por força real','Sobre o que postar','Evento, live e loja'],
 'S08-nicho-e-variedade': ['Variedade para achar','O nicho é a pessoa','Nicho é você','O nicho é você','Contas novas por tema','Conteúdo como pesquisa'],
 'S09-insistir-ou-largar': ['Aceitar perder views','Quando desistir','Dobrar no que funciona','Amostra mínima','Insistir ou largar','Comentário ruim e poucas views'],
 'S10-dar-antes-de-pedir-e-converter': ['Dar valor antes','O que você faz é para eles','Dar valor antes de pedir','Atenção sem plano de conversão','Marketing é ataque','Dar antes de pedir','Converter a atenção','Gratuito para atenção','Valor antes do pedido','Monetizar quem já compra','Monetizar fora da plataforma','Preço: subir'],
 'S11-quem-aparece': ['Quem aparece','Marca pessoal','Quanto de você mostrar','O que não postar','Errou em público'],
 'S12-medo-tempo-e-formato-que-aguenta': ['O bloqueio para postar','Medo de ser julgado','Convicção','Falta de tempo','Escolha o formato que você aguenta','Escolha o meio que você domina'],
 'S13-um-a-um-comunidade-e-abordagem': ['Ir atrás um a um','Fazer em volume o gesto','Podcast e palco viram cortes','Comunidade é feita um a um','Serviço sem cliente','Outbound com peça pronta','Responder todo mundo','Prospecção direta','Comunidade com poucos','Os dois extremos'],
 'S14-negocio-local-em-raio': ['Anúncio local','Negócio local','Vender por radar local'],
 'S15-marca-e-fosso-e-midia': ['Marca é a única defesa','Produto antes do marketing','Marca é a defesa','Marca é o fosso','Marca e venda','Relevância em escala','Marca como único fosso','Toda empresa é uma empresa de mídia','Colecionável dentro do produto'],
 'S16-vender-ao-vivo': ['Live shopping','Vender ao vivo'],
 'S17-tecnologia-nova-e-ia': ['Tecnologia e plataforma nova','Aprender a tecnologia nova','Consumir o feed com propósito','Usar IA junto','Diante do novo'],
 'S18-quem-faz-o-social': ['O dono aprende a plataforma','Contratar é chute','Avaliar quem faz','Dono entende o bastante','Criador comprado como mídia','Quem contratar primeiro','Liderar sem medo','Quem envenena'],
 'S19-b2b-servico-e-setor-regulado': ['B2B pequeno','Conteúdo "não me contrate"','Setor regulado'],
}
idre = re.compile(r'([A-Za-z0-9_-]{11}) ?\[')
res = collections.defaultdict(set); usado = collections.defaultdict(list); naomap = []
for p in (1, 2, 3, 4):
    txt = open(f'sintese-parte{p}.md', encoding='utf-8').read()
    sec1 = re.split(r'\n## 2\.', txt)[0]
    for bloco in re.split(r'\n(?=### )', sec1):
        if not bloco.startswith('### '): continue
        nome = re.sub(r'^\d+(\.\d+)?\.?\s+', '', bloco.split('\n')[0][4:])
        ev = ' '.join(l for l in bloco.split('\n') if 'Evidência' in l)
        ids = set(idre.findall(ev)) - {'XB6nE0WII8k'}
        alvo = [k for k, v in MAP.items() if any(nome.startswith(x) for x in v)]
        if not alvo: naomap.append(f'p{p}: {nome}'); continue
        res[alvo[0]] |= ids; usado[alvo[0]].append(f'p{p}')
for k in sorted(res, key=lambda k: -len(res[k])):
    print(f'{len(res[k]):3d}  {k}   <- {len(usado[k])} linhas ({",".join(sorted(set(usado[k])))})')
print('NÃO MAPEADAS:', *naomap, sep='\n  ')
json.dump({k: sorted(v) for k, v in res.items()}, open('consolidado-ids.json', 'w'), indent=1)
