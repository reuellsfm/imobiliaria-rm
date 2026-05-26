# 🏡 Imobiliária R.M — Gerador de Orçamento de Aluguel

Aplicação web em **Python + Flask** que gera orçamentos de aluguel para a imobiliária R.M., com geração de **arquivo CSV** contendo as 12 parcelas do contrato.

> Trabalho acadêmico desenvolvido aplicando os princípios de **Programação Orientada a Objetos** (herança, abstração, polimorfismo, encapsulamento).

---

## 🎯 Funcionalidades

- ✅ Cálculo de aluguel para **Apartamento**, **Casa** e **Estúdio**
- ✅ Acréscimo por quartos adicionais (R$ 200 apto / R$ 250 casa)
- ✅ Acréscimo de garagem (R$ 300)
- ✅ Estacionamento para estúdio (R$ 250 por 2 vagas + R$ 60/vaga extra)
- ✅ Desconto de 5 % em apartamento para quem não tem crianças
- ✅ Contrato de R$ 2.000,00 parcelado em até 5x
- ✅ **Download de CSV** com as 12 parcelas
- ✅ Interface web responsiva

---

## 🧱 Estrutura do Projeto

```
imobiliaria_rm/
├── app.py                  # Aplicação Flask (rotas)
├── models/                 # Classes do domínio (POO)
│   ├── __init__.py
│   ├── imovel.py           # Classe abstrata base
│   ├── apartamento.py
│   ├── casa.py
│   ├── estudio.py
│   └── orcamento.py        # Calcula totais + gera CSV
├── templates/              # Páginas HTML (Jinja2)
│   ├── base.html
│   ├── index.html
│   └── resultado.html
├── static/
│   └── style.css
├── exemplo_uso.py          # Script de teste sem Flask
├── requirements.txt
└── README.md
```

---

## 🚀 Como executar

### 1. Clonar o repositório
```bash
git clone https://github.com/SEU_USUARIO/imobiliaria-rm.git
cd imobiliaria-rm
```

### 2. Criar ambiente virtual (recomendado)
```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate
```

### 3. Instalar dependências
```bash
pip install -r requirements.txt
```

### 4. Rodar a aplicação
```bash
python app.py
```

Acesse no navegador: **http://127.0.0.1:5000**

### Bônus — testar sem Flask
Para ver os cálculos funcionando direto no terminal:
```bash
python exemplo_uso.py
```

---

## 🧠 Princípios de POO aplicados

| Princípio | Onde aparece |
|-----------|--------------|
| **Abstração** | Classe `Imovel(ABC)` define o contrato — não pode ser instanciada diretamente |
| **Herança** | `Apartamento`, `Casa` e `Estudio` herdam de `Imovel` |
| **Polimorfismo** | O método `calcular_aluguel()` é redefinido em cada subclasse com regras diferentes |
| **Encapsulamento** | Atributos privados (`_quartos`, `_garagem`) acessados via `@property` |

---

## 📐 Regras de Negócio

| Tipo | Valor base | Quarto extra | Garagem | Desconto |
|------|-----------|--------------|---------|----------|
| Apartamento | R$ 700,00 (1 quarto) | + R$ 200,00 | + R$ 300,00 | 5 % sem crianças |
| Casa | R$ 900,00 (1 quarto) | + R$ 250,00 | + R$ 300,00 | — |
| Estúdio | R$ 1.200,00 | — | 2 vagas: R$ 250 / vaga extra: R$ 60 | — |

**Contrato:** R$ 2.000,00, divisível em 1 a 5 parcelas.

---

## 🧪 Exemplos de cálculo

| Cenário | Cálculo | Resultado |
|---------|---------|-----------|
| Apto 2 quartos + garagem + sem crianças | (700 + 200 + 300) × 0,95 | **R$ 1.140,00** |
| Casa 3 quartos + garagem | 900 + (250 × 2) + 300 | **R$ 1.700,00** |
| Estúdio com 4 vagas | 1.200 + 250 + (60 × 2) | **R$ 1.570,00** |

---

## 📚 Tecnologias

- **Python 3.10+**
- **Flask 3.0** — micro-framework web
- **Jinja2** — sistema de templates
- **HTML5 + CSS3** — interface
- **CSV** (biblioteca padrão) — geração de relatório

---

## 👤 Autor

Trabalho desenvolvido para a disciplina de Programação — **Reuell Serafim de Lima Queiroz — UNIFECAF**.

---
