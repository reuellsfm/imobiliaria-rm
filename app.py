"""
app.py - Aplicação Web da Imobiliária R.M
==========================================

Aplicação Flask que oferece uma interface web para o usuário gerar
orçamentos de aluguel e baixar o arquivo .csv com as 12 parcelas.

Para rodar:
    pip install -r requirements.txt
    python app.py
    Acessar: http://127.0.0.1:5000
"""

from io import BytesIO
from flask import (Flask, render_template, request, send_file,
                   redirect, url_for, flash)

from models import Apartamento, Casa, Estudio, Orcamento


app = Flask(__name__)
app.secret_key = "imobiliaria-rm-2026"  # necessária para usar flash messages


# ----------------- Funções auxiliares -----------------
def construir_imovel(form):
    """
    Constrói o objeto Imovel correto a partir dos dados do formulário.

    Aqui acontece o POLIMORFISMO: dependendo do tipo escolhido,
    instanciamos uma classe diferente, mas todas implementam
    `calcular_aluguel()`.
    """
    tipo = form.get("tipo")

    if tipo == "apartamento":
        quartos = int(form.get("quartos", 1))
        garagem = form.get("garagem") == "on"
        possui_criancas = form.get("possui_criancas") == "sim"
        return Apartamento(quartos=quartos, garagem=garagem,
                           possui_criancas=possui_criancas)

    if tipo == "casa":
        quartos = int(form.get("quartos", 1))
        garagem = form.get("garagem") == "on"
        return Casa(quartos=quartos, garagem=garagem)

    if tipo == "estudio":
        vagas = int(form.get("vagas_estacionamento", 0))
        return Estudio(vagas_estacionamento=vagas)

    raise ValueError(f"Tipo de imóvel inválido: {tipo}")


# ----------------- Rotas -----------------
@app.route("/")
def index():
    """Página inicial com o formulário de orçamento."""
    return render_template("index.html")


@app.route("/orcamento", methods=["POST"])
def gerar_orcamento():
    """Recebe o formulário, calcula o orçamento e mostra o resultado."""
    try:
        imovel = construir_imovel(request.form)
        parcelas_contrato = int(request.form.get("parcelas_contrato", 5))
        orc = Orcamento(imovel, parcelas_contrato=parcelas_contrato)

        # Empacotamos os dados para o template
        contexto = {
            "resumo": orc.resumo(),
            "parcelas": orc.gerar_parcelas(),
            # Guardamos os parâmetros para regenerar no download:
            "params": {
                "tipo": request.form.get("tipo"),
                "quartos": request.form.get("quartos", 1),
                "garagem": "on" if request.form.get("garagem") == "on" else "",
                "possui_criancas": request.form.get("possui_criancas", "sim"),
                "vagas_estacionamento":
                    request.form.get("vagas_estacionamento", 0),
                "parcelas_contrato": parcelas_contrato,
            }
        }
        return render_template("resultado.html", **contexto)

    except Exception as e:
        flash(f"Erro ao gerar orçamento: {e}", "error")
        return redirect(url_for("index"))


@app.route("/download_csv", methods=["POST"])
def download_csv():
    """Gera o CSV das 12 parcelas e força o download no navegador."""
    try:
        imovel = construir_imovel(request.form)
        parcelas_contrato = int(request.form.get("parcelas_contrato", 5))
        orc = Orcamento(imovel, parcelas_contrato=parcelas_contrato)

        # Gera o CSV em memória (sem precisar salvar em disco)
        conteudo = orc.exportar_csv_string()
        buffer = BytesIO(conteudo.encode("utf-8-sig"))
        buffer.seek(0)

        nome_arquivo = f"orcamento_{imovel.tipo().lower()}.csv"
        return send_file(buffer, mimetype="text/csv",
                         as_attachment=True, download_name=nome_arquivo)

    except Exception as e:
        flash(f"Erro ao gerar CSV: {e}", "error")
        return redirect(url_for("index"))


# ----------------- Execução -----------------
if __name__ == "__main__":
    app.run(debug=True)
