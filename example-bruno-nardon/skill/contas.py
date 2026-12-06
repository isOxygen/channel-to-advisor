#!/usr/bin/env python3
"""Contas de gestão do método Bruno Nardon (ver ../doctrine.md, Parte 4, contas K1…K33).

Uso:
  python3 contas.py teste                      # reproduz os números que ele chega em vídeo
  python3 contas.py lista                      # contas e argumentos
  python3 contas.py <conta> --arg valor ...    # roda com os seus números

Só biblioteca padrão. Valores em reais, taxas como fração (0.85 = 85%).
"""
import argparse, inspect, sys

def payback_cac(cac, ticket_mensal, margem_bruta=1.0):
    """K1. Meses para recuperar o CAC = CAC ÷ (ticket mensal × margem bruta)."""
    return cac / (ticket_mensal * margem_bruta)

def economizar_ou_vender(lucro_desejado, margem):
    """K3. Venda necessária para gerar o mesmo lucro que uma economia = lucro ÷ margem."""
    return lucro_desejado / margem

def restricao(*capacidades):
    """K4. Saída do sistema = menor capacidade entre as etapas (teoria das restrições). Devolve saída e etapa gargalo (1 = primeira)."""
    m = min(capacidades)
    return {'saida': m, 'etapa_gargalo': capacidades.index(m) + 1}

def corrigir_antes_de_multiplicar(*partes):
    """K12. Corrigir as partes custa a soma; corrigir depois de combinar custa o produto."""
    soma = sum(partes); prod = 1
    for p in partes: prod *= p
    return {'corrigir_partes': soma, 'corrigir_combinacoes': prod}

def turmas_custo_fixo(custo_fixo_turma, turmas):
    """K13. Custo fixo total de uma capacidade montada = custo por turma (ou data, ou sala) × turmas abertas."""
    return custo_fixo_turma * turmas

def fato_causa_acao(meta, realizado):
    """K15. Desvio a explicar = meta − realizado (e % da meta)."""
    return {'gap': meta - realizado, 'gap_pct': (meta - realizado) / meta}

def receita_decomposta(leads, conversao, ticket, desconto=0.0):
    """K16. Receita = leads × conversão × (ticket − desconto)."""
    return leads * conversao * (ticket - desconto)

def meta_acima_do_racional(resultado_racional, fator=1.2):
    """K17. Meta = resultado que a conta dá × 1,2."""
    return resultado_racional * fator

def compra_centralizada(preco_ruim, preco_bom, volume):
    """K18. Ganho de centralizar a compra = diferença de preço × volume."""
    return (preco_ruim - preco_bom) * volume

def custo_por_cliente(custo_total, clientes):
    """K19. Custo de um item de experiência por cliente (compare com o que o cliente aceitaria de desconto sem ele)."""
    return custo_total / clientes

def custo_vendedor_sobre_meta(remuneracao, meta):
    """K21. Peso da remuneração do vendedor sobre a meta que ele carrega."""
    return remuneracao / meta

def variavel_com_acelerador(variavel_alvo, atingimento, gatilho=0.7, acelerador=1.3):
    """K22. Variável: zero abaixo do gatilho; linear até 100%; acima de 100%, cada ponto vale × acelerador."""
    if atingimento < gatilho: return 0.0
    if atingimento <= 1: return variavel_alvo * atingimento
    return variavel_alvo * (1 + (atingimento - 1) * acelerador)

def faixas_meta(meta, piso=0.8, teto=1.2):
    """K25. Faixas da meta corporativa: piso (abaixo dele ninguém ganha bônus), alvo e teto."""
    return {'piso': meta * piso, 'alvo': meta, 'teto': meta * teto}

def payback_ativo(investimento, unidades, preco, custo_variavel):
    """K31. Contribuição por uso = unidades × preço − custo variável; usos para pagar o ativo = investimento ÷ contribuição."""
    contrib = unidades * preco - custo_variavel
    return {'contribuicao_por_uso': contrib, 'usos_para_pagar': investimento / contrib}

def demitir_ou_contratar(n_bons, venda_bom, n_fracos, venda_fraco):
    """K32. Média do time = soma das vendas ÷ pessoas; compara contratar +1 bom contra demitir 1 fraco."""
    n = n_bons + n_fracos; soma = n_bons * venda_bom + n_fracos * venda_fraco
    return {'media_atual': soma / n,
            'media_contratando_bom': (soma + venda_bom) / (n + 1),
            'media_demitindo_fraco': (soma - venda_fraco) / (n - 1) if n > 1 else None}

def divisao_sucessao(filhos, geracoes, anos_por_geracao=25):
    """K33. Fração do lucro por herdeiro = 1 ÷ filhos^gerações; crescimento real anual para manter o padrão = filhos^(1/anos por geração) − 1."""
    return {'herdeiros': filhos ** geracoes, 'fracao_por_herdeiro': 1 / filhos ** geracoes,
            'crescimento_real_anual': filhos ** (1 / anos_por_geracao) - 1}

CONTAS = {n: f for n, f in globals().items() if callable(f) and f.__doc__ and f.__doc__.lstrip().startswith('K')}

def teste():
    casos = [
        ('K1 payback sem margem', payback_cac(2000, 200), 10, 'vCjFXJ44Y50 [33:13]'),
        ('K1 payback com 85%', round(payback_cac(2000, 200, 0.85), 1), 11.8, 'vCjFXJ44Y50 [33:13] (ele diz 12–13)'),
        ('K3 R$100 a 10%', economizar_ou_vender(100, 0.1), 1000, 'jyrtcf1yEbM [21:10]'),
        ('K4 saída 100/50/100', restricao(100, 50, 100)['saida'], 50, 'muhbnJVFpGc [02:15]'),
        ('K12 partes 10+10+10', corrigir_antes_de_multiplicar(10, 10, 10)['corrigir_partes'], 30, 'iVJAjGWEzP8 [18:19]'),
        ('K12 combinações', corrigir_antes_de_multiplicar(10, 10, 10)['corrigir_combinacoes'], 1000, 'iVJAjGWEzP8 [18:19]'),
        ('K15 gap 100 − 80', fato_causa_acao(100, 80)['gap'], 20, 'hCOp_oYAo-M [02:42]'),
        ('K18 lata 10 → 7 × 10 mil', compra_centralizada(10, 7, 10000), 30000, 'jyrtcf1yEbM [07:01]'),
        ('K19 fogos por visitante', custo_por_cliente(150000, 50000), 3, 'Disney, ver K19 na doutrina'),
        ('K21 R$10 mil / R$100 mil', custo_vendedor_sobre_meta(10000, 100000), 0.1, 'Jna4zCIjVVM [09:25]'),
        ('K22 90% de R$2 mil', variavel_com_acelerador(2000, 0.9), 1800, 'Jna4zCIjVVM [14:22]'),
        ('K22 120% de R$2 mil', variavel_com_acelerador(2000, 1.2), 2520, 'Jna4zCIjVVM [14:22] (+R$520)'),
        ('K22 60% → só fixo', variavel_com_acelerador(2000, 0.6), 0, 'Jna4zCIjVVM [14:22]'),
        ('K25 piso de 750', faixas_meta(750)['piso'], 600, 'HCvt5LbzDfs [07:08]'),
        ('K31 contribuição/voo (US$ mi)', payback_ativo(40, 6, 0.6, 0.6)['contribuicao_por_uso'], 3, 'K31 na doutrina'),
        ('K32 média atual 3×100 + 20', demitir_ou_contratar(3, 100000, 1, 20000)['media_atual'], 80000, 'bbKf1U5z6uM [04:42]'),
        ('K32 +1 bom', demitir_ou_contratar(3, 100000, 1, 20000)['media_contratando_bom'], 84000, 'bbKf1U5z6uM [04:42]'),
        ('K32 demitir o fraco', demitir_ou_contratar(3, 100000, 1, 20000)['media_demitindo_fraco'], 100000, 'bbKf1U5z6uM [05:20]'),
        ('K33 netos (3 filhos, 2 ger.)', divisao_sucessao(3, 2)['herdeiros'], 9, '-rZT4MfuOQs [06:17]'),
        ('K33 bisnetos', divisao_sucessao(3, 3)['herdeiros'], 27, '-rZT4MfuOQs [06:17]'),
        ('K33 crescimento real/ano', round(divisao_sucessao(3, 4)['crescimento_real_anual'], 3), 0.045, '-rZT4MfuOQs [06:17] (4,5%)'),
    ]
    falhas = 0
    for nome, obtido, esperado, fonte in casos:
        ok = abs(obtido - esperado) <= max(1e-6, abs(esperado) * 1e-3)
        falhas += not ok
        print(f"{'OK ' if ok else 'ERRO'}  {nome:30s} esperado {esperado!s:>8}  obtido {round(obtido, 4)!s:>10}  {fonte}")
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
    var = None
    for name, par in inspect.signature(f).parameters.items():
        if par.kind == par.VAR_POSITIONAL: var = name; p.add_argument(name, type=float, nargs='+')
        elif par.default is inspect.Parameter.empty: p.add_argument(f'--{name}', type=float, required=True)
        else: p.add_argument(f'--{name}', type=float, default=par.default)
    a = vars(p.parse_args(sys.argv[2:]))
    print(f(*a.pop(var)) if var else f(**a))

if __name__ == '__main__':
    main()
