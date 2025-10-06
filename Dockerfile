# syntax=docker/dockerfile:1
FROM python:3.11.4-slim-bullseye
WORKDIR /app
COPY . .
RUN pip3 install -r requirements.txt
EXPOSE 8001
CMD [ "python3", "-u" , "app.py"]