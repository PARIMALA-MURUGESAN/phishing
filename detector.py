import joblib
import os
import re
import numpy as np

def extract_features(text):
    # Count URLs
    url_count = len(re.findall(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', text))
    
    # Check for keywords
    keywords = ['urgent', 'password', 'verify', 'account', 'login', 'bank', 'winner', 'click', 'free', 'gift']
    keyword_count = sum(1 for word in keywords if word in text.lower())
    
    # Length of text
    text_length = len(text)
    
    return [url_count, keyword_count, text_length]

def predict_email(email_text):
    model_path = os.path.join('phishing', 'phishing_model.pkl')
    tfidf_path = os.path.join('phishing', 'tfidf_vectorizer.pkl')
    
    if not os.path.exists(model_path) or not os.path.exists(tfidf_path):
        print("Model or Vectorizer not found. Please run model.py first.")
        return

    model = joblib.load(model_path)
    tfidf = joblib.load(tfidf_path)
    
    # Prepare features
    X_tfidf = tfidf.transform([email_text]).toarray()
    X_custom = np.array([extract_features(email_text)])
    X = np.hstack((X_tfidf, X_custom))
    
    # Predict
    prediction = model.predict(X)[0]
    probability = model.predict_proba(X)[0][prediction]
    
    result = "Phishing" if prediction == 1 else "Safe"
    print(f"\nEmail: {email_text[:100]}...")
    print(f"Prediction: {result} ({probability*100:.2f}% confidence)")

if __name__ == "__main__":
    while True:
        email = input("\nEnter email text to test (or 'q' to quit): ")
        if email.lower() == 'q':
            break
        predict_email(email)
