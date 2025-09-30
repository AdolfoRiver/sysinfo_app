# Imagen base
FROM python:3.9-slim

# Establecer directorio de trabajo
WORKDIR /app

# Copiar archivos
COPY . .

# Instalar dependencias
RUN pip install flask

# Exponer el puerto 8080
EXPOSE 8080

# Comando para ejecutar la app
CMD ["python", "app.py"]

