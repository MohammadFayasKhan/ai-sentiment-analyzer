# AI Sentiment Analyzer
# Uses VADER (Valence Aware Dictionary and sEntiment Reasoner) — a pre-trained
# NLP model from NLTK — to analyze the emotional tone of any text you enter.

import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer

# Download the VADER lexicon (only needed once)
nltk.download("vader_lexicon", quiet=True)


def get_label(compound):
    """Map compound score to a human-readable sentiment label."""
    if compound >= 0.05:
        return "🟢 Positive"
    elif compound <= -0.05:
        return "🔴 Negative"
    else:
        return "🟡 Neutral"


def analyze(text, sia):
    """Run VADER sentiment analysis and return scores + label."""
    scores = sia.polarity_scores(text)
    label = get_label(scores["compound"])
    return scores, label


def main():
    print("=" * 50)
    print("       🤖 AI Sentiment Analyzer (VADER)")
    print("=" * 50)
    print("Powered by NLTK VADER — a pre-trained NLP model")
    print("Type 'quit' to exit.\n")

    sia = SentimentIntensityAnalyzer()

    while True:
        text = input("Enter text to analyze:\n> ").strip()

        if text.lower() in ("quit", "exit", "q"):
            print("\nGoodbye! 👋")
            break

        if not text:
            print("⚠️  Please enter some text.\n")
            continue

        scores, label = analyze(text, sia)

        print(f"\n  Overall Sentiment : {label}")
        print(f"  Compound Score    : {scores['compound']:+.4f}  (range: -1.0 to +1.0)")
        print(f"  Breakdown →  Positive: {scores['pos']:.2%}  |  Neutral: {scores['neu']:.2%}  |  Negative: {scores['neg']:.2%}")

        # Sentence-level breakdown if multiple sentences detected
        sentences = nltk.sent_tokenize(text)
        if len(sentences) > 1:
            print(f"\n  📝 Sentence-by-sentence breakdown ({len(sentences)} sentences):")
            for i, sent in enumerate(sentences, 1):
                s, l = analyze(sent, sia)
                print(f"     {i}. {l}  [{s['compound']:+.3f}] — \"{sent}\"")

        print()


if __name__ == "__main__":
    main()
