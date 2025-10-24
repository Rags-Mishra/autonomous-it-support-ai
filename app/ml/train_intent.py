import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import joblib
from pathlib import Path


HERE = Path(__file__).resolve().parent
DATA = HERE / "data" / "english_tickets.csv"
OUT = HERE.parent.parent / "models"
OUT.mkdir(parents=True, exist_ok=True)




def train():
    df = pd.read_csv(DATA)
    
    df["text"] = df["subject"] + " " + df["body"]
    X = df['text'].astype(str).values
    y = df['queue'].astype(str).values


    vec = TfidfVectorizer(max_features=3000, ngram_range=(1,2))
    Xv = vec.fit_transform(X)


    clf = LogisticRegression(max_iter=1000)
    clf.fit(Xv, y)


    joblib.dump(vec, OUT / "vec.joblib")
    joblib.dump(clf, OUT / "intent_clf.joblib")
    print("Saved models to:", OUT)


if __name__ == "__main__":
    train()