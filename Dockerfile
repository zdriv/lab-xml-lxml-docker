FROM python:3.12-alpine

# Dependencias nativas para compilar lxml en Alpine
RUN apk add --no-cache gcc g++ libxml2-dev libxslt-dev

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .

CMD ["python", "validar.py"]