def predict_topic(model, vectorizer, text):
    X = vectorizer.transform([text])
    return model.predict(X)[0]