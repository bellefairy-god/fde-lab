FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN --mount=type=bind,source=wheels,target=/wheels python -m pip install --no-index --find-links=/wheels -r requirements.txt
ARG COURSE=rag
COPY --chmod=644 ${COURSE}/*.py ./
USER 10001
CMD ["python","-m","uvicorn","server:app","--host","0.0.0.0","--port","8000"]
