# Imagen base de Python
FROM python:3.11-slim

# Directorio de trabajo dentro del contenedor
WORKDIR /app

# Copiar los requerimientos e instalarlos
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el resto del proyecto al contenedor
COPY . .

# Variable de entorno para Flask
ENV FLASK_APP=run.py

# Comando para ejecutar Flask
CMD ["flask", "run", "--host=0.0.0.0", "--port=8000"]
