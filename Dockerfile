# Use uma imagem base oficial do Python 3.9
FROM python:3.9-slim

# Defina o diretório de trabalho no container
WORKDIR /app

# Opcional: Atualize o pip
RUN pip install --upgrade pip

# Copie o arquivo requirements.txt para o container
COPY requirements.txt requirements.txt

# Instale as bibliotecas necessárias usando o requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copie o restante dos arquivos (como app.py) para o container
COPY . .

# Defina o comando para ser executado quando o container iniciar
CMD ["python", "./app.py"]
