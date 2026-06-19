FROM python:3.10-slim

WORKDIR /app

RUN pip install gdown

RUN gdown --folder 11vAtNLalxHIvAS91ZTm84K2okvuks_vb -O ./spam_model

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000
CMD ["python", "server.py"]
