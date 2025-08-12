# Sentiment Analyzer (NLP with NLTK VADER)
Sentiment Analyzer (NLP with NLTK VADER)
A lightweight command-line tool that analyzes the sentiment of any sentence (positive / neutral / negative) using NLTK’s VADER. Perfect for short texts like reviews, tweets, or comments.

✨ Features
Real-time CLI input (quit to exit)

Probabilistic sentiment scores (neg, neu, pos, compound)

Auto-downloads the VADER lexicon on first run

Minimal dependencies, runs anywhere Python runs

🔧 Tech Stack
Python 3.8+

NLTK (VADER sentiment analyzer)

🚀 Quick Start
bash
Copier
Modifier
# 1) Create & activate a virtual environment (optional but recommended)
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
# source .venv/bin/activate

# 2) Install dependency
pip install nltk

# 3) Run the app
python sentiment_cli.py
On first run, the script will download the VADER lexicon automatically.

🧠 How It Works
Uses SentimentIntensityAnalyzer from NLTK VADER

Returns four scores:

neg (negative), neu (neutral), pos (positive), and compound (overall)

Labeling rule of thumb:

compound > 0.05 → positive

compound < -0.05 → negative

otherwise → neutral

🖥️ Demo
yaml
Copier
Modifier
$ python sentiment_cli.py
📝 Tape une phrase (ou 'quit' pour arrêter) :
> I love this course, it's amazing!
→ Sentiment: positif | scores: {'neg': 0.0, 'neu': 0.36, 'pos': 0.64, 'compound': 0.7783}
> This was the worst movie ever...
→ Sentiment: négatif | scores: {'neg': 0.61, 'neu': 0.39, 'pos': 0.0, 'compound': -0.7003}
> It's okay, nothing special.
→ Sentiment: neutre | scores: {'neg': 0.0, 'neu': 0.84, 'pos': 0.16, 'compound': 0.1511}
> quit
Bye!
📁 Project Structure
bash
Copier
Modifier
sentiment-analyzer/
├─ sentiment_cli.py      # CLI app (reads input, prints sentiment)
└─ README.md             # You are here
🧩 Code (main snippet)
python
Copier
Modifier
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

# Initialize VADER; download lexicon if missing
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
🛠 Troubleshooting
NLTK LookupError (lexicon not found): first run downloads it automatically. If needed:

python
Copier
Modifier
import nltk; nltk.download("vader_lexicon")
Encoding issues on Windows: use the terminal in UTF-8 or Visual Studio Code’s integrated terminal.

📈 Roadmap
 Batch mode: analyze a CSV of reviews (batch_predict.py)

 Simple Streamlit UI for the web

 Dockerfile for easy deployment

 Unit tests (pytest)

📜 License
MIT — free to use, modify, and share.


