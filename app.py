import streamlit as st
import pickle

# =============================
# Page Configuration
# =============================
st.set_page_config(
    page_title="Flipkart Customer Review Analysis",
    page_icon="🛒",
    layout="centered"
)

# =============================
# Glassmorphism + Background
# =============================
st.markdown(
    """
    <style>
    /* Background image */
    .stApp {
        background-image: url("https://dizimods.com/wp-content/uploads/2023/12/flipkart-big-bachat-dhamaal-sale1677826995237.jpg");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }

    /* Glass container */
    .glass-card {
        background: rgba(255, 255, 255, 0.25);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border-radius: 18px;
        padding: 30px;
        box-shadow: 0 8px 32px rgba(0,0,0,0.2);
        border: 1px solid rgba(255,255,255,0.3);
        margin-top: 25px;
    }

    /* Text area */
    textarea {
        background: rgba(255,255,255,0.6) !important;
        border-radius: 10px !important;
        border: none !important;
        font-size: 16px;
        backdrop-filter: blur(6px);
    }

    /* Button */
    .stButton>button {
        background-color: #2874F0;
        color: white;
        border-radius: 10px;
        font-weight: 600;
        padding: 10px 26px;
        border: none;
    }

    .stButton>button:hover {
        background-color: #1f5fd1;
        color: white;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# =============================
# Load Model
# =============================
@st.cache_resource
def load_model():
    with open("Flipkart_SVC.pkl", "rb") as file:
        return pickle.load(file)

model = load_model()

# =============================
# Context Rules
# =============================
POSITIVE_WORDS = [
    "good", "excellent", "amazing", "awesome",
    "nice", "great", "perfect", "satisfied", "happy"
]

NEGATIVE_WORDS = [
    "bad", "poor", "worst", "damaged",
    "late", "delay", "broken", "not good", "not satisfied"
]

NEGATIONS = ["not", "no", "never"]

# =============================
# Context-Based Sentiment
# =============================
def get_sentiment(text):
    text = text.lower()

    for neg in NEGATIONS:
        for pos in POSITIVE_WORDS:
            if f"{neg} {pos}" in text:
                return "😞 Negative", "⭐⭐"

    pos_count = sum(word in text for word in POSITIVE_WORDS)
    neg_count = sum(word in text for word in NEGATIVE_WORDS)

    if neg_count > pos_count:
        return "😞 Negative", "⭐⭐"
    elif pos_count > neg_count:
        return "😍 Positive", "⭐⭐⭐⭐⭐"
    else:
        pred = str(model.predict([text])[0]).lower()
        if pred in ["positive", "good", "4", "5"]:
            return "😍 Positive", "⭐⭐⭐⭐"
        else:
            return "😞 Negative", "⭐⭐"

# =============================
# UI (Glass View)
# =============================
st.markdown(
    """
    <div class="glass-card">
        <h1 style="text-align:center; color:#2874F0;">
            🛒 Flipkart Customer Review Analysis
        </h1>
        <p style="text-align:center; font-size:17px;">
            Smart sentiment detection from customer reviews
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

# Input Section
st.markdown('<div class="glass-card">', unsafe_allow_html=True)

review_text = st.text_area(
    "✍️ Enter Customer Review",
    height=150,
    placeholder="Example: product is not good"
)

if st.button("🔍 Analyze Review"):
    if review_text.strip() != "":
        sentiment, stars = get_sentiment(review_text)

        st.markdown(
            f"""
            <div class="glass-card" style="text-align:center;">
                <h2>{stars}</h2>
                <h1>{sentiment}</h1>
            </div>
            """,
            unsafe_allow_html=True
        )
    else:
        st.warning("⚠️ Please enter a review.")

st.markdown('</div>', unsafe_allow_html=True)
