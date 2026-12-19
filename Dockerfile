FROM python:3.12-alpine AS builder
RUN apk add --no-cache build-base postgresql-dev
WORKDIR /build
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

FROM python:3.12-alpine
RUN apk add --no-cache libpq
WORKDIR /app
COPY --from=builder /install /usr/local
COPY app.py .
ENV PYTHONUNBUFFERED=1
EXPOSE 8000
CMD ["python", "app.py"]
