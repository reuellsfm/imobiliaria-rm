"""
Módulo Imovel - Classe base abstrata
=====================================

Define o contrato comum a todos os tipos de imóvel da Imobiliária R.M.
Demonstra o princípio de ABSTRAÇÃO e HERANÇA da POO (Programação
Orientada a Objetos).
"""

from abc import ABC, abstractmethod


class Imovel(ABC):
    """
    Classe abstrata que representa qualquer imóvel da Imobiliária R.M.

    Todos os tipos concretos (Apartamento, Casa, Estudio) herdam desta
    classe e DEVEM implementar o método `calcular_aluguel()`.

    Atributos de classe (iguais para todos os imóveis):
        VALOR_CONTRATO (float): Valor fixo do contrato imobiliário.
        MAX_PARCELAS_CONTRATO (int): Máximo de parcelas para o contrato.
    """

    VALOR_CONTRATO = 2000.00
    MAX_PARCELAS_CONTRATO = 5

    def __init__(self, quartos: int = 1, garagem: bool = False):
        """
        Inicializa um imóvel.

        Args:
            quartos: Número de quartos (mínimo 1).
            garagem: Se possui vaga de garagem.
        """
        self._quartos = max(1, quartos)
        self._garagem = garagem

    # ----------------- Encapsulamento (getters/setters) -----------------
    @property
    def quartos(self) -> int:
        return self._quartos

    @property
    def garagem(self) -> bool:
        return self._garagem

    # ----------------- Método abstrato -----------------
    @abstractmethod
    def calcular_aluguel(self) -> float:
        """Cada subclasse define como o aluguel é calculado."""
        ...

    @abstractmethod
    def tipo(self) -> str:
        """Retorna o nome do tipo de imóvel (para exibição)."""
        ...

    # ----------------- Métodos comuns -----------------
    def valor_parcela_contrato(self, n_parcelas: int = 5) -> float:
        """
        Calcula o valor de cada parcela do contrato.

        Args:
            n_parcelas: Quantidade de parcelas desejada (1 a 5).

        Returns:
            Valor de cada parcela.
        """
        if n_parcelas < 1:
            n_parcelas = 1
        if n_parcelas > self.MAX_PARCELAS_CONTRATO:
            n_parcelas = self.MAX_PARCELAS_CONTRATO
        return self.VALOR_CONTRATO / n_parcelas

    def __str__(self) -> str:
        return (
            f"{self.tipo()} | Quartos: {self.quartos} | "
            f"Garagem: {'Sim' if self.garagem else 'Não'} | "
            f"Aluguel: R$ {self.calcular_aluguel():.2f}"
        )
