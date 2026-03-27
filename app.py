from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    inicial = None
    juros = None
    juros_calc = None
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
            acao = request.form.get('acao')
            if inicial > 0 and meses > 0:
                if acao == 'simples':
                    juros_calc = inicial * (juros / 100) * meses
                    montante = inicial + juros_calc

                elif acao == 'composto':
                    montante = inicial * (1 + (juros / 100)) ** meses
                    juros_calc = montante - inicial

                #Arredondar para 2 casas decimais
                montante = round(montante, 2)
                juros_calc = round(juros_calc, 2)

            else:
                erro = "O valor inicial e os meses devem ser maiores que zero."
    
        except ValueError:
            erro = "Informação inválida, digite números válidos."
        except Exception as erro2:
            erro = f"Ocorreu um erro inesperado: {erro2}"

    return render_template('index.html', inicial=inicial, juros=juros, meses=meses, montante=montante, erro=erro, juros_calc=juros_calc)

if __name__ == '__main__':
    app.run(debug=True, port=5000)