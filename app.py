from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# Função para conectar ao banco de dados
def conectar_db():
    conn = sqlite3.connect('agendamentos.db')
    return conn

# Criar a tabela se ela não existir
def criar_tabela():
    conn = conectar_db()
    cursor = conn.cursor()
    # CORREÇÃO: Removido o AUTO_INCREMENT separado, no SQLite INTEGER PRIMARY KEY já resolve.
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS agendamentos (
            id INTEGER PRIMARY KEY,
            nome TEXT NOT NULL,
            telefone TEXT NOT NULL,
            modelo_carro TEXT NOT NULL,
            tipo_pelicula TEXT NOT NULL,
            data_agendamento TEXT NOT NULL,
            horario_agendamento TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# Rota principal (carrega o formulário)
@app.route('/')
def index():
    return render_template('index.html')

# Rota para receber os dados do formulário
@app.route('/agendar', methods=['POST'])
def agendar():
    if request.method == 'POST':
        # Captura os dados das tags 'name' do HTML
        nome = request.form['nome']
        telefone = request.form['telefone']
        carro = request.form['carro']
        pelicula = request.form['tipo-pelicula']
        data = request.form['data']
        horario = request.form['horario']

        # Salva no banco de dados
        conn = conectar_db()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO agendamentos (nome, telefone, modelo_carro, tipo_pelicula, data_agendamento, horario_agendamento)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (nome, telefone, carro, pelicula, data, horario))
        
        conn.commit()
        conn.close()

        return "<h1>Agendamento realizado com sucesso!</h1><a href='/'>Voltar</a>"

if __name__ == '__main__':
    criar_tabela()
    app.run(debug=True)