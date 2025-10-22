FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["pytest", "-v", "--maxfail=1", "--disable-warnings"]
