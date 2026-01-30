FROM python:3.9-slim

# LibreOfficeと日本語フォントのインストール
RUN apt-get update && apt-get install -y \
    libreoffice \
    fonts-noto-cjk \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .

# Cloud Run向けのポート設定
ENV PORT=8080
CMD streamlit run app.py --server.port=8080 --server.address=0.0.0.0