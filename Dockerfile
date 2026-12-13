FROM python:3.12-slim
WORKDIR /app
COPY app.py .
ENV PYTHONUNBUFFERED=1
ENV DB_PATH=/data/app.db
EXPOSE 8000
CMD ["python", "app.py"]

