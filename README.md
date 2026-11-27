# Controle Financeiro com Interface Gráfica (Python)

Aplicativo de desktop para controle de gastos pessoais, com interface gráfica em modo escuro e gráfico de distribuição por categoria. Os gastos são salvos em um arquivo de texto.

Existe também a versão para terminal, com ganhos, saldo e limite de gastos: [controle-financeiro-python](https://github.com/RennanAzevedo90/controle-financeiro-python).

## Funcionalidades

- Cadastro de gastos com descrição, valor e categoria
- Validação dos campos: todos são obrigatórios e o valor precisa ser um número (aceita vírgula ou ponto)
- Total gasto atualizado ao abrir o programa e a cada novo registro
- Gráfico de pizza com a distribuição dos gastos por categoria, em porcentagem
- Limpeza do histórico com pedido de confirmação
- Salvamento automático em `historico_financeiro.txt`

## Tecnologias

- Python 3
- [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter) para a interface
- [Matplotlib](https://matplotlib.org/) para o gráfico
- Tkinter (`messagebox`) para as janelas de aviso e confirmação

## Como rodar

1. Instale o [Python 3](https://www.python.org/downloads/)
2. Clone este repositório:
   ```
   git clone https://github.com/RennanAzevedo90/controle-financeiro-python-gui.git
   ```
3. Entre na pasta e instale as bibliotecas:
   ```
   cd controle-financeiro-python-gui
   pip install customtkinter matplotlib
   ```
4. Execute o programa:
   ```
   python app_grafico.py
   ```

## Como usar

1. Preencha a descrição, o valor e a categoria do gasto e clique em **Salvar Transação**
2. Use **Calcular Total** para atualizar o total gasto
3. Clique em **Ver Gráfico** para ver a distribuição dos gastos por categoria
4. Use **Limpar** para apagar todo o histórico (o programa pede confirmação)

Cada gasto é salvo em uma linha do arquivo `historico_financeiro.txt`, no formato `descrição;valor;categoria`.

## O que pratiquei neste projeto

- Criação de interface gráfica com CustomTkinter (campos, botões, rótulos e layout)
- Funções ligadas a botões (eventos)
- Validação de entrada com `try/except`
- Leitura, escrita e remoção de arquivos de texto
- Uso de dicionário para somar os gastos por categoria
- Geração de gráfico de pizza com Matplotlib

## Melhorias futuras

- Registrar também ganhos e mostrar o saldo
- Editar ou apagar gastos individualmente
- Salvar o histórico em um banco de dados SQLite
- Usar uma lista de categorias para escolher, em vez de digitar
