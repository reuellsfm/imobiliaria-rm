"""
Módulo Orcamento - Classe responsável pelo orçamento final
===========================================================

Recebe um Imovel, calcula o orçamento completo (aluguel + contrato
parcelado) e exporta um arquivo .csv com as 12 parcelas do orçamento.
"""

import csv
import io
from datetime import datetime
from dateutil.relativedelta import relativedelta

from .imovel import Imovel


class Orcamento:
    """
    Gera o orçamento completo de locação para um imóvel.

    A classe NÃO sabe calcular o aluguel - ela DELEGA esse cálculo
    para o objeto Imovel recebido (princípio do POLIMORFISMO).
    """

    MESES_ALUGUEL = 12  # parcelas geradas no CSV

    def __init__(self, imovel: Imovel, parcelas_contrato: int = 5):
        """
        Args:
            imovel: Qualquer instância de Imovel (Apartamento, Casa, Estudio).
            parcelas_contrato: Em quantas vezes o contrato será dividido (1 a 5).
        """
        self._imovel = imovel
        self._parcelas_contrato = max(1, min(parcelas_contrato,
                                             Imovel.MAX_PARCELAS_CONTRATO))

    # ---------------- Cálculos ----------------
    @property
    def imovel(self) -> Imovel:
        return self._imovel

    @property
    def aluguel_mensal(self) -> float:
        return self._imovel.calcular_aluguel()

    @property
    def valor_contrato(self) -> float:
        return Imovel.VALOR_CONTRATO

    @property
    def valor_parcela_contrato(self) -> float:
        return self._imovel.valor_parcela_contrato(self._parcelas_contrato)

    @property
    def parcelas_contrato(self) -> int:
        return self._parcelas_contrato

    def total_primeiro_mes(self) -> float:
        """Primeiro mês = aluguel + 1ª parcela do contrato."""
        return round(self.aluguel_mensal + self.valor_parcela_contrato, 2)

    def total_12_meses(self) -> float:
        """Soma de tudo que será pago em 12 meses (aluguel + contrato total)."""
        return round(self.aluguel_mensal * self.MESES_ALUGUEL
                     + self.valor_contrato, 2)

    # ---------------- Resumo (dict) ----------------
    def resumo(self) -> dict:
        """Retorna o orçamento completo em forma de dicionário."""
        return {
            "tipo_imovel": self._imovel.tipo(),
            "quartos": self._imovel.quartos,
            "garagem": self._imovel.garagem,
            "aluguel_mensal": self.aluguel_mensal,
            "valor_contrato": self.valor_contrato,
            "parcelas_contrato": self._parcelas_contrato,
            "valor_parcela_contrato": round(self.valor_parcela_contrato, 2),
            "total_primeiro_mes": self.total_primeiro_mes(),
            "total_12_meses": self.total_12_meses(),
        }

    # ---------------- Geração de parcelas ----------------
    def gerar_parcelas(self, data_inicio: datetime | None = None) -> list[dict]:
        """
        Gera a lista das 12 parcelas mensais do orçamento.

        Cada parcela contém:
            - mes (1 a 12)
            - vencimento (data)
            - aluguel
            - parcela_contrato (R$ 0,00 quando o contrato já foi pago)
            - total_mes
        """
        if data_inicio is None:
            data_inicio = datetime.now()

        parcelas = []
        for i in range(self.MESES_ALUGUEL):
            mes = i + 1
            vencimento = data_inicio + relativedelta(months=i)

            # Contrato: pago somente nas primeiras N parcelas
            if mes <= self._parcelas_contrato:
                parc_contrato = round(self.valor_parcela_contrato, 2)
            else:
                parc_contrato = 0.0

            total_mes = round(self.aluguel_mensal + parc_contrato, 2)

            parcelas.append({
                "mes": mes,
                "vencimento": vencimento.strftime("%d/%m/%Y"),
                "aluguel": self.aluguel_mensal,
                "parcela_contrato": parc_contrato,
                "total_mes": total_mes,
            })
        return parcelas

    # ---------------- Exportação CSV ----------------
    def exportar_csv(self, caminho: str,
                     data_inicio: datetime | None = None) -> str:
        """
        Salva o orçamento em um arquivo .csv.

        Args:
            caminho: Caminho do arquivo a ser criado.
            data_inicio: Data do primeiro vencimento (default = hoje).

        Returns:
            O caminho do arquivo salvo.
        """
        parcelas = self.gerar_parcelas(data_inicio)

        with open(caminho, mode="w", newline="", encoding="utf-8-sig") as f:
            writer = csv.writer(f, delimiter=";")
            # Cabeçalho descritivo
            writer.writerow(["Imobiliária R.M - Orçamento de Aluguel"])
            writer.writerow(["Tipo do imóvel", self._imovel.tipo()])
            writer.writerow(["Quartos", self._imovel.quartos])
            writer.writerow(["Garagem", "Sim" if self._imovel.garagem else "Não"])
            writer.writerow(["Aluguel mensal (R$)",
                             f"{self.aluguel_mensal:.2f}"])
            writer.writerow(["Valor do contrato (R$)",
                             f"{self.valor_contrato:.2f}"])
            writer.writerow([f"Contrato parcelado em {self._parcelas_contrato}x (R$)",
                             f"{self.valor_parcela_contrato:.2f}"])
            writer.writerow([])
            writer.writerow(["Mês", "Vencimento", "Aluguel (R$)",
                             "Parcela contrato (R$)", "Total do mês (R$)"])
            for p in parcelas:
                writer.writerow([
                    p["mes"],
                    p["vencimento"],
                    f"{p['aluguel']:.2f}",
                    f"{p['parcela_contrato']:.2f}",
                    f"{p['total_mes']:.2f}",
                ])
            writer.writerow([])
            writer.writerow(["TOTAL 12 MESES (R$)",
                             f"{self.total_12_meses():.2f}"])
        return caminho

    def exportar_csv_string(self,
                            data_inicio: datetime | None = None) -> str:
        """
        Mesmo que exportar_csv, mas retorna o conteúdo como STRING.
        Útil para enviar como download direto pelo Flask sem salvar em disco.
        """
        buffer = io.StringIO()
        parcelas = self.gerar_parcelas(data_inicio)
        writer = csv.writer(buffer, delimiter=";")
        writer.writerow(["Imobiliária R.M - Orçamento de Aluguel"])
        writer.writerow(["Tipo do imóvel", self._imovel.tipo()])
        writer.writerow(["Quartos", self._imovel.quartos])
        writer.writerow(["Garagem", "Sim" if self._imovel.garagem else "Não"])
        writer.writerow(["Aluguel mensal (R$)", f"{self.aluguel_mensal:.2f}"])
        writer.writerow(["Valor do contrato (R$)", f"{self.valor_contrato:.2f}"])
        writer.writerow([f"Contrato parcelado em {self._parcelas_contrato}x (R$)",
                         f"{self.valor_parcela_contrato:.2f}"])
        writer.writerow([])
        writer.writerow(["Mês", "Vencimento", "Aluguel (R$)",
                         "Parcela contrato (R$)", "Total do mês (R$)"])
        for p in parcelas:
            writer.writerow([
                p["mes"],
                p["vencimento"],
                f"{p['aluguel']:.2f}",
                f"{p['parcela_contrato']:.2f}",
                f"{p['total_mes']:.2f}",
            ])
        writer.writerow([])
        writer.writerow(["TOTAL 12 MESES (R$)", f"{self.total_12_meses():.2f}"])
        return buffer.getvalue()
