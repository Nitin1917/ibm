"""Spam detection agent: observe -> run checks -> decide -> recommend."""
import re
from pathlib import Path
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

DATA = Path(__file__).parent / "data" / "emails.csv"

# (check name, pattern, weight)
CHECKS = [
    ("Pressures you to act fast", r"\b(urgent|immediately|act now|expires?|within \d+ hours?|last chance)\b", 0.3),
    ("Promises money or prizes", r"\b(winner|won|prize|lottery|free|cash|reward|jackpot)\b|[$₹£]\s?\d", 0.3),
    ("Asks for private details", r"\b(password|otp|pin|cvv|bank details|verify your (account|identity))\b", 0.4),
    ("Contains a risky link", r"(https?://\d+\.\d+|bit\.ly|tinyurl|https?://\S+\.(xyz|top|click|ru))", 0.5),
    ("Pushes you to click", r"\b(click (here|below|this)|claim|download now)\b", 0.2),
    ("Shouts in capitals or !!!", r"(?-i:\b[A-Z]{4,}\b.*\b[A-Z]{4,}\b)|!{2,}", 0.2),
]


class SpamAgent:
    def __init__(self):
        self.data = pd.read_csv(DATA)
        self.train()

    def train(self):
        self.model = make_pipeline(TfidfVectorizer(stop_words="english", ngram_range=(1, 2)),
                                   MultinomialNB(alpha=0.3))
        self.model.fit(self.data.text, self.data.label)

    def learn(self, text, label):
        """Remember a correction for this session and retrain."""
        self.data.loc[len(self.data)] = {"label": label, "text": text}
        self.train()

    def analyze(self, text):
        ml = self.model.predict_proba([text])[0][list(self.model.classes_).index("spam")]
        flags, words, rules = [], [], 0.0
        for name, pattern, weight in CHECKS:
            found = [m.group(0) for m in re.finditer(pattern, text, re.I)]
            if found:
                flags.append(name)
                words += found
                rules += weight
        score = 0.6 * ml + 0.4 * min(rules, 1.0)
        if score >= 0.65:
            verdict, action = "SPAM", "Move it to spam. Don't click links or reply."
        elif score >= 0.4:
            verdict, action = "SUSPICIOUS", "Check the sender through a channel you trust before acting."
        else:
            verdict, action = "SAFE", "Looks normal. Still take care with unexpected links."
        return {"score": float(score), "ml": float(ml), "flags": flags,
                "words": words, "verdict": verdict, "action": action}
