from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    # Dados para renderizar na tabela
    data = [
        {"Nome": "Alice", "Idade": 30, "Cidade": "São Paulo"},
        {"Nome": "Bob", "Idade": 25, "Cidade": "Rio de Janeiro"},
        {"Nome": "Carlos", "Idade": 35, "Cidade": "Belo Horizonte"}
    ]
    return render_template('table.html', data=data)


if __name__ == '__main__':
    app.run(debug=True)
