FROM python:3.12-slim@sha256:6c4dd321d176d61ea848dc8c73a4f7dbae8f70e0ee48bb411ea2f045b599fa8e

RUN apt-get update && apt-get install -y --no-install-recommends \
    tmux asciinema \
    && rm -rf /var/lib/apt/lists/*

RUN python3 -m venv /opt/verifier-venv \
    && /opt/verifier-venv/bin/pip install --no-cache-dir \
        pytest==8.4.1 pytest-json-ctrf==0.3.5 pytest-timeout==2.3.1

WORKDIR /app

COPY access.log /app/access.log

CMD ["/bin/bash"]
