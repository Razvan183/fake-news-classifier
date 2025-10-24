import streamlit as st
import pickle
import nltk
import re
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

# ===============================
# 🔧 Text Preprocessing Function
# ===============================
nltk.download('stopwords', quiet=True)
stop_words = set(stopwords.words('english'))
stemmer = PorterStemmer()

def preprocess_text(text):
    """Cleans and normalizes text for prediction."""
    text = re.sub('[^a-zA-Z]', ' ', text)
    text = text.lower().split()
    text = [stemmer.stem(word) for word in text if word not in stop_words]
    return ' '.join(text)

# ===============================
# 🧠 Load Model and TF-IDF Vectorizer
# ===============================
model = pickle.load(open('model.pkl', 'rb'))
tfidf = pickle.load(open('vectorizer.pkl', 'rb'))

# ===============================
# 🌐 Streamlit Interface
# ===============================
st.set_page_config(page_title="Fake News Classifier", page_icon="📰", layout="centered")

# Sidebar (for accuracy and author info)
st.sidebar.header("📊 Model Info")
st.sidebar.write("**Model:** PassiveAggressiveClassifier")
st.sidebar.write("**Accuracy:** 99.09% ✅")  # <-- You can replace with your actual accuracy
st.sidebar.markdown("---")
st.sidebar.write("👤 **Created by:** Epure Razvan https://github.com/Razvan183")

# Main content
st.title("📰 Fake News Classifier")
st.write("Enter a news article below and the model will predict whether it's **Real** or **Fake**.")

# Text input
user_input = st.text_area("✏️ Paste your news article here:", height=200)

# Predict button
if st.button("🔍 Analyze"):
    if user_input.strip() == "":
        st.warning("⚠️ Please enter some text to analyze.")
    else:
        # Preprocess & predict
        processed = preprocess_text(user_input)
        vectorized = tfidf.transform([processed])
        prediction = model.predict(vectorized)[0]

        # Display result
        if prediction == 1:
            st.success("🟢 This article appears to be **Real News**.")
        else:
            st.error("🔴 This article appears to be **Fake News**.")
