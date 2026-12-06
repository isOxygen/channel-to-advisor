#!/usr/bin/env python3
"""Contas de negócio do método Faggion (ver ../doctrine.md, Parte 4).

Uso:
  python3 contas.py teste                      # reproduz os números que ele chega em vídeo
  python3 contas.py <conta> --arg valor ...    # roda uma conta com os seus números
  python3 contas.py lista                      # mostra as contas e os argumentos

Só biblioteca padrão. Valores em reais, taxas como fração (0.15 = 15%).
"""
import argparse, inspect, sys

def receita(leads, conversao, ticket):
    """C1. Receita = leads × conversão × ticket."""
    return leads * conversao * ticket

def cac(custo_por_lead, conversao):
    """C2. Custo de aquisição = custo por lead ÷ conversão."""
    return custo_por_lead / conversao

def meta_reversa(lucro_alvo, margem, ticket, dias=30):
    """C3. Do lucro alvo ao número de clientes: faturamento = lucro ÷ margem; clientes = faturamento ÷ ticket."""
    fat = lucro_alvo / margem
    cli = fat / ticket
    return {'faturamento': fat, 'clientes': cli, 'clientes_por_dia': cli / dias}

def subir_preco(clientes, preco, custo_total, delta, custo_fixo=False, clientes_depois=None):
    """C4. Lucro antes e depois de subir o preço; quantos clientes dá pra perder mantendo o lucro.
    custo_fixo=False trata o custo como variável por cliente (empate em clientes);
    com clientes_depois, calcula o lucro novo com essa base."""
    lucro_antes = clientes * preco - custo_total
    lucro_depois = clientes * (preco + delta) - custo_total
    out = {'lucro_antes': lucro_antes, 'lucro_depois': lucro_depois}
    if not custo_fixo:
        custo_unit = custo_total / clientes
        margem_nova = preco + delta - custo_unit
        out['clientes_para_empatar'] = lucro_antes / margem_nova
    if clientes_depois is not None:
        if custo_fixo:
            out['lucro_com_clientes_depois'] = clientes_depois * (preco + delta) - custo_total
        else:
            out['lucro_com_clientes_depois'] = clientes_depois * (preco + delta - custo_total / clientes)
    return out

def comprometimento_renda(preco, frequencia, renda):
    """C5. Fração da renda (ou orçamento) do cliente consumida pelo produto."""
    return preco * frequencia / renda

def teto_promessa(capacidade_possivel, atendidos_hoje):
    """C6. Ganho máximo de uma promessa (automação, contratação): capacidade ÷ hoje − 1."""
    return capacidade_possivel / atendidos_hoje - 1

def fluxo_mercado(populacao, vida_media_anos, por='dia'):
    """C7. Quantos entram no mercado por período: população ÷ vida média (÷ 365 por dia).
    No B2B, usar estoque de empresas ÷ vida útil em anos com por='ano'."""
    ano = populacao / vida_media_anos
    return ano / 365 if por == 'dia' else ano

def unidade_economica(preco, custo_produto, marketing, outros=0):
    """C8. Sobra por venda = preço − produto − marketing − outros."""
    return preco - custo_produto - marketing - outros

def custo_oportunidade(capital, taxa_anual):
    """C9. O que o capital renderia parado por ano."""
    return capital * taxa_anual

def margem_giro(capital, giro, margem_liquida):
    """C10. Lucro anual = capital × giro × margem líquida (compare com C9)."""
    return capital * giro * margem_liquida

def negocio_local(margem_bruta, custo_fixo, margem_bruta_com_concorrente=None):
    """C11. Lucro = margem bruta − custo fixo; refazer com a margem dividida com o vizinho."""
    out = {'lucro': margem_bruta - custo_fixo}
    if margem_bruta_com_concorrente is not None:
        out['lucro_com_concorrente'] = margem_bruta_com_concorrente - custo_fixo
    return out

def imposto_faturamento(faturamento, margem, aliquota):
    """C12. Lucro = faturamento × margem − faturamento × alíquota. Margem baixa é comida pelo imposto."""
    imposto = faturamento * aliquota
    lucro = faturamento * margem - imposto
    return {'lucro': lucro, 'imposto_sobre_margem': imposto / (faturamento * margem)}

def conversas_necessarias(clientes, taxa_fechamento):
    """C13. Conversas necessárias = clientes ÷ taxa de fechamento por conversa."""
    return clientes / taxa_fechamento

def indiferenca_aposta(multiplicador_ganho):
    """C14. Chance máxima de dano grave aceitável para uma aposta que multiplica o resultado por X.
    Derivada desta síntese: (1 − p) × X = 1  →  p = 1 − 1/X."""
    return 1 - 1 / multiplicador_ganho

def preco_por_retorno(ganho_cliente_curto_prazo, fator=10):
    """C15. Preço máximo = ganho de curto prazo do cliente ÷ 10."""
    return ganho_cliente_curto_prazo / fator

def clientes_para_meta(meta, ticket):
    """C16. Clientes necessários = meta ÷ ticket."""
    return meta / ticket

def funil(topo, *taxas):
    """C17. Aplica as taxas de cada etapa ao topo e devolve cada etapa."""
    etapas = [topo]
    for t in taxas:
        etapas.append(etapas[-1] * t)
    return etapas

def indicacao_vs_churn(clientes, churn_mensal, indicacoes_mes):
    """C18. Perdas por mês contra indicações; saldo ≤ 0 = negócio parado ou encolhendo."""
    perdas = clientes * churn_mensal
    return {'perdas_mes': perdas, 'saldo_mes': indicacoes_mes - perdas}

def tentativas_novo(taxa_acerto):
    """C20. Tentativas esperadas até acertar uma coisa nova = 1 ÷ taxa de acerto."""
    return 1 / taxa_acerto

def ltv_cac(ltv_margem, cac_valor):
    """C21. LTV (em margem) ÷ CAC."""
    return ltv_margem / cac_valor

def estoque_parado(compra, venda, meses, taxa_mensal):
    """C22. Margem da revenda contra o que o capital renderia no tempo parado."""
    margem = venda - compra
    renderia = compra * ((1 + taxa_mensal) ** meses - 1)
    return {'margem': margem, 'renderia_parado': renderia, 'ganho_real': margem - renderia}

def regra_72(taxa_anual_pct):
    """C23. Anos para dobrar ≈ 72 ÷ taxa anual em %."""
    return 72 / taxa_anual_pct

CONTAS = {n: f for n, f in globals().items() if callable(f) and f.__doc__ and f.__doc__.lstrip().startswith('C')}

def teste():
    """Reproduz os números que ele chega em vídeo. Cada linha: conta, esperado, obtido, fonte."""
    casos = [
        ('C2 cac R$0,10 a 1%', cac(0.10, 0.01), 10, '_9xJCHCBrik [03:52]'),
        ('C2 cac R$8 a 1%', cac(8, 0.01), 800, '_9xJCHCBrik [03:52]'),
        ('C4 lucro antes', subir_preco(150, 1200, 165000, 100)['lucro_antes'], 15000, 'gVyp4FHRItA [17:12]'),
        ('C4 lucro com +R$100', subir_preco(150, 1200, 165000, 100)['lucro_depois'], 30000, 'gVyp4FHRItA [17:46]'),
        ('C4 empate (custo variável)', subir_preco(150, 1200, 165000, 100)['clientes_para_empatar'], 75, 'gVyp4FHRItA [18:52]'),
        ('C4 140 clientes (custo fixo)', subir_preco(150, 1200, 165000, 100, custo_fixo=True, clientes_depois=140)['lucro_com_clientes_depois'], 17000, 'gVyp4FHRItA [19:26]'),
        ('C5 psicólogo 4×R$200 / R$3.560', round(comprometimento_renda(200, 4, 3560), 3), 0.225, 'gVyp4FHRItA [08:57]'),
        ('C6 teto 10 leads, 8 atendidos', teto_promessa(10, 8), 0.25, 'mPvolnFdIAc [05:05]'),
        ('C7 fluxo Brasil por dia', round(fluxo_mercado(200e6, 80)), 6849, 'E2P-hbKsmzU [02:49] (ele arredonda pra ~6.850)'),
        ('C7 fluxo postos por ano', fluxo_mercado(42000, 40, por='ano'), 1050, 'E2P-hbKsmzU [04:29]'),
        ('C8 unidade econômica', unidade_economica(200, 50, 80, 20), 50, 'HgJ3ia1U2Ok [11:08]'),
        ('C9 R$1 mi a 15%', custo_oportunidade(1e6, 0.15), 150000, 'WSDKaSsJzHk [15:31]'),
        ('C10 R$1 mi × 10 × 5%', margem_giro(1e6, 10, 0.05), 500000, '5gholL6LkzA [16:26]'),
        ('C11 local sem concorrente', negocio_local(50000, 20000, 25000)['lucro'], 30000, 'UL2wNte9Pkw [07:49]'),
        ('C11 local com concorrente', negocio_local(50000, 20000, 25000)['lucro_com_concorrente'], 5000, 'UL2wNte9Pkw [09:59]'),
        ('C12 margem 80%', imposto_faturamento(200000, 0.80, 0.10)['lucro'], 140000, 'kwOUgHTb_Ic [11:37]'),
        ('C12 margem 20%', imposto_faturamento(200000, 0.20, 0.10)['lucro'], 20000, 'kwOUgHTb_Ic [11:37]'),
        ('C13 nicho 10 clientes a 50%', conversas_necessarias(10, 0.5), 20, 'WZFjGU9QWks [15:14]'),
        ('C13 genérico 10 clientes a 10%', conversas_necessarias(10, 0.1), 100, 'WZFjGU9QWks [15:14]'),
        ('C15 preço por retorno', preco_por_retorno(500000), 50000, 'q5-bz-rBrSg [09:59]'),
        ('C18 indicação = churn', indicacao_vs_churn(100, 0.05, 5)['saldo_mes'], 0, 'pOmAGy-bDWY [19:48]'),
        ('C20 novo a 5%', tentativas_novo(0.05), 20, 'JJKUTdZlBIg [07:08]'),
        ('C21 LTV 300 / CAC 100', ltv_cac(300, 100), 3, 'oSja5EZGipU [02:53]'),
        ('C23 7% ao ano', round(regra_72(7), 1), 10.3, 'mrFwXF42hMY [00:02] (ele diz ~10 anos)'),
    ]
    falhas = 0
    for nome, obtido, esperado, fonte in casos:
        ok = abs(obtido - esperado) <= max(1e-6, abs(esperado) * 1e-3)
        falhas += not ok
        print(f"{'OK ' if ok else 'ERRO'}  {nome:34s} esperado {esperado!s:>8}  obtido {round(obtido, 4)!s:>10}  {fonte}")
    print(f"\n{len(casos) - falhas}/{len(casos)} batem com o vídeo.")
    return falhas

def main():
    if len(sys.argv) < 2 or sys.argv[1] in ('-h', '--help'):
        print(__doc__); return
    cmd = sys.argv[1]
    if cmd == 'teste':
        sys.exit(1 if teste() else 0)
    if cmd == 'lista':
        for n, f in CONTAS.items():
            print(f"{n}({', '.join(inspect.signature(f).parameters)})\n    {f.__doc__.strip().splitlines()[0]}")
        return
    if cmd not in CONTAS:
        sys.exit(f"Conta desconhecida: {cmd}. Rode 'lista'.")
    f = CONTAS[cmd]
    p = argparse.ArgumentParser(prog=f'contas.py {cmd}', description=f.__doc__)
    for name, par in inspect.signature(f).parameters.items():
        if par.kind == par.VAR_POSITIONAL:
            p.add_argument(name, type=float, nargs='*')
        elif par.default is inspect.Parameter.empty:
            p.add_argument(f'--{name}', type=float, required=True)
        elif isinstance(par.default, bool):
            p.add_argument(f'--{name}', action='store_true')
        elif isinstance(par.default, str):
            p.add_argument(f'--{name}', default=par.default)
        else:
            p.add_argument(f'--{name}', type=float, default=par.default)
    a = vars(p.parse_args(sys.argv[2:]))
    var = [n for n, par in inspect.signature(f).parameters.items() if par.kind == par.VAR_POSITIONAL]
    extra = a.pop(var[0]) if var else []
    if var:
        print(f(*([a.pop('topo')] + extra)))
    else:
        print(f(**a))

if __name__ == '__main__':
    main()
