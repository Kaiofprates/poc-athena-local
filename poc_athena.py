import pandas as pd
from trino.dbapi import connect
import time

def main():
    # Conectando ao Trino (simulando Athena)
    print("Conectando ao banco de dados...")
    conn = connect(
        host="localhost",
        port=8080,
        user="python_script",
        catalog="memory",
        schema="default",
    )
    cur = conn.cursor()

    # Criando o schema e tabela
    print("Criando tabela e inserindo dados de teste...")
    cur.execute("CREATE SCHEMA IF NOT EXISTS memory.default")
    cur.fetchall()
    
    cur.execute("DROP TABLE IF EXISTS memory.default.vendas")
    cur.fetchall()
    
    cur.execute("""
        CREATE TABLE memory.default.vendas (
            id integer,
            produto varchar,
            quantidade integer,
            preco double
        )
    """)
    cur.fetchall()

    # Inserindo dados
    print("Populando dados...")
    cur.execute("INSERT INTO memory.default.vendas VALUES (1, 'Notebook', 2, 3500.50), (2, 'Mouse', 10, 50.0), (3, 'Teclado', 5, 120.0)")
    cur.fetchall()

    # Consulta (Query simulação Athena)
    print("Executando a query...")
    query = "SELECT * FROM memory.default.vendas WHERE quantidade > 1"
    
    # Usando pandas para facilitar leitura e exportação
    df = pd.read_sql(query, conn)
    print("Resultados:")
    print(df)
    
    # Salvando em Excel
    print("Salvando no Excel...")
    excel_file = 'resultado_athena.xlsx'
    df.to_excel(excel_file, index=False)
    print(f"Salvo com sucesso em {excel_file}")

if __name__ == "__main__":
    # Esperando o Trino iniciar (caso recém subido)
    time.sleep(2)
    main()
