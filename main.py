import spacy
import random
from datetime import datetime, timedelta

# Load a pre-trained spaCy model (you might need to download one, e.g., 'en_core_web_sm')
# python -m spacy download en_core_web_sm
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    print("Downloading en_core_web_sm model...")
    import spacy.cli
    spacy.cli.download("en_core_web_sm")
    nlp = spacy.load("en_core_web_sm")

def analyze_text(text):
    """
    Analyzes text using spaCy to identify entities and potential geopolitical risks.
    """
    doc = nlp(text)
    entities = [(ent.text, ent.label_) for ent in doc.ents]

    # Simple risk assessment based on entity types and keywords.  This is a placeholder.
    risk_level = "Low"
    if any(ent[1] in ["ORG", "GPE"] for ent in entities) and any(keyword in text.lower() for keyword in ["sanctions", "protest", "military", "conflict", "election"]):
        risk_level = "Medium"
        if any(keyword in text.lower() for keyword in ["war", "invasion", "coup"]):
            risk_level = "High"

    return {"entities": entities, "risk_level": risk_level}

def generate_synthetic_data(num_samples=5):
    """
    Generates synthetic news article snippets for testing.
    """
    sample_articles = [
        "Protests erupt in France over pension reforms.",
        "The United States imposes sanctions on Russia.",
        "Military exercises are conducted near the border of Ukraine.",
        "Upcoming elections in Brazil could impact trade agreements.",
        "Tensions rise between China and Taiwan over territorial disputes.",
        "A new trade agreement is signed between Canada and Mexico.",
        "The price of oil surges after attacks on Saudi oil facilities.",
        "Diplomatic talks between Iran and the EU show signs of progress.",
        "A major earthquake strikes Japan, causing widespread damage.",
        "Cyberattacks target government infrastructure in several European countries."
    ]

    data = []
    for _ in range(num_samples):
        article = random.choice(sample_articles)
        date = datetime.now() - timedelta(days=random.randint(0, 30))
        data.append({"date": date.strftime("%Y-%m-%d"), "article": article})
    return data

def main():
    """
    Main function to analyze synthetic data and print results.
    """
    synthetic_data = generate_synthetic_data()

    for item in synthetic_data:
        date = item["date"]
        article = item["article"]
        analysis = analyze_text(article)
        print(f"Date: {date}")
        print(f"Article: {article}")
        print(f"Entities: {analysis['entities']}")
        print(f"Risk Level: {analysis['risk_level']}")
        print("-" * 20)

if __name__ == "__main__":
    main()