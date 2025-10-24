# 📰 Fake News Classifier

This project detects **Fake News** using Natural Language Processing (NLP) and Machine Learning.  
It uses a **TF-IDF vectorizer** and a **Passive Aggressive Classifier** trained on thousands of labeled news articles.

---

## 🚀 Demo
🎯 **Try the live app:** [Streamlit Cloud Link](https://fake-news-classifier-epure-razvan.streamlit.app)  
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
- **Accuracy:** 99.15% ✅  
- **Libraries:** Scikit-learn, Pandas, NLTK, Streamlit  

---

## ⚙️ How to Run Locally
```bash
git clone https://github.com/Razvan183/fake-news-classifier.git
cd Fake News
pip install -r requirements.txt
streamlit run app.py
```

## 📊 Results
<img width="522" height="218" alt="image" src="https://github.com/user-attachments/assets/85873583-a685-4ba4-8b88-92504879290c" />
<img width="510" height="380" alt="image" src="https://github.com/user-attachments/assets/88886d8d-5804-445d-b73a-eef97597e744" />
<img width="510" height="355" alt="image" src="https://github.com/user-attachments/assets/6f6857a2-ddb2-4108-9d20-ae92fe90ab81" />


👤 Author

Built by Epure Razvan

📜 License

This project is licensed under the MIT License.
