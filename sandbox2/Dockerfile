FROM python:3.13.2

WORKDIR /app

COPY . .

RUN pip install -r requirements.txt
RUN mkdir -p /app/data/

CMD ["python", "main.py"]