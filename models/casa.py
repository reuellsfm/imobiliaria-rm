"""
Módulo Casa - Classe concreta
==============================

Implementa as regras de cálculo de aluguel para casas da R.M.

Regras:
    - Valor base: R$ 900,00 (1 quarto)
    - Cada quarto adicional acima de 1: + R$ 250,00
    - Garagem: + R$ 300,00
"""

from .imovel import Imovel


class Casa(Imovel):
    """Casa da Imobiliária R.M."""

    VALOR_BASE = 900.00
    ACRESCIMO_QUARTO_EXTRA = 250.00
    VALOR_GARAGEM = 300.00

    def tipo(self) -> str:
        return "Casa"

    def calcular_aluguel(self) -> float:
        """Calcula o aluguel da casa segundo as regras da R.M."""
        valor = self.VALOR_BASE

        # Acréscimo por quartos adicionais
        if self.quartos > 1:
            valor += self.ACRESCIMO_QUARTO_EXTRA * (self.quartos - 1)

        # Acréscimo por garagem
        if self.garagem:
            valor += self.VALOR_GARAGEM

        return round(valor, 2)
