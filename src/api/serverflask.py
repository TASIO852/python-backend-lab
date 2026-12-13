import pandas as pd
from flask import Flask, jsonify
import os

app = Flask(__name__)

# Carrega os dados uma vez quando a aplicação iniciar
caminho_csv = os.environ.get('CAMINHO_CSV', 'data/raw/Australian Vehicle Prices.csv')
try:
    tabela = pd.read_csv(caminho_csv)
except Exception as e:
    tabela = None
    print(f"Erro ao carregar o arquivo CSV: {e}")

@app.route('/')
def homepage():
    return "api ok"

@app.route("/dados")
def dados():
    if tabela is not None:
        return jsonify(tabela.to_dict(orient='records'))
    else:
        return jsonify({"erro": "Não foi possível carregar os dados"}), 500

if __name__ == "__main__":
    app.run(debug=True)  # debug=True apenas para desenvolvimento
