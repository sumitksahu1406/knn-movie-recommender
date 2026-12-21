FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt setup.py ./
COPY movie_recommender ./movie_recommender
RUN pip install --no-cache-dir -r requirements.txt

COPY config ./config
COPY main.py app.py ./

RUN python main.py

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.address=0.0.0.0", "--server.port=8501"]