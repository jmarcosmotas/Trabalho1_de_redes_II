FROM ubuntu
RUN apt update && \
    apt install -y python3 net-tools iputils-ping
WORKDIR /app


