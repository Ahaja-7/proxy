FROM python:3.12-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends default-mysql-server default-mysql-client \
    && rm -rf /var/lib/apt/lists/*

COPY start.sh /start.sh

RUN chmod +x /start.sh

CMD ["/start.sh"]
