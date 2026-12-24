"""Content-based recommender: TF-IDF features + cosine similarity."""
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from data import MOVIES, parse


class Recommender:
    def __init__(self, records):
        self.df = pd.DataFrame(records).drop_duplicates("title").reset_index(drop=True)
        # Genres are repeated so they weigh more than single keywords.
        soup = (self.df["genres"] + " ") * 2 + self.df["keywords"]
        self.sim = cosine_similarity(TfidfVectorizer(stop_words="english").fit_transform(soup))

    def recommend(self, title, n=5):
        matches = self.df.index[self.df["title"].str.lower() == title.lower()]
        if not len(matches):
            raise ValueError(f"'{title}' is not in the catalogue")
        i = matches[0]
        order = self.sim[i].argsort()[::-1]
        picks = [j for j in order if j != i and self.sim[i][j] > 0][:n]
        out = self.df.iloc[picks].copy()
        out["score"] = self.sim[i][picks].round(3)
        return out


def load():
    return Recommender(parse(MOVIES))
