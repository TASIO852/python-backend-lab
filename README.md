# Api backend frameworks

<!-- ficha-fase0:inicio -->
## Ficha do projeto

| | |
| --- | --- |
| **O que é** | Experimentos de API e ingestão: servidor Flask, ingestores para SQL e conversão de CSV para Parquet, com testes. |
| **Tipo** | Projeto autoral (estudo) |
| **Tecnologias** | Python, Flask, SQLAlchemy, pyodbc, pandas, pytest |
| **Como rodar** | `pip install -r requirements.txt`, depois `python main.py`. Testes: `pytest testes/`. |
| **Segurança** | `extracao_vault_2023.ipynb` tem credenciais de banco e fica fora do git. |
| **Decisão (revisão 2026)** | Fundir no projeto modelo como camada de *serving* (FastAPI + MCP). |
<!-- ficha-fase0:fim -->
