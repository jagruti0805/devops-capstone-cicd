
FROM python:3.12-slim

RUN apt-get update && apt-get upgrade -y \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY app.py .

EXPOSE 8000

LABEL org.opencontainers.image.source="https://github.com/jagruti0805/DevOps-Capstone-Project"

USER nobody

CMD ["python", "app.py"]
