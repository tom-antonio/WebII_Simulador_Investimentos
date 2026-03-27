# Simulador de Investimentos

## Descrição
Projeto acadêmico desenvolvido com Flask para simular investimentos a partir de um capital inicial, taxa de juros mensal e período em meses.

## Objetivo
Aplicar conceitos de desenvolvimento web e matemática financeira, incluindo:
- uso de formulário HTML;
- processamento de dados com Flask;
- cálculo de juros simples e juros compostos;
- validação básica de entrada.

## Tecnologias
- Python 3
- Flask
- HTML5
- PicoCSS (CDN)

## Estrutura do Projeto
```text
WebII_Simulador_Investimentos/
|-- app.py
|-- templates/
|   |-- index.html
```

## Como Executar
1. Instale o Flask:
```bash
pip install flask
```

2. Execute a aplicação:
```bash
python app.py
```

3. Acesse no navegador:
```text
http://localhost:5000
```

## Funcionamento
O sistema recebe:
- capital inicial;
- taxa de juros mensal (%);
- tempo em meses;
- tipo de cálculo (simples ou composto).

Retorna:
- juros acumulados;
- montante final.

## Observação Acadêmica
Este projeto possui finalidade educacional e não substitui ferramentas profissionais de análise financeira.
