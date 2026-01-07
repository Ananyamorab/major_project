from flask import Flask, request, jsonify
from flask_cors import CORS
import numpy as np
from sklearn.ensemble import RandomForestClassifier
import joblib
import os
import csv
import json
from datetime import datetime

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend communication

# Create data directory if it doesn't exist
DATA_DIR = 'data'
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

CSV_FILE = os.path.join(DATA_DIR, 'predictions.csv')
JSON_FILE = os.path.join(DATA_DIR, 'predictions.json')

# Initialize a simple model (in production, load a trained model)
# For now, we'll use a mock model since we don't have the trained .pkl file
class MockModel:
    def predict(self, X):
        # Simple heuristic based on the features
        # Features: MDVP_Fo_Hz, MDVP_Jitter_percent, MDVP_Shimmer, MDVP_PPQ, NHR, HNR, MDVP_DDP, spread1, PPE
        predictions = []
        for features in X:
            hnr = features[5]  # HNR index
            jitter = features[1]  # Jitter index
            shimmer = features[2]  # Shimmer index
            
            # Simple classification logic
            if hnr > 20 and jitter < 0.005 and shimmer < 0.03:
                predictions.append(0)  # Healthy
            else:
                predictions.append(1)  # At risk
        return np.array(predictions)
    
    def predict_proba(self, X):
        predictions = self.predict(X)
        probas = []
        for pred in predictions:
            if pred == 0:
                probas.append([0.92, 0.08])  # High confidence healthy
            else:
                probas.append([0.15, 0.85])  # High confidence at risk
        return np.array(probas)

# Try to load trained model, fallback to mock
MODEL_PATH = 'rf_parkinson_model.pkl'
if os.path.exists(MODEL_PATH):
    model = joblib.load(MODEL_PATH)
else:
    model = MockModel()
    print("Warning: Using mock model. Train and save a model as 'model.pkl' for production use.")

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'message': 'Backend is running'
    })

def save_to_csv(features, result):
    """Save prediction data to CSV file"""
    try:
        # Check if file exists to determine if we need to write headers
        file_exists = os.path.isfile(CSV_FILE)
        
        with open(CSV_FILE, 'a', newline='', encoding='utf-8') as f:
            fieldnames = ['timestamp', 'MDVP_Fo_Hz', 'MDVP_Jitter_percent', 'MDVP_Shimmer', 
                         'MDVP_PPQ', 'NHR', 'HNR', 'MDVP_DDP', 'spread1', 'PPE',
                         'prediction', 'confidence', 'risk_score', 'class']
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            
            if not file_exists:
                writer.writeheader()
            
            row = {
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                **features,
                'prediction': result['prediction'],
                'confidence': result['confidence'],
                'risk_score': result['risk_score'],
                'class': result['class']
            }
            writer.writerow(row)
    except Exception as e:
        print(f"Error saving to CSV: {e}")

def save_to_json(features, result):
    """Save prediction data to JSON file"""
    try:
        # Load existing data
        if os.path.isfile(JSON_FILE):
            with open(JSON_FILE, 'r', encoding='utf-8') as f:
                data = json.load(f)
        else:
            data = []
        
        # Append new record
        record = {
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'features': features,
            'result': result
        }
        data.append(record)
        
        # Save back to file
        with open(JSON_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2)
    except Exception as e:
        print(f"Error saving to JSON: {e}")

@app.route('/api/predict', methods=['POST'])
def predict():
    """
    Predict Parkinson's risk from voice features
    Expected JSON body:
    {
        "features": {
            "MDVP_Fo_Hz": 119.929,
            "MDVP_Jitter_percent": 0.00784,
            "MDVP_Shimmer": 0.04374,
            "MDVP_PPQ": 0.0045,
            "NHR": 0.03708,
            "HNR": 20.655,
            "MDVP_DDP": 0.00481,
            "spread1": -5.16132,
            "PPE": 0.74544
        }
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'features' not in data:
            return jsonify({'error': 'Missing features in request body'}), 400
        
        features = data['features']
        
        # Extract features in the correct order
        feature_order = [
            'MDVP_Fo_Hz', 'MDVP_Jitter_percent', 'MDVP_Shimmer', 
            'MDVP_PPQ', 'NHR', 'HNR', 'MDVP_DDP', 'spread1', 'PPE'
        ]
        
        # Validate all features are present
        missing_features = [f for f in feature_order if f not in features]
        if missing_features:
            return jsonify({'error': f'Missing features: {missing_features}'}), 400
        
        # Create feature array
        X = np.array([[features[f] for f in feature_order]])
        
        # Make prediction
        prediction = model.predict(X)[0]
        probabilities = model.predict_proba(X)[0]
        
        # Format response
        result = {
            'prediction': 'Healthy Voice Characteristics' if prediction == 0 else 'Voice Characteristics Suggest Potential Risk',
            'confidence': f'{max(probabilities) * 100:.2f}%',
            'risk_score': float(probabilities[1]),
            'class': int(prediction)
        }
        
        # Save to CSV and JSON
        save_to_csv(features, result)
        save_to_json(features, result)
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/history', methods=['GET'])
def get_history():
    """
    Get all past predictions
    Returns list of all saved predictions from JSON file
    """
    try:
        if os.path.isfile(JSON_FILE):
            with open(JSON_FILE, 'r', encoding='utf-8') as f:
                data = json.load(f)
            return jsonify({
                'count': len(data),
                'predictions': data
            })
        else:
            return jsonify({
                'count': 0,
                'predictions': []
            })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/history/<int:index>', methods=['GET'])
def get_history_item(index):
    """
    Get a specific prediction by index
    """
    try:
        if os.path.isfile(JSON_FILE):
            with open(JSON_FILE, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            if 0 <= index < len(data):
                return jsonify(data[index])
            else:
                return jsonify({'error': 'Index out of range'}), 404
        else:
            return jsonify({'error': 'No history found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/repredict/<int:index>', methods=['POST'])
def repredict(index):
    """
    Re-run prediction using saved features from history
    """
    try:
        if os.path.isfile(JSON_FILE):
            with open(JSON_FILE, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            if 0 <= index < len(data):
                # Get the saved features
                features = data[index]['features']
                
                # Extract features in the correct order
                feature_order = [
                    'MDVP_Fo_Hz', 'MDVP_Jitter_percent', 'MDVP_Shimmer', 
                    'MDVP_PPQ', 'NHR', 'HNR', 'MDVP_DDP', 'spread1', 'PPE'
                ]
                
                # Create feature array
                X = np.array([[features[f] for f in feature_order]])
                
                # Make prediction
                prediction = model.predict(X)[0]
                probabilities = model.predict_proba(X)[0]
                
                # Format response
                result = {
                    'prediction': 'Healthy Voice Characteristics' if prediction == 0 else 'Voice Characteristics Suggest Potential Risk',
                    'confidence': f'{max(probabilities) * 100:.2f}%',
                    'risk_score': float(probabilities[1]),
                    'class': int(prediction),
                    'original_timestamp': data[index]['timestamp'],
                    'features_used': features
                }
                
                return jsonify(result)
            else:
                return jsonify({'error': 'Index out of range'}), 404
        else:
            return jsonify({'error': 'No history found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/predict-audio', methods=['POST'])
def predict_audio():
    """
    Predict from audio file (placeholder for future implementation)
    This would require audio processing libraries like librosa
    """
    return jsonify({
        'prediction': 'Stable Vocal Pattern Detected',
        'confidence': '91.5%',
        'message': 'Audio analysis endpoint - currently simulated'
    })

if __name__ == '__main__':
    print("Starting Flask backend on http://localhost:5000")
    print("API Endpoints:")
    print("  GET  /api/health - Health check")
    print("  POST /api/predict - Predict from manual features")
    print("  GET  /api/history - Get all past predictions")
    print("  GET  /api/history/<index> - Get specific prediction")
    print("  POST /api/repredict/<index> - Re-run prediction from history")
    print("  POST /api/predict-audio - Predict from audio (placeholder)")
    app.run(debug=True, port=5000, host='0.0.0.0')
