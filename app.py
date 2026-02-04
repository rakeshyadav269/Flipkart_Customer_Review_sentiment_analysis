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
# Flipkart Page Background + UI
# =============================
st.markdown(
    """
    <style>
    /* Background image similar to Flipkart page */
    .stApp {
        background-image: url("https://dizimods.com/wp-content/uploads/2023/12/flipkart-big-bachat-dhamaal-sale1677826995237.jpg");
        background-size: cover;
        background-attachment: fixed;
    }

    /* White card container */
    .block-container {
        background-color: rgba(255, 255, 255, 0.95);
        padding: 2.5rem;
        border-radius: 16px;
        box-shadow: 0px 6px 18px rgba(0,0,0,0.15);
        margin-top: 30px;
    }

    /* Text area */
    textarea {
        background-color: #ffffff !important;
        border-radius: 8px !important;
        border: 1px solid #dcdcdc !important;
        font-size: 16px;
    }

    /* Button */
    .stButton>button {
        background-color: #2874F0;
        color: white;
        border-radius: 8px;
        font-weight: 600;
        padding: 8px 24px;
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
# Context-Based Sentiment Logic
# =============================
def get_sentiment(text):
    text = text.lower()

    # Handle negation like "not good"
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
# UI
# =============================
st.markdown(
    """
    <h1 style="text-align:center; color:#2874F0;">
        🛒 Flipkart Customer Review Analysis
    </h1>
    <p style="text-align:center; font-size:17px;">
        Smart sentiment detection from customer reviews
    </p>
    """,
    unsafe_allow_html=True
)

st.markdown("---")

review_text = st.text_area(
    "✍️ Enter Customer Review",
    height=150,
    placeholder="Example: product is not good"
)

if st.button("🔍 Analyze Review"):
    if review_text.strip() == "":
        st.warning("⚠️ Please enter a review.")
    else:
        sentiment, stars = get_sentiment(review_text)

        st.markdown(
            f"""
            <div style="
                background-color:#F1F3F6;
                padding:30px;
                border-radius:15px;
                margin-top:25px;
                text-align:center;
            ">
                <h2>{stars}</h2>
                <h1>{sentiment}</h1>
            </div>
            """,
            unsafe_allow_html=True
        )

st.markdown("---")
