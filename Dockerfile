# 1. Imagen base ligera
FROM python:3.10-slim

# 2. Configuración de seguridad: No correr como usuario root
RUN useradd -m sentineluser
WORKDIR /app

# 3. Instalación de dependencias
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copiar código y cambiar permisos
COPY . .
RUN chown -R sentineluser:sentineluser /app

# 5. Usuario no privilegiado (Ciberseguridad)
USER sentineluser

# 6. Comando de ejecución
CMD ["python", "monitor.py"]