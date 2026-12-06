#!/usr/bin/env python3
"""Contas de social media do método Gary Vaynerchuk (ver ../doctrine.md, Parte 4, contas K1…K32).

Uso:
  python3 contas.py teste                      # reproduz os números que ele chega em vídeo
  python3 contas.py lista                      # contas e argumentos
  python3 contas.py <conta> --arg valor ...    # roda com os seus números

Só biblioteca padrão. Qualquer moeda (ele fala em dólar); taxas como fração (0.11 = 11%).
Onde a aritmética dele não fecha (K8, K20, K27), a função faz a conta certa e o teste mostra a diferença.
"""
import argparse, inspect, sys

def volume_soma_chances(pecas, views_medias):
    """K1. Views totais = peças × views médias por peça."""
    return pecas * views_medias

def tentativas_por_ano(por_semana=1, semanas=52):
    """K2. Tentativas de peça fora da curva no ano = frequência semanal × semanas."""
    return por_semana * semanas

def sobre_indexacao(views_peca, media_conta):
    """K3. Quantas vezes a peça passou da média da própria conta (critério para pôr mídia). Ele não dá limiar numérico."""
    return views_peca / media_conta

def avaliar_quem_faz(views_media_pessoa, baseline_conta):
    """K4. Views médias que o conteúdo da pessoa gera ÷ baseline da conta antes dela (acima de 1 = trouxe alcance)."""
    return views_media_pessoa / baseline_conta

def orcamento_20_80(orcamento_marketing, fatia_criativo=0.2):
    """K5. Criativo orgânico = 20% do orçamento de marketing; o resto amplifica o vencedor."""
    c = orcamento_marketing * fatia_criativo
    return {'criativo_organico': c, 'amplificacao': orcamento_marketing - c}

def midia_sobre_criativo(total, midia):
    """K6. Produção implícita = total − mídia, e a fatia da produção no total."""
    p = total - midia
    return {'producao': p, 'fatia_producao': p / total}

def custo_por_mil(custo, views):
    """K7. CPM = custo ÷ views × 1.000; views por unidade de dinheiro = views ÷ custo."""
    return {'cpm': custo / views * 1000, 'views_por_unidade': views / custo}

def proporcao_pedido(pedido, total):
    """K8. Fatia de pedido = tempo (ou peças) de pedido ÷ total."""
    return pedido / total

def compras_por_mil(compras, views):
    """K9. Compras (ou clientes) por mil views."""
    return compras / views * 1000

def amostra_minima(pecas_para_julgar=100, pecas_por_semana=None, lives=None, horas_por_live=2):
    """K10. Semanas até a amostra = peças para julgar ÷ peças por semana; horas de live = lives × duração."""
    r = {}
    if pecas_por_semana: r['semanas_ate_julgar'] = pecas_para_julgar / pecas_por_semana
    if lives: r['horas_de_live'] = lives * horas_por_live
    return r

def pecas_de_pilar(pilares, cortes_por_pilar, plataformas_extras=0, min_por_plataforma=2):
    """K11. Peças = pilares × cortes; minutos extras para publicar em mais plataformas = peças × plataformas extras × 2 min."""
    pecas = pilares * cortes_por_pilar
    return {'pecas': pecas, 'minutos_extras': pecas * plataformas_extras * min_por_plataforma}

def tempo_dono_conteudo(horas_conteudo, horas_trabalho, meta=0.2):
    """K12. Fatia atual do tempo em conteúdo e horas para chegar à meta (ele propõe 20%)."""
    return {'fatia_atual': horas_conteudo / horas_trabalho, 'horas_na_meta': horas_trabalho * meta}

def feed_liberado(min_consumo, min_necessario=30):
    """K13. Minutos liberados = consumo atual de feed − consumo necessário."""
    return min_consumo - min_necessario

def live_vs_anuncio(venda_live, venda_anuncio):
    """K15. Quantas vezes a live vendeu o que o melhor anúncio venderia (o denominador dele é estimativa)."""
    return venda_live / venda_anuncio

def receita_por_hora_live(receita, horas, horas_projetadas=None):
    """K16. Receita por hora de live; projeção linear para outro número de horas (supõe que a hora nova vende igual)."""
    rh = receita / horas
    return {'por_hora': rh, 'projecao': rh * horas_projetadas} if horas_projetadas else {'por_hora': rh}

def margem_item_live(preco, custo, taxa=0.0):
    """K17. Lucro por item = preço − custo − preço × taxa da plataforma (Whatnot 11%; TikTok Shop ~8% + ~3%)."""
    return preco - custo - preco * taxa

def proporcao_live(espectadores, seguidores):
    """K18. Tamanho da live como fração dos seguidores."""
    return espectadores / seguidores

def prospeccao(contatos, contatos_por_sim):
    """K19. Sins esperados = contatos ÷ contatos por sim."""
    return contatos / contatos_por_sim

def mercado_restante(mercado, contatados):
    """K20. Quem falta contatar = mercado − contatados."""
    return mercado - contatados

def indicacoes_ex_clientes(ex_clientes, taxa=0.2):
    """K21. Indicações esperadas ao contatar ex-clientes só para agradecer (2 em 10)."""
    return ex_clientes * taxa

def comentarios(por_dia=90, valor=0.02):
    """K22. A "estratégia de US$ 1,80": comentários por dia × dois centavos."""
    return por_dia * valor

def comunidade_paga(assinantes, preco, views=None):
    """K23. Receita mensal = assinantes × preço; conversão implícita = assinantes ÷ views."""
    r = {'receita': assinantes * preco}
    if views: r['conversao'] = assinantes / views
    return r

def pre_venda(preco, reservas):
    """K24. Receita pré-vendida = preço × reservas."""
    return preco * reservas

def live_gente_nova(antes, depois, novos=None):
    """K26. Perda ao mandar a live para fora = 1 − depois ÷ antes; fatia de gente nova = novos ÷ antes."""
    r = {'perda': 1 - depois / antes}
    if novos is not None: r['fatia_novos'] = novos / antes
    return r

def tempo_liberado_ia(min_antes, min_depois):
    """K27. Minutos livres = antes − depois; trabalhos extras no mesmo bloco = livres ÷ minutos por trabalho novo."""
    livre = min_antes - min_depois
    return {'livre_min': livre, 'trabalhos_extras': livre / min_depois}

CONTAS = {n: f for n, f in globals().items() if callable(f) and f.__doc__ and f.__doc__.lstrip().startswith('K')}

def teste():
    casos = [
        ('K1 3 × 8 mil', volume_soma_chances(3, 8000), 24000, 'rYwO2aSzvNE [40:21]'),
        ('K2 1 por semana', tentativas_por_ano(), 52, 'iITqZVtzbl8 [10:27]'),
        ('K3 8.000 ÷ 80', sobre_indexacao(8000, 80), 100, '_TdzXnYJuSY [11:44]'),
        ('K3 47.000 ÷ 500', sobre_indexacao(47000, 500), 94, '78C3TNRbVyY [25:32]'),
        ('K4 profissional 40 mil ÷ 100', avaliar_quem_faz(40000, 100), 400, 'OQwHXDgKaT8 [14:21]'),
        ('K4 filha 80 ÷ 100', avaliar_quem_faz(80, 100), 0.8, 'OQwHXDgKaT8 [14:21]'),
        ('K5 20% de US$100 mi', orcamento_20_80(100e6)['criativo_organico'], 20e6, 'eoLg14LEFVQ [15:32]'),
        ('K5 gasto real 500 mil / 100 mi', 500e3 / 100e6, 0.005, 'eoLg14LEFVQ [15:32]'),
        ('K6 produção implícita', midia_sobre_criativo(10e6, 8e6)['producao'], 2e6, '3YiaidPLsnE [04:29]'),
        ('K7 CPM 40 mi views / US$2 mi', custo_por_mil(2e6, 40e6)['cpm'], 50, '5qFhlG5TNMg [01:39]'),
        ('K7 CPM Super Bowl 8 mi / 130 mi', round(custo_por_mil(8e6, 130e6)['cpm'], 1), 61.5, 'QP09WB_ESFs [18:53] (nossa conta)'),
        ('K8 95/5', proporcao_pedido(5, 100), 0.05, 'Bz2UQzxZnyU [60:32]'),
        ('K8 3 pedidos em 4 mil', proporcao_pedido(3, 4000), 0.00075, 'Bz2UQzxZnyU [62:11]'),
        ('K8 live: 2 min em 240', round(proporcao_pedido(2, 240), 4), 0.0083, 'uxF24GFhxlg [13:18] (3h52+2min não fecha 4h)'),
        ('K9 400 compras / 110 mil', round(compras_por_mil(400, 110e3), 2), 3.64, 'Bz2UQzxZnyU [59:28]'),
        ('K9 3 clientes / 100 views', compras_por_mil(3, 100), 30, 'ODodsc3jmno [28:04]'),
        ('K10 100 posts em 26 semanas', round(amostra_minima(100, 100 / 26)['semanas_ate_julgar']), 26, 'pXF2KzGQovk [04:28]'),
        ('K10 150 lives × 2 h', amostra_minima(lives=150)['horas_de_live'], 300, 'e-6WApR1sGM [07:39]'),
        ('K11 4 episódios × 19 cortes', pecas_de_pilar(4, 19)['pecas'], 76, 'HPNMn1Qd16c [29:12]'),
        ('K11 3 episódios × 19 cortes', pecas_de_pilar(3, 19)['pecas'], 57, 'HPNMn1Qd16c [29:12]'),
        ('K12 20% de 50 h', tempo_dono_conteudo(5, 50)['horas_na_meta'], 10, 'j7v79rGV7G8 [27:23]'),
        ('K12 5 de 50 h = 10%', tempo_dono_conteudo(5, 50)['fatia_atual'], 0.1, 'j7v79rGV7G8 [27:23]'),
        ('K13 180 − 30 min', feed_liberado(180), 150, '0H5OQSNV6U8 [23:53]'),
        ('K15 40 mil ÷ 3 mil', round(live_vs_anuncio(40000, 3000), 1), 13.3, 'Jw3NVMHll8w [02:45] (ele: ~13×)'),
        ('K16 US$10 mil ÷ 40 h', receita_por_hora_live(10000, 40)['por_hora'], 250, 'uhxwGDczaRo [01:06]'),
        ('K16 100 h/semana', receita_por_hora_live(10000, 40, 100)['projecao'], 25000, 'uhxwGDczaRo [01:37] (projeção linear, nossa)'),
        ('K17 5 → 9 sem taxa', margem_item_live(9, 5), 4, 'gcQtaeUIR6Y [02:47]'),
        ('K17 5 → 9 com 11%', round(margem_item_live(9, 5, 0.11), 2), 3.01, '8HuHWwngWSM [08:25] (nossa conta)'),
        ('K17 flip 20 → 50', margem_item_live(50, 20), 30, '69ZS60GXpL8 [01:12]'),
        ('K18 18 ÷ 8,5 mil', round(proporcao_live(18, 8500), 4), 0.0021, 'OQwHXDgKaT8 [33:25]'),
        ('K18 300 ÷ 55 mi', round(proporcao_live(300, 55e6), 8), 0.00000545, 'OQwHXDgKaT8 [33:25]'),
        ('K19 7.000 ÷ 250', prospeccao(7000, 250), 28, 'ODodsc3jmno [17:09]'),
        ('K19 7.000 ÷ 180', round(prospeccao(7000, 180), 1), 38.9, 'ODodsc3jmno [17:09]'),
        ('K20 200 mil − 30', mercado_restante(200000, 30), 199970, 'IjBOnKfX3sk [36:14] (ele diz 199.900)'),
        ('K21 10 ex-clientes', indicacoes_ex_clientes(10), 2, '6IiNBOXnlZk [04:55]'),
        ('K22 90 × US$0,02', round(comentarios(), 2), 1.8, 'YH_SOcajo7g [05:58]'),
        ('K23 1.000 × US$2', comunidade_paga(1000, 2)['receita'], 2000, 'RF2AD_kk7Qs [67:30]'),
        ('K23 225 × US$4', comunidade_paga(225, 4)['receita'], 900, 'RF2AD_kk7Qs [43:03]'),
        ('K24 699 × 16', pre_venda(699, 16), 11184, 'VBaP-e-hYCA [21:54]'),
        ('K26 1.000 → 600', live_gente_nova(1000, 600)['perda'], 0.4, 't6hw_llkIAc [61:32]'),
        ('K26 100 novos em 1.000', live_gente_nova(1000, 1000, 100)['fatia_novos'], 0.1, 't6hw_llkIAc [54:30]'),
        ('K27 240 → 7 min livres', tempo_liberado_ia(240, 7)['livre_min'], 233, 'THiTLWXLGbs [07:08] (3h53)'),
        ('K27 trabalhos extras', int(tempo_liberado_ia(240, 7)['trabalhos_extras']), 33, 'THiTLWXLGbs [07:08] (ele diz 70)'),
    ]
    falhas = 0
    for nome, obtido, esperado, fonte in casos:
        ok = abs(obtido - esperado) <= max(1e-9, abs(esperado) * 1e-3)
        falhas += not ok
        print(f"{'OK ' if ok else 'ERRO'}  {nome:32s} esperado {esperado!s:>10}  obtido {round(obtido, 8)!s:>12}  {fonte}")
    print(f"\n{len(casos) - falhas}/{len(casos)} batem.")
    return falhas

def main():
    if len(sys.argv) < 2 or sys.argv[1] in ('-h', '--help'):
        print(__doc__); return
    cmd = sys.argv[1]
    if cmd == 'teste': sys.exit(1 if teste() else 0)
    if cmd == 'lista':
        for n, f in CONTAS.items():
            print(f"{n}({', '.join(inspect.signature(f).parameters)})\n    {f.__doc__.strip().splitlines()[0]}")
        return
    if cmd not in CONTAS: sys.exit(f"Conta desconhecida: {cmd}. Rode 'lista'.")
    f = CONTAS[cmd]
    p = argparse.ArgumentParser(prog=f'contas.py {cmd}', description=f.__doc__)
    for name, par in inspect.signature(f).parameters.items():
        if par.default is inspect.Parameter.empty: p.add_argument(f'--{name}', type=float, required=True)
        else: p.add_argument(f'--{name}', type=float, default=par.default)
    print(f(**vars(p.parse_args(sys.argv[2:]))))

if __name__ == '__main__':
    main()
