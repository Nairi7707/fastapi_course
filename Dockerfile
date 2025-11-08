FROM python:3.13

COPY . .

RUN pip install -r requirments.txt

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "80"]