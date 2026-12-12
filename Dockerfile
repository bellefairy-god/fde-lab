FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN --mount=type=bind,source=wheels,target=/wheels pip install --no-index --find-links=/wheels -r requirements.txt
COPY --chmod=644 lab.py api.py ./
COPY --chmod=644 data/rules.csv data/
RUN chmod 755 /app/data
USER 10001
CMD ["python","-m","uvicorn","api:app","--host","0.0.0.0","--port","8000"]
