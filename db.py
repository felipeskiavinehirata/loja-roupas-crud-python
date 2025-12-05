import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv
import os

# Carrega variáveis do .env
load_dotenv()

def criar_conexao():
    try:
        conexao = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME"),
            port=os.getenv("DB_PORT")
        )
        if conexao.is_connected():
            # print("Conexão bem-sucedida ao banco de dados")
            return conexao
    except Error as e:
        print("Erro ao conectar no MySQL:", e)
        return None

def fechar_conexao(conexao):
    if conexao and conexao.is_connected():
        conexao.close()
        # print("Conexão ao banco de dados fechada")
