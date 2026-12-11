FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir -r requirements.txt
RUN python scripts/bootstrap.py
EXPOSE 8501
CMD ["streamlit","run","app.py","--server.address=0.0.0.0"]
