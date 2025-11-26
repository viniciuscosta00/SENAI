import psycopg2
from psycopg2 import OperationalError


# credenciais do banco (strings, sem vírgulas)
DB_USER = 'postgres'
DB_PASSWORD = 'wcc@2023'
DB_NAME = 'teste_conexao'


def criar_conexao_postgres(): #estabelecendo conexão com as informações necessárias:
    connection = None
    try:
        connection = psycopg2.connect(
            name = DB_NAME, 
            user = DB_USER,
            password =  DB_PASSWORD,
            host = DB_HOST,
            port = DB_PORT
        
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
    conexao_ativa = criar_conexao_postgres()
    print(f"Status da conexão: {conexao_ativa.status}")
    
    
    #mostrando se a conexão deu certo
    if conexao_ativa:
        print("Conexão ok. Bem sucedida")
        
        #fechando a conexao
        conexao_ativa.close()
        print("Conexão fechada.")
    else:
        print("Falha na conexão")
    
    
            
        
    