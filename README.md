# Api backend frameworks

<!-- ficha-fase0:inicio -->
## Ficha do projeto

| | |
| --- | --- |
| **O que é** | Experimentos de API e ingestão: servidor Flask, ingestores para SQL e conversão de CSV para Parquet, com testes. |
| **Tipo** | Projeto autoral (estudo) |
| **Tecnologias** | Python, Flask, SQLAlchemy, pyodbc, pandas, pytest |
| **Como rodar** | `pip install -r requirements.txt`, depois `python src/ingestao/main.py`. Testes: `pytest`. |
| **Segurança** | `extracao_vault_2023.ipynb` tem credenciais de banco e fica fora do git. |
| **Decisão (revisão 2026)** | Fundir no projeto modelo como camada de *serving* (FastAPI + MCP). |
<!-- ficha-fase0:fim -->

<!-- estrutura:inicio -->
## Sobre o projeto

Laboratório de back-end em Python com três frentes: ingestão de uma API pública com boas práticas, pequenas APIs em Flask e um app desktop que move dados de planilhas para o BigQuery.

## Partes

| Pasta | O que tem |
| --- | --- |
| `src/ingestao/` | Ingestão da API pública do Mercado Bitcoin (resumo diário e negociações de BTC, ETH e LTC), com classes abstratas, limite de requisições (`ratelimit`), nova tentativa com espera exponencial (`backoff`), checkpoint em arquivo e agendamento com `schedule` |
| `src/api/` | `server.py`: API REST de usuários com Flask-RESTful e SQLite. `serverflask.py`: expõe um CSV como JSON. `route.py`: renderiza uma tabela HTML (`templates/table.html`) |
| `src/desktop/` | `tinker.py`: app Tkinter que lê uma planilha do Google Sheets e grava no BigQuery |
| `notebooks/` | `convert_parquet.ipynb`: conversão de arquivos para Parquet |
| `tests/` | Testes com pytest das APIs e dos ingestores |

## Estrutura

```text
Api backend frameworks/
├── src/
│   ├── ingestao/         # apis.py, ingestors.py, writes.py, main.py
│   ├── api/              # server.py, serverflask.py, route.py e templates/
│   └── desktop/          # tinker.py
├── notebooks/            # convert_parquet.ipynb
├── data/raw/             # Australian Vehicle Prices.csv e extOp.csv
├── tests/                # test_apis.py e test_ingestors.py
├── doc/                  # insumos para agentes e skills
├── pytest.ini            # aponta os testes para src/ingestao
├── requirements.txt
└── README.md
```

## Como rodar

```bash
python -m venv .venv
.venv\Scripts\activate          # no Linux ou macOS: source .venv/bin/activate
pip install -r requirements.txt
python src/ingestao/main.py      # ingestão agendada
python src/api/serverflask.py   # API do CSV em http://localhost:5000/dados
pytest                          # testes
```

Rode da raiz: a ingestão grava os JSON e o checkpoint na pasta atual, e o `serverflask.py` lê `data/raw/` (ou o caminho da variável `CAMINHO_CSV`).

## Próximos passos

Na revisão de 2026, a parte de API vira a camada de serving (FastAPI + servidor MCP) do [lakehouse-brasil-aberto](https://github.com/TASIO852/lakehouse-brasil-aberto).
<!-- estrutura:fim -->
