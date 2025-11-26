# nlp_utils.py
from textblob import TextBlob

def get_mood(text: str) -> str:
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity

    if polarity > 0.3:
        return "Happy"
    elif polarity < -0.3:
        return "Sad"
    else:
        return "Neutral"

def generate_reply(mood: str) -> str:
    if mood == "Happy":
        return "I’m happy for you! 🌟 Tell me more about your day."
    elif mood == "Sad":
        return "I’m sorry you’re feeling low 💙 I’m here to listen."
    else:
        return "Thank you for sharing 🤍 I’m here whenever you want to write."

def clean_text(text: str) -> str:
    return text.strip()
