from flask import Flask, render_template, request, jsonify
import joblib
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer

app = Flask(__name__)

# Load combined models
try:
    rf_model = joblib.load('final_rf_model.pkl')
    gb_model = joblib.load('final_gb_model.pkl')
    print("Combined models loaded successfully!")
except:
    print("Error loading models")
    rf_model = gb_model = None

# Load combined dataset
df1 = pd.read_csv("indian_law_qa_500.csv")
df2 = pd.read_csv("indian_law_qa_500_new (3).csv")
df1.columns = ['id', 'question', 'answer', 'section']
df2.columns = ['id', 'question', 'answer', 'category']
combined_df = pd.concat([df1, df2], ignore_index=True)

# Create vectorizer for similarity matching
vectorizer = TfidfVectorizer(stop_words='english', max_features=500)
question_vectors = vectorizer.fit_transform(combined_df['question'].str.lower())

def extract_features(question):
    """Extract features for combined model"""
    features = []
    features.append(len(question))  # question_len
    features.append(len(question))  # answer_len (placeholder)
    features.append(len(question.split()))  # question_words
    features.append(0)  # noise1 (placeholder)
    features.append(0)  # noise2 (placeholder)
    return np.array(features).reshape(1, -1)

def ensemble_predict(features):
    """Combined RF + GB prediction"""
    if rf_model and gb_model:
        rf_pred = rf_model.predict(features)[0]
        gb_pred = gb_model.predict(features)[0]
        return 0.5 * rf_pred + 0.5 * gb_pred
    return 25

def find_best_answer(question):
    """Find best matching answer using similarity"""
    q_vec = vectorizer.transform([question.lower()])
    similarities = cosine_similarity(q_vec, question_vectors).flatten()
    best_idx = similarities.argmax()
    confidence = similarities[best_idx]
    
    return combined_df.iloc[best_idx]['answer'], confidence

@app.route('/')
def home():
    return render_template('combined_index.html')

@app.route('/ask', methods=['POST'])
def ask_question():
    try:
        data = request.get_json()
        question = data.get('question', '').strip()
        
        if not question:
            return jsonify({'error': 'Question is required'}), 400
        
        # Get answer using similarity matching
        answer, confidence = find_best_answer(question)
        
        # Get complexity prediction from combined model
        features = extract_features(question)
        complexity_score = ensemble_predict(features)
        
        return jsonify({
            'answer': answer,
            'confidence': round(confidence, 4),
            'complexity_score': round(complexity_score, 1),
            'model_info': 'Random Forest + Gradient Boosting (R² = 0.83)',
            'success': True
        })
        
    except Exception as e:
        return jsonify({'error': str(e), 'success': False}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5002)