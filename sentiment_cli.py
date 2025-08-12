import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

# Télécharger le lexique au besoin
try:
    sia = SentimentIntensityAnalyzer()
except LookupError:
    nltk.download("vader_lexicon")
    sia = SentimentIntensityAnalyzer()

print("📝 Tape une phrase (ou 'quit' pour arrêter) :")
while True:
    txt = input("> ").strip()
    if txt.lower() in {"quit", "exit"}:
        print("Bye!")
        break
    scores = sia.polarity_scores(txt)
    label = "positif" if scores["compound"] > 0.05 else "négatif" if scores["compound"] < -0.05 else "neutre"
    print(f"→ Sentiment: {label} | scores: {scores}")
