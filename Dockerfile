FROM python:3.12-slim
WORKDIR /app
COPY simulador.py resumo-000.md prompt-po.txt ./
ENTRYPOINT ["python", "/app/simulador.py"]
