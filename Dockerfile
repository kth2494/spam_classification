FROM python:3.10-slim

WORKDIR /app

# gdown 먼저 설치 (Drive 다운로드 도구)
RUN pip install gdown

# ↓ 여기에 본인 폴더 ID 넣기
RUN gdown --folder 11vAtNLalxHIvAS91ZTm84K2okvuks_vb --output ./spam_model

# 나머지 패키지 설치
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000
CMD ["python", "server.py"]
