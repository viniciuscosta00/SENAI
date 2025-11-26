import psycopg2 
import psycopg2.extras
from flask import Flask
from psycopg2 import OperationalError
from flask import Flask, request, render_template

def criar_conexao_postgres(name, user, password, host, port): #estabelecendo conexão com as informações necessárias:
    connection = None
    try:
        connection = psycopg2.connect(
            name = name, 
            user = user,
            password =  password,
            host = host,
            port = port
        
    )
        print("Conexão estabelecida!")
        return connection
    except OperationalError as e: #utilizando o OperationalError para lidar com possíveis erros de conexão
        print("Erro ao conectar com o banco de dados: '{e}' ")
        print("Verifique se o servidor PostgreSQL está ativo e se as credenciais estão corretas.")
        return None
    
if __name__ == '__main__':
    print("Tentando estabelecer a conexão...")
        #retorno da conexão
    conexao_ativa = criar_conexao_postgres(user, password, host, port, name)
    print(f"Status da conexão: {conexao_ativa.status}")
    
    
    #mostrando se a conexão deu certo
    if conexao_ativa:
        print("Conexão ok. Bem sucedida")
        
        #fechando a conexao
        conexao_ativa.close()
        print("Conexão fechada.")
    else:
        print("Falha na conexão")
        
    

#criando a rota /testar_conexao

@app.route('/testar_conexao', methods=['GET', 'POST'])
def testar_conexao():
    status_message = None
    
    if request.method == 'POST':
        db_user = request.form.get('username')
        db_password = request.form.get('password')
        db_host = request.form.get('host')
        db_port = request.form.get('port')
        db_name = request.form.get('database')

        connection = criar_conexao_postgres(user, password, host, port, name)
        
        if connection:
            connection.close()
            status_message = "Conectado!"
        else:
            status_message = "Falha na Conexão, verifique as credenciais."
            
    return render_template('teste_conexao.html', status_message=status_message)
