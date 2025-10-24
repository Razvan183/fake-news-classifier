# 📰 Fake News Classifier

This project detects **Fake News** using Natural Language Processing (NLP) and Machine Learning.  
It uses a **TF-IDF vectorizer** and a **Passive Aggressive Classifier** trained on thousands of labeled news articles.

---

## 🚀 Demo
🎯 **Try the live app:** [Streamlit Cloud Link](https://yourapp.streamlit.app)  
*(Or run it locally — see instructions below.)*

---

## 📂 Project Structure
├── app.py # Streamlit web app
├── news_classifier.ipynb # Jupyter notebook (EDA, training)
├── model.pkl # Trained ML model
├── vectorizer.pkl # TF-IDF vectorizer
├── requirements.txt # Dependencies
└── README.md # Project overview


---

## 🧠 Model Overview
- **Algorithm:** PassiveAggressiveClassifier  
- **Accuracy:** 99.09% ✅  
- **Libraries:** Scikit-learn, Pandas, NLTK, Streamlit  

---

## ⚙️ How to Run Locally
```bash
git clone https://github.com/Razvan183/fake-news-classifier.git
cd Fake News
pip install -r requirements.txt
streamlit run app.py

📊 Results
Metric	Score
Accuracy	95.2%
Precision	0.94
Recall	0.95

(Include visuals from your notebook here — e.g., confusion matrix or word cloud)

👤 Author

Built by Epure Razvan

📜 License

This project is licensed under the MIT License.