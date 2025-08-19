import psycopg2
import os
import time

def get_connection(retries=10, delay=2):
    for i in range(retries):
        try:
            conn = psycopg2.connect(
                host=os.environ.get("DB_HOST"),
                database=os.environ.get("DB_NAME"),
                user=os.environ.get("DB_USER"),
                password=os.environ.get("DB_PASSWORD")
            )
            return conn
        except psycopg2.OperationalError as e:
            print(f"Tentativa {i+1}/{retries} falhou: {e}")
            time.sleep(delay)
    raise Exception("Não foi possível conectar ao banco de dados após várias tentativas.")

def init_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS pokemon (
            id SERIAL PRIMARY KEY,
            nome TEXT NOT NULL,
            descricao TEXT,
            tipos TEXT,
            altura REAL,
            peso REAL,
            geracao INTEGER,
            habilidades TEXT,
            imagem_url TEXT
        );
    """)
    conn.commit()
    cur.close()
    conn.close()
