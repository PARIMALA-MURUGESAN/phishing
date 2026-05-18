import pandas as pd
import numpy as np
import os
import joblib
import re
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import matplotlib.pyplot as plt
import seaborn as sns

def extract_features(text):
    # Count URLs
    url_count = len(re.findall(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', text))
    
    # Check for keywords
    keywords = ['urgent', 'password', 'verify', 'account', 'login', 'bank', 'winner', 'click', 'free', 'gift']
    keyword_count = sum(1 for word in keywords if word in text.lower())
    
    # Length of text
    text_length = len(text)
    
    return [url_count, keyword_count, text_length]

def train_model():
    csv_path = os.path.join('phishing', 'email_dataset.csv')
    if not os.path.exists(csv_path):
        print("Dataset not found. Generating sample dataset...")
        from dataset_generator import generate_dataset
        generate_dataset()
    
    df = pd.read_csv(csv_path)
    
    # Feature 1: Text Vectorization (TF-IDF)
    tfidf = TfidfVectorizer(stop_words='english', max_features=100)
    X_tfidf = tfidf.fit_transform(df['text']).toarray()
    
    # Feature 2: Custom Features (URL count, Keywords, Length)
    X_custom = np.array([extract_features(text) for text in df['text']])
    
    # Combine features
    X = np.hstack((X_tfidf, X_custom))
    y = df['label']
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Train Random Forest Classifier
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    # Evaluate
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    cm = confusion_matrix(y_test, y_pred)
    
    print(f"\nModel Accuracy: {accuracy * 100:.2f}%")
    print("\nConfusion Matrix:")
    print(cm)
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=['Safe', 'Phishing']))
    
    # Save the model and vectorizer
    joblib.dump(model, os.path.join('phishing', 'phishing_model.pkl'))
    joblib.dump(tfidf, os.path.join('phishing', 'tfidf_vectorizer.pkl'))
    print("\nModel and Vectorizer saved successfully.")

    # Visualize Confusion Matrix
    plt.figure(figsize=(8, 6))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=['Safe', 'Phishing'], yticklabels=['Safe', 'Phishing'])
    plt.xlabel('Predicted')
    plt.ylabel('Actual')
    plt.title('Confusion Matrix - Phishing Detection')
    plt.savefig(os.path.join('phishing', 'confusion_matrix.png'))
    print(f"Confusion matrix saved to phishing/confusion_matrix.png")

if __name__ == "__main__":
    train_model()
