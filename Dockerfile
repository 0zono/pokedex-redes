FROM python:3.11-slim

WORKDIR /app

# Copia todos os arquivos para dentro do container
COPY . .

# Instala bibliotecas necessárias para o psycopg2
RUN apt update && apt install -y gcc libpq-dev

# Instala as dependências Python
RUN pip install --no-cache-dir -r app/requirements.txt

# Inicia a aplicação
CMD ["python", "app/main.py"]
