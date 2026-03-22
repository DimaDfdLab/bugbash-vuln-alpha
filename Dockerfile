FROM ubuntu:latest
RUN apt-get update && apt-get install -y curl
USER root
EXPOSE 22
