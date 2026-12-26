FROM python:3.12-slim
LABEL org.opencontainers.image.source="https://github.com/cigdem-gokdas/SherlockAi" \
      org.opencontainers.image.description="SherlockAI: Türkçe, yapay zekâ destekli detektiflik oyunu"
WORKDIR /app
COPY pyproject.toml README.md ./
COPY src src
RUN pip install --no-cache-dir .
COPY data data
COPY web web
ENV SHERLOCKAI_ROOT=/app
USER nobody
EXPOSE 8000
CMD ["uvicorn", "sherlock_ai.api:app", "--host", "0.0.0.0", "--port", "8000"]
