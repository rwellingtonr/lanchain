FROM python:3.15.3-alpine

WORKDIR /notbooks

COPY . .

RUN apk update && apk add bash
RUN pip install -r requirements.txt
