FROM python:3.10-slim

WORKDIR /app

COPY ./app /app 

RUN pip3 install --no-cache-dir -r requirements.txt 

CMD ["uvicorn", "bpe_api:app", "--host", "0.0.0.0", "--port", "8000"]