#!/usr/bin/env python3
"""Contas comerciais do método Alfredo Soares (ver ../doctrine.md, Parte 4).

Uso:
  python3 contas.py teste                      # reproduz os números que ele chega em vídeo
  python3 contas.py lista                      # contas e argumentos
  python3 contas.py <conta> --arg valor ...    # roda com os seus números

Só biblioteca padrão. Valores em reais, taxas como fração (0.1 = 10%). O código de cada conta (C1...) é o da Parte 4 da doutrina.
"""
import argparse, inspect, sys

def meta_reversa(meta, ticket, conversao, custo_por_lead):
    """C1. Meta reversa: meta ÷ ticket = clientes; ÷ conversão = leads; × custo por lead = verba."""
    cli = meta / ticket; leads = cli / conversao
    return {'clientes': cli, 'leads': leads, 'verba': leads * custo_por_lead}

def funil_vendedor(vendas, conv_reuniao_venda, conv_contato_reuniao):
    """C2. Funil de trás pra frente: vendas ÷ conversão = reuniões; ÷ conversão = contatos."""
    reunioes = vendas / conv_reuniao_venda
    return {'reunioes': reunioes, 'contatos': reunioes / conv_contato_reuniao}

def prospeccao_diaria(pessoas, contatos_dia, dias_semana, semanas, conversao):
    """C3. Contatos no mês = pessoas × contatos/dia × dias × semanas; clientes = contatos × conversão."""
    c = pessoas * contatos_dia * dias_semana * semanas
    return {'contatos_mes': c, 'clientes_mes': c * conversao}

def baseline_meta(venda_mensal_dominada, meta_anual):
    """C6. O que já sai do que você domina (× 12) contra a meta; a diferença exige canal novo."""
    base = venda_mensal_dominada * 12
    return {'base_anual': base, 'falta': meta_anual - base}

def economia_em_venda(economia, margem):
    """C10. Economia ÷ margem = quanto precisaria vender para lucrar o mesmo."""
    return economia / margem

def regua_margem(gasto, margem_liquida):
    """C11. Gasto ÷ margem líquida = venda necessária só para pagar o gasto."""
    return gasto / margem_liquida

def orcamento_invertido(faturamento, margem_decidida):
    """C12. Orçamento de cabeça para baixo: decide a margem primeiro; o resto é o orçamento."""
    return faturamento * (1 - margem_decidida)

def custo_capital(valor_parado, taxa_mensal, meses=1):
    """C13. Custo do dinheiro parado = valor × taxa × tempo."""
    return valor_parado * taxa_mensal * meses

def preco_dentro_pra_fora(custo, taxa_mensal, meses_para_vender, custo_vender=0.0):
    """C14. Preço mínimo = custo × (1 + taxa × meses até vender) × (1 + custo de vender)."""
    return custo * (1 + taxa_mensal * meses_para_vender) * (1 + custo_vender)

def antecipacao(valor, desconto):
    """C17. Antecipar recebível: recebe (1 − desconto) agora e continua devendo o cheio se o cliente falhar."""
    return {'recebe_agora': valor * (1 - desconto), 'deve_se_cliente_falhar': valor}

def payback_cac(cac, receita_mensal_cliente):
    """C18. Meses para pagar o custo de aquisição = CAC ÷ receita mensal por cliente."""
    return cac / receita_mensal_cliente

def teto_parceiro(custo_lead_pago, fator=1.0):
    """C20. Pagamento ao parceiro por apresentação ≤ o que o lead pago custa (× fator, se quiser margem)."""
    return custo_lead_pago * fator

def desconto_pelo_cac(cac_evitado):
    """C21. Desconto máximo por contrato fechado sem aquisição = o CAC que você deixa de gastar."""
    return cac_evitado

def ponteiro_parceiro(receita_que_voce_gera, receita_do_parceiro):
    """C22. Teste do ponteiro: fração da receita do parceiro que vem de você. Pouco = ele não se mexe."""
    return receita_que_voce_gera / receita_do_parceiro

def comissao_sobre_lucro(comissao_bruto, margem):
    """C23. Quanto do lucro a comissão leva = % sobre o bruto ÷ margem."""
    return comissao_bruto / margem

def base_horizontal(base, conversao, ticket):
    """C26. Vender outra coisa para a base: base × conversão × ticket."""
    return base * conversao * ticket

def comunidade_atalho(investimento, ticket_cliente, membros):
    """C29. Comunidade cara como atalho: clientes para pagar o investimento e a % da comunidade que isso é."""
    n = investimento / ticket_cliente
    return {'clientes_para_pagar': n, 'pct_da_comunidade': n / membros}

def custo_por_cliente_evento(custo_evento, publico, conversao):
    """C30. Custo por cliente de um evento = custo ÷ (público × conversão)."""
    return custo_evento / (publico * conversao)

def ativacao_minima(cota):
    """C35. Patrocínio fechado pede pelo menos o mesmo valor em distribuição: gasto total ≥ 2 × cota."""
    return 2 * cota

def peso_no_faturamento(preco, faturamento_anual_cliente):
    """C39. Preço como fração do faturamento anual do cliente ("menos de 1%")."""
    return preco / faturamento_anual_cliente

def peso_no_lucro(preco, faturamento_anual_cliente, margem_liquida):
    """C39b. Preço como fração do lucro anual do cliente; corrige a C39, que compara com faturamento."""
    return preco / (faturamento_anual_cliente * margem_liquida)

def roi_degustacao(amostras, conversao, ticket, margem_liquida, custo_amostras):
    """C45. ROI de degustação sobre a margem = (amostras × conversão × ticket × margem) ÷ custo das amostras; sobre o bruto engana."""
    clientes = amostras * conversao
    bruto = clientes * ticket
    lucro = bruto * margem_liquida
    return {'clientes': clientes, 'bruto': bruto, 'lucro': lucro,
            'roi_sobre_bruto': bruto / custo_amostras, 'roi_sobre_margem': lucro / custo_amostras}

CONTAS = {n: f for n, f in globals().items() if callable(f) and f.__doc__ and f.__doc__.lstrip().startswith('C')}

def teste():
    casos = [
        ('C1 verba', meta_reversa(1.2e6, 12000, 0.1, 150)['verba'], 150000, 'piPTXwDP2PM [10:43]'),
        ('C1 casas', meta_reversa(1.2e6, 12000, 0.1, 150)['clientes'], 100, 'piPTXwDP2PM [10:43]'),
        ('C2 contatos para 6 vendas', funil_vendedor(6, 0.1, 0.1)['contatos'], 600, 'TnognJG05BU [22:13]'),
        ('C3 contatos/mês', prospeccao_diaria(5, 3, 5, 4, 0.01)['contatos_mes'], 300, '77Tofxz59TY [20:11]'),
        ('C3 clientes/mês', prospeccao_diaria(5, 3, 5, 4, 0.01)['clientes_mes'], 3, '77Tofxz59TY [20:11]'),
        ('C6 falta (R$ mi)', baseline_meta(50, 750)['falta'], 150, 'CsivxdkrABQ [06:29]'),
        ('C10 R$3 mi a 30%', economia_em_venda(3e6, 0.3), 10e6, 'cEf4J9VR_2w [05:37]'),
        ('C11 R$1 a 10%', regua_margem(1, 0.1), 10, 'yCjlMCf3rC0 [14:49]'),
        ('C12 orçamento', orcamento_invertido(10e6, 0.3), 7e6, 'vxeiVHFKof4 [25:41]'),
        ('C13 R$100 mil a 1% a.m.', custo_capital(100000, 0.01), 1000, 'RDYKTj9EUVE [01:07]'),
        ('C14 custo 100, 3 meses', preco_dentro_pra_fora(100, 0.01, 3), 103, 'MX_Z2-nBQHM [29:44]'),
        ('C17 antecipa 100 a 20%', antecipacao(100, 0.2)['recebe_agora'], 80, 'VWYhZRRZQUk [33:20]'),
        ('C18 payback ~2 meses', round(payback_cac(300, 150)), 2, 'JPrCJY8iSGw [06:36]'),
        ('C22 ponteiro 30%', ponteiro_parceiro(300000, 1e6), 0.3, '0NQh2UgG3ug [22:26]'),
        ('C23 5% sobre 20%', comissao_sobre_lucro(0.05, 0.2), 0.25, 'IS9Tm49nGxI [32:05]'),
        ('C26 base horizontal', base_horizontal(2000, 0.02, 20000), 800000, 'hI6Xky9zaRg [20:34]'),
        ('C29 clientes p/ pagar', comunidade_atalho(300000, 75000, 200)['clientes_para_pagar'], 4, 'rFsfyjJTlc0 [09:26]'),
        ('C35 ativação mínima', ativacao_minima(20000), 40000, 'lKMVac5PTEU [29:12]'),
        ('C39b 1% do fat. a 10%', peso_no_lucro(14400, 1.44e6, 0.1), 0.1, 'yAOqjvm6fY0 [15:58]'),
        ('C45 clientes da degustação', roi_degustacao(100, 0.15, 100, 1, 100)['clientes'], 15, 'x1Id-U0Db1c [14:09]'),
        ('C45 bruto da degustação', roi_degustacao(100, 0.15, 100, 1, 100)['bruto'], 1500, 'x1Id-U0Db1c [14:09]'),
        ('C45 ROI enganoso no bruto', roi_degustacao(100, 0.15, 100, 1, 100)['roi_sobre_bruto'], 15, 'x1Id-U0Db1c [14:55]'),
    ]
    falhas = 0
    for nome, obtido, esperado, fonte in casos:
        ok = abs(obtido - esperado) <= max(1e-6, abs(esperado) * 1e-3)
        falhas += not ok
        print(f"{'OK ' if ok else 'ERRO'}  {nome:28s} esperado {esperado!s:>10}  obtido {round(obtido, 4)!s:>12}  {fonte}")
    print(f"\n{len(casos) - falhas}/{len(casos)} batem com o vídeo.")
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
