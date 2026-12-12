FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN --mount=type=bind,source=wheels,target=/packages python -m pip install --no-index --find-links=/packages -r requirements.txt
COPY --chmod=644 practice/*.py ./
COPY --chmod=644 data/rules.csv data/cities.csv ./data/
RUN chmod 755 /app /app/data
USER 10001
CMD ["python","-m","uvicorn","service:app","--host","0.0.0.0","--port","8000"]
