"""
exemplo_uso.py - Demonstração do funcionamento sem Flask
=========================================================

Este arquivo serve como um TESTE rápido das classes do projeto.
Roda direto no terminal e mostra como o código funciona internamente.

Execute com:  python exemplo_uso.py
"""

from models import Apartamento, Casa, Estudio, Orcamento


def linha(titulo: str):
    print("\n" + "═" * 60)
    print(f"  {titulo}")
    print("═" * 60)


def exibir(orc: Orcamento):
    r = orc.resumo()
    print(f"  Tipo .................. {r['tipo_imovel']}")
    print(f"  Quartos ............... {r['quartos']}")
    print(f"  Garagem ............... {'Sim' if r['garagem'] else 'Não'}")
    print(f"  Aluguel mensal ........ R$ {r['aluguel_mensal']:.2f}")
    print(f"  Contrato .............. R$ {r['valor_contrato']:.2f} "
          f"em {r['parcelas_contrato']}x de R$ {r['valor_parcela_contrato']:.2f}")
    print(f"  Total 1º mês .......... R$ {r['total_primeiro_mes']:.2f}")
    print(f"  Total 12 meses ........ R$ {r['total_12_meses']:.2f}")


# 1) Apartamento de 2 quartos, com garagem, sem crianças
linha("Apartamento 2 quartos + garagem, sem crianças (-5%)")
apto = Apartamento(quartos=2, garagem=True, possui_criancas=False)
orc1 = Orcamento(apto, parcelas_contrato=5)
exibir(orc1)
# Cálculo esperado: (700 + 200 + 300) * 0.95 = 1140.00

# 2) Casa de 3 quartos, com garagem
linha("Casa 3 quartos + garagem")
casa = Casa(quartos=3, garagem=True)
orc2 = Orcamento(casa, parcelas_contrato=3)
exibir(orc2)
# Cálculo esperado: 900 + (250*2) + 300 = 1700.00

# 3) Estúdio com 4 vagas de estacionamento
linha("Estúdio com 4 vagas de estacionamento")
estudio = Estudio(vagas_estacionamento=4)
orc3 = Orcamento(estudio, parcelas_contrato=2)
exibir(orc3)
# Cálculo esperado: 1200 + 250 (2 vagas) + 60*2 (extras) = 1570.00

# 4) Geração de CSV para o apartamento
linha("Gerando CSV das 12 parcelas (apartamento)")
caminho_csv = orc1.exportar_csv("orcamento_apto.csv")
print(f"  ✔ CSV salvo em: {caminho_csv}")

# Mostra as primeiras linhas do CSV
print("\n  Conteúdo (primeiras 10 linhas):")
with open(caminho_csv, encoding="utf-8-sig") as f:
    for i, linha_csv in enumerate(f):
        if i >= 15:
            break
        print(f"  {linha_csv.rstrip()}")
