import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from database import get_all_faqs

# Greetings ke liye - isse bot human lagega
GREETINGS = {
    "hi": "Hello! 👋 How can I help you today? You can ask about admissions, courses, fees, placements, hostel etc.",
    "hello": "Hello! 👋 How can I help you today?",
    "hey": "Hey! 👋 Ask me anything about our college.",
    "namaste": "Namaste! 🙏 College ke baare me kya jaanna hai?",
    "good morning": "Good Morning! ☀️ How can I help you?",
    "good afternoon": "Good Afternoon! How can I help you?",
    "good evening": "Good Evening! How can I help you?",
    "thank": "You're most welcome! 😊 Aur kuch puchna hai to batayein.",
    "thanks": "You're most welcome! 😊 Aur kuch puchna hai to batayein.",
    "bye": "Bye! 👋 All the best for your future. Fir kabhi help chahiye to aa jana."
}

def clean_text(text):
    text = text.lower().strip()
    text = re.sub(r'[^a-z0-9 ]', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text

def get_bot_response(user_message):
    cleaned = clean_text(user_message)

    # 1. Greeting check
    for key, reply in GREETINGS.items():
        if key in cleaned:
            return reply

    faqs = get_all_faqs()
    if not faqs:
        return "Sorry, no college information is available yet. Please contact administration."

    questions = [faq["question"] for faq in faqs]

    vectorizer = TfidfVectorizer(
        lowercase=True,
        ngram_range=(1, 2),
        stop_words="english"
    )

    question_vectors = vectorizer.fit_transform(questions)
    user_vector = vectorizer.transform([user_message])

    similarities = cosine_similarity(user_vector, question_vectors)[0]
    best_idx = similarities.argmax()
    confidence = similarities[best_idx]

    if confidence < 0.20:
        return (
            "Sorry, I couldn't find that information. 😅\n\n"
            "You can try asking about:\n"
            "• Admissions\n• Courses\n• Fees\n• Placements\n• Hostel\n• Examinations\n\n"
            "Or contact college administration for more help."
        )

    return faqs[best_idx]["answer"]