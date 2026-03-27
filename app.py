from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    inicial = None
    juros = None
    meses = None
    montante = None
    erro = None

    if request.method == 'POST':
        try:
            #receber os dados
            inicial = float(request.form['inicial'])
            juros = float(request.form['juros'])
            meses = int(request.form['meses'])

            #lógica do exercicio
            if inicial > 0 and meses > 0:
                juros = inicial * (juros / 100) * meses
                montante = inicial + juros
            else:
                erro = "Por favor, insira valores válidos para o investimento."

        except ValueError:
            erro = "Informação inválida, digite números válidos."
        except Exception as erro2:
            erro = (f"Ocorreu um erro inesperado:", {erro2})

    return render_template('index.html', inicial=inicial, juros=juros, meses=meses, montante=montante, erro=erro)

if __name__ == '__main__':
    app.run(debug=True, port=5000)