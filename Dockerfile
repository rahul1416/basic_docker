# install python --> base layer

FROM python:3.10-slim

# set working dir /
WORKDIR /app

# copy the file
COPY ./app .

# install packages

RUN pip install --no-cache-dir -r requirement.txt 

# install 
RUN python -m nltk.downloader stopwords wordnet


# expose port for the flask app
EXPOSE 8501

# final cmd statement
CMD streamlit run app.py