"""
Módulo Estudio - Classe concreta
=================================

Implementa as regras de cálculo de aluguel para estúdios da R.M.

Regras:
    - Valor base: R$ 1.200,00 (não tem variação por quarto)
    - Estacionamento (opcional):
        * Pacote inicial: R$ 250,00 -> dá direito a 2 vagas
        * Cada vaga adicional além das 2: + R$ 60,00
"""

from .imovel import Imovel


class Estudio(Imovel):
    """Estúdio da Imobiliária R.M."""

    VALOR_BASE = 1200.00
    PACOTE_ESTACIONAMENTO = 250.00     # já inclui 2 vagas
    VAGAS_INCLUIDAS = 2
    VALOR_VAGA_EXTRA = 60.00

    def __init__(self, vagas_estacionamento: int = 0):
        """
        Args:
            vagas_estacionamento: 0 (sem estacionamento) ou 2+ (com pacote).
                                  Se passar 1, força para 2 (mínimo do pacote).
        """
        # Estúdio sempre tem 1 "ambiente", e não usa garagem padrão
        super().__init__(quartos=1, garagem=False)

        if vagas_estacionamento < 0:
            vagas_estacionamento = 0
        # Se quer estacionamento, mínimo são 2 vagas
        if 0 < vagas_estacionamento < self.VAGAS_INCLUIDAS:
            vagas_estacionamento = self.VAGAS_INCLUIDAS

        self._vagas = vagas_estacionamento

    @property
    def vagas_estacionamento(self) -> int:
        return self._vagas

    def tipo(self) -> str:
        return "Estúdio"

    def calcular_aluguel(self) -> float:
        """Calcula o aluguel do estúdio considerando o estacionamento."""
        valor = self.VALOR_BASE

        if self._vagas >= self.VAGAS_INCLUIDAS:
            # Pacote inicial (2 vagas)
            valor += self.PACOTE_ESTACIONAMENTO
            # Vagas adicionais
            vagas_extras = self._vagas - self.VAGAS_INCLUIDAS
            valor += vagas_extras * self.VALOR_VAGA_EXTRA

        return round(valor, 2)
