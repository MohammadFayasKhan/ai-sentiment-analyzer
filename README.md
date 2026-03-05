<h1 align="center">🤖 AI Sentiment Analyzer</h1>

<p align="center">
  <b>A terminal-based NLP tool that uses a pre-trained AI model to detect the emotional tone of any text — instantly.</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/AI-NLP%20%7C%20VADER-blueviolet?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Library-NLTK-green?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Day-5%20of%20Daily%20Build-orange?style=for-the-badge" />
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" />
  <a href="https://www.linkedin.com/in/mohammadfayaskhan">
    <img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" />
  </a>
</p>

---

## 📖 About

This is **Day 5** of my daily project-building challenge — one project shipped every single day until I land my first dev role.

Today I stepped into **AI & NLP**. This tool uses **VADER** (Valence Aware Dictionary and sEntiment Reasoner) — a pre-trained NLP model from NLTK — to analyze the emotional tone of any text you type.

> **Enter any text → Get instant sentiment analysis powered by a real AI model.**

No API keys. No internet required after setup. Runs 100% locally.

---

## ✨ Features

- 🧠 Powered by **VADER** — a real pre-trained NLP sentiment model
- 🟢🟡🔴 Labels sentiment as **Positive / Neutral / Negative**
- 📊 Shows a **compound score** (-1.0 to +1.0) and percentage breakdown
- 📝 **Sentence-by-sentence analysis** for multi-sentence input
- 🔁 **Interactive loop** — analyze multiple texts without restarting
- ⚡ No API key, no internet needed after first run

---

## 🧠 What is VADER?

VADER is a **lexicon and rule-based sentiment analysis tool** specifically designed for social media text. It's:
- Pre-trained and ready to use out of the box
- Aware of capitalization, punctuation, emojis, and slang
- A real ML/NLP model included in the `nltk` library

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3 | Core scripting language |
| `nltk` | NLP toolkit — provides VADER and tokenization |
| `VADER` | Pre-trained sentiment analysis model |

---

## 📁 Project Structure

```
day5/
├── sentiment_analyzer.py   # Core AI script
├── requirements.txt        # Dependencies
├── .gitignore              # Ignores cache, venv, nltk_data
├── LICENSE                 # MIT License
└── README.md               # You're here!
```

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/MohammadFayasKhan/ai-sentiment-analyzer.git
cd ai-sentiment-analyzer
```

### 2. Set up a virtual environment
```bash
python -m venv .venv
source .venv/bin/activate   # macOS/Linux
.venv\Scripts\activate      # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the analyzer
```bash
python sentiment_analyzer.py
```

The VADER lexicon downloads automatically on the first run.

---

## 💡 How It Works

```python
from nltk.sentiment.vader import SentimentIntensityAnalyzer

sia = SentimentIntensityAnalyzer()
scores = sia.polarity_scores("I absolutely love this project!")

# scores = {'neg': 0.0, 'neu': 0.295, 'pos': 0.705, 'compound': 0.6696}
# compound >= 0.05  → Positive
# compound <= -0.05 → Negative
# otherwise         → Neutral
```

VADER returns four scores:
- **`compound`** — overall sentiment score from -1.0 (most negative) to +1.0 (most positive)
- **`pos / neu / neg`** — proportion of text that falls into each category

---

## 📊 Example Output

```
==================================================
       🤖 AI Sentiment Analyzer (VADER)
==================================================
Powered by NLTK VADER — a pre-trained NLP model
Type 'quit' to exit.

Enter text to analyze:
> I love building projects every day! This challenge is amazing.

  Overall Sentiment : 🟢 Positive
  Compound Score    : +0.7650  (range: -1.0 to +1.0)
  Breakdown →  Positive: 52.30%  |  Neutral: 47.70%  |  Negative: 0.00%

  📝 Sentence-by-sentence breakdown (2 sentences):
     1. 🟢 Positive  [+0.660] — "I love building projects every day!"
     2. 🟢 Positive  [+0.571] — "This challenge is amazing."
```

---

## 🧠 Skills Demonstrated

- ✅ Natural Language Processing (NLP) fundamentals
- ✅ Using pre-trained AI models (VADER)
- ✅ NLTK library integration
- ✅ Text tokenization and sentence segmentation
- ✅ Sentiment scoring and classification logic
- ✅ Interactive terminal UI design

---

## 📅 Daily Build Challenge

This is **Day 5** of a public challenge where I build one project every day.  
Follow along on [LinkedIn](https://www.linkedin.com/in/mohammadfayaskhan) as I post daily updates.

| Day | Project | Repo |
|-----|---------|------|
| 01 | QR Code Generator | [View →](https://github.com/MohammadFayasKhan/qr-code-generator) |
| 02 | Internet Speed Test | [View →](https://github.com/MohammadFayasKhan/Internet-Speed-Test) |
| 03 | Password Strength Checker | [View →](https://github.com/MohammadFayasKhan/password-strength-checker) |
| 04 | PDF Merger | [View →](https://github.com/MohammadFayasKhan/Pdf-Merger) |
| 05 | AI Sentiment Analyzer | ✅ You're here |
| 06 | Coming soon... | ⏳ |

---

## 📄 License

This project is licensed under the **MIT License** — see [LICENSE](LICENSE) for details.

---

<p align="center">
  Made with ❤️ as part of a daily build challenge · <b>Day 5 of ∞</b><br/>
  <a href="https://www.linkedin.com/in/mohammadfayaskhan">Connect with me on LinkedIn</a> · <a href="https://github.com/MohammadFayasKhan">More projects on GitHub</a>
</p>
