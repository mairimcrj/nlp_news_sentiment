import pandas as pd

from src.ingest_rss import fetch_bbc_headlines
#from src.preprocess import preprocess import clean_text
from src.sentiment import get_sentiment
#from topic_model import predict_topic

""""
def run_pipeline(model, vectorizer):

    headlines = fetch_bbc_headlines()

    results = []

    for h in headlines:
        cleaned = clean_text(h)

        topic = predict_topic(model, vectorizer, cleaned)
        sentiment = get_sentiment(cleaned)

        results.append({
            "headline": h,
            "topic": topic,
            "sentiment": sentiment
        })

    df = pd.DataFrame(results)
    return df
"""
def main():

    headlines = fetch_bbc_headlines()

    data =[]
    for h in headlines:

        sentiment = get_sentiment(h)

        data.append({
            "headline": h,
            "sentiment": sentiment
        })
        df = pd.DataFrame(data)

        # save to csv
        df.to_csv("data/bbc_headlines.csv", index=False)
        print(df.head())

if __name__ == "__main__":
    main()
    #print("Run this from notebook or main.py after loading model")