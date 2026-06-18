FROM python:3.11-slim

WORKDIR /app

# Installer Flask uniquement
RUN pip install --no-cache-dir flask==3.0.0

# Copier le code
COPY app.py .

# Port exposé (même valeur que dans DevBoard)
EXPOSE 5000

# Démarrage
CMD ["python", "app.py"]
