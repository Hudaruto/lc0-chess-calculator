
FROM python:3.11-slim

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y --no-install-recommends \
    lc0 \
    wget \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

RUN mkdir -p /app/weights \
    && wget -q "https://training.lczero.org/get_network?sha=f404e156ceb2882470fd8c032b8754af0fa0b71168328912eaef14671a256e34" \
    -O /app/weights/network.pb.gz

RUN LC0_BIN="$(command -v lc0)" \
    && ln -s "$LC0_BIN" /usr/local/bin/lc0-real \
    && printf '#!/bin/sh\nexec /usr/local/bin/lc0-real --weights=/app/weights/network.pb.gz "$@"\n' \
    > /usr/local/bin/lc0 \
    && chmod +x /usr/local/bin/lc0

COPY main.py .

CMD ["sh", "-c", "uvicorn main:app --host 0.0.0.0 --port ${PORT:-10000}"]
