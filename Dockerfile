# install python --> base layer

FROM python:3.10-slim

# set working dir /
WORKDIR /app

# copy the file
COPY ./app/requirement.txt .

# install packages

RUN pip install --no-cache-dir -r requirement.txt 

# install 
RUN python -m nltk.downloader stopwords wordnet

COPY ./app/ .

# add env Varianble
ENV PORT = 5000 

# expose port for the flask app
EXPOSE 8501



# final cmd statement
CMD [ "python", "app.py"]

## docker run --name first --env PORT=8080 -d -p8501:8501 sentimental-analysis-app:latest
## docker exec -it e0d8bc34f23c51f5a3e3dd6a9531feca462c114fb2968918e7576f6579df4159 /bin/bash

## docker run --name first --env-file .env  PORT=8080 -d -p8501:8501 sentimental-analysis-app:latest
