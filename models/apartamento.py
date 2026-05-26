"""
Módulo Apartamento - Classe concreta
=====================================

Implementa as regras de cálculo de aluguel para apartamentos da R.M.

Regras:
    - Valor base: R$ 700,00 (1 quarto)
    - Cada quarto adicional acima de 1: + R$ 200,00
    - Garagem: + R$ 300,00
    - Desconto de 5% para quem NÃO possui crianças
"""

from .imovel import Imovel


class Apartamento(Imovel):
    """Apartamento da Imobiliária R.M."""

    VALOR_BASE = 700.00
    ACRESCIMO_QUARTO_EXTRA = 200.00
    VALOR_GARAGEM = 300.00
    DESCONTO_SEM_CRIANCAS = 0.05  # 5%

    def __init__(self, quartos: int = 1, garagem: bool = False,
                 possui_criancas: bool = True):
        super().__init__(quartos=quartos, garagem=garagem)
        self._possui_criancas = possui_criancas

    @property
    def possui_criancas(self) -> bool:
        return self._possui_criancas

    def tipo(self) -> str:
        return "Apartamento"

    def calcular_aluguel(self) -> float:
        """
        Aplica todas as regras de cálculo do apartamento.

        Returns:
            Valor mensal do aluguel já com descontos/acréscimos.
        """
        valor = self.VALOR_BASE

        # Acréscimo por quartos adicionais
        if self.quartos > 1:
            valor += self.ACRESCIMO_QUARTO_EXTRA * (self.quartos - 1)

        # Acréscimo por garagem
        if self.garagem:
            valor += self.VALOR_GARAGEM

        # Desconto para quem não tem crianças (5%)
        if not self._possui_criancas:
            valor *= (1 - self.DESCONTO_SEM_CRIANCAS)

        return round(valor, 2)
