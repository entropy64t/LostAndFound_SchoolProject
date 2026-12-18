FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

RUN apt-get update && apt-get install -y tzdata

COPY . .

EXPOSE 5000

RUN pybabel compile -d lostandfound/translations

# debug cmd
# CMD ["gunicorn", "app:app", "--bind", "0.0.0.0:8000", "--log-level", "debug", "--error-logfile", "-", "--capture-output"]
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "app:app"]
