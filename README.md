# 🎤 Parkinson's Disease Voice Analysis System

A full-stack web application for analyzing voice features to detect potential Parkinson's disease indicators using machine learning.

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Flask](https://img.shields.io/badge/Flask-3.0.0-green)
![React](https://img.shields.io/badge/React-18.2.0-61DAFB)
![Vite](https://img.shields.io/badge/Vite-5.0.8-646CFF)

## 📋 Table of Contents
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [API Documentation](#api-documentation)
- [Data Storage](#data-storage)
- [Screenshots](#screenshots)
- [Contributing](#contributing)
- [License](#license)

## ✨ Features

### 🎯 Core Functionality
- **Manual Feature Input**: Enter 9 specialized vocal features for analysis
- **Voice Recording**: Record voice samples directly in the browser
- **Real-time Predictions**: ML-powered classification with confidence scores
- **Data Persistence**: Automatic saving of all predictions to CSV and JSON
- **Prediction History**: View and reuse past predictions
- **Dark/Light Theme**: Toggle between themes for comfortable viewing
- **Offline Mode**: Fallback functionality when backend is unavailable

### 🔬 Voice Features Analyzed
1. **MDVP: Fo(Hz)** - Average vocal fundamental frequency
2. **MDVP: Jitter(%)** - Frequency variation
3. **MDVP: Shimmer** - Amplitude variation
4. **MDVP: PPQ** - Five-point period perturbation quotient
5. **NHR** - Noise-to-harmonics ratio
6. **HNR** - Harmonics-to-noise ratio
7. **MDVP: DDP** - Average absolute difference of differences
8. **spread1** - Nonlinear measure of fundamental frequency variation
9. **PPE** - Pitch period entropy

## 🛠️ Tech Stack

### Frontend
- **React 18.2.0** - UI framework
- **Vite 5.0.8** - Build tool and dev server
- **Tailwind CSS 3.4.1** - Styling
- **MediaRecorder API** - Audio recording

### Backend
- **Flask 3.0.0** - Web framework
- **Flask-CORS 4.0.0** - Cross-origin resource sharing
- **NumPy** - Numerical computations
- **scikit-learn** - Machine learning
- **joblib** - Model serialization

## 📁 Project Structure

```
park-boy-detection/
├── backend/
│   ├── app.py              # Flask API server
│   └── requirements.txt    # Python dependencies
├── data/
│   ├── predictions.csv     # Saved predictions (CSV)
│   └── predictions.json    # Saved predictions (JSON)
├── node_modules/           # Node dependencies
├── index.html              # React frontend (single-page app)
├── package.json            # Node dependencies config
├── vite.config.js          # Vite configuration
├── tailwind.config.js      # Tailwind CSS config
└── README.md               # This file
```

## 🚀 Installation

### Prerequisites
- **Python 3.8+** - [Download](https://www.python.org/downloads/)
- **Node.js 16+** - [Download](https://nodejs.org/)

### Step 1: Clone the Repository
```bash
git clone https://github.com/dhanushshet14/park-boy-detection.git
cd park-boy-detection
```

### Step 2: Install Backend Dependencies
```bash
pip install -r backend/requirements.txt
```

### Step 3: Install Frontend Dependencies
```bash
npm install
```

## 💻 Usage

### Starting the Application

#### Option 1: Run Both Servers Manually

**Terminal 1 - Backend:**
```bash
python backend/app.py
```
Backend will start at: `http://localhost:5000`

**Terminal 2 - Frontend:**
```bash
npm run dev
```
Frontend will start at: `http://localhost:3000`

#### Option 2: Access the Application
Open your browser and navigate to:
```
http://localhost:3000
```

### Using the Application

#### 1. Manual Feature Input
1. Click **"Manual Feature Input"**
2. Default values are pre-filled (or enter your own)
3. Click **"Run Prediction"**
4. View the classification result and confidence score
5. Click **"Reset Values"** to clear all inputs to 0

#### 2. Voice Recording
1. Click **"Record Voice & Predict"**
2. Allow microphone access when prompted
3. Click **"Start Recording"**
4. Speak steadily for 3+ seconds (e.g., "ahhh")
5. Click **"Stop Recording"**
6. Click **"Analyze Sample"**
7. View the analysis result

## 📡 API Documentation

### Base URL
```
http://localhost:5000/api
```

### Endpoints

#### 1. Health Check
```http
GET /api/health
```
**Response:**
```json
{
  "status": "healthy",
  "message": "Backend is running"
}
```

#### 2. Make Prediction
```http
POST /api/predict
Content-Type: application/json
```
**Request Body:**
```json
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
```
**Response:**
```json
{
  "prediction": "Healthy Voice Characteristics",
  "confidence": "92.00%",
  "risk_score": 0.08,
  "class": 0
}
```

#### 3. Get Prediction History
```http
GET /api/history
```
**Response:**
```json
{
  "count": 5,
  "predictions": [
    {
      "timestamp": "2025-12-01 22:55:09",
      "features": { ... },
      "result": { ... }
    }
  ]
}
```

#### 4. Get Specific Prediction
```http
GET /api/history/<index>
```
**Response:**
```json
{
  "timestamp": "2025-12-01 22:55:09",
  "features": { ... },
  "result": { ... }
}
```

#### 5. Re-run Prediction from History
```http
POST /api/repredict/<index>
```
**Response:**
```json
{
  "prediction": "Healthy Voice Characteristics",
  "confidence": "92.00%",
  "risk_score": 0.08,
  "class": 0,
  "original_timestamp": "2025-12-01 22:55:09",
  "features_used": { ... }
}
```

#### 6. Audio Prediction (Placeholder)
```http
POST /api/predict-audio
Content-Type: multipart/form-data
```
**Response:**
```json
{
  "prediction": "Stable Vocal Pattern Detected",
  "confidence": "91.5%",
  "message": "Audio analysis endpoint - currently simulated"
}
```

## 💾 Data Storage

All predictions are automatically saved to both CSV and JSON formats in the `data/` directory.

### CSV Format (`data/predictions.csv`)
```csv
timestamp,MDVP_Fo_Hz,MDVP_Jitter_percent,...,prediction,confidence,risk_score,class
2025-12-01 22:55:09,119.929,0.00784,...,Healthy Voice Characteristics,92.00%,0.08,0
```

### JSON Format (`data/predictions.json`)
```json
[
  {
    "timestamp": "2025-12-01 22:55:09",
    "features": {
      "MDVP_Fo_Hz": 119.929,
      "MDVP_Jitter_percent": 0.00784,
      ...
    },
    "result": {
      "prediction": "Healthy Voice Characteristics",
      "confidence": "92.00%",
      "risk_score": 0.08,
      "class": 0
    }
  }
]
```

### Reusing Saved Data
Saved predictions can be:
- Viewed via `/api/history` endpoint
- Retrieved individually via `/api/history/<index>`
- Re-run for new predictions via `/api/repredict/<index>`

## 🎨 Screenshots

### Home Page
![Home Page](https://via.placeholder.com/800x400?text=Home+Page)

### Manual Feature Input
![Manual Input](https://via.placeholder.com/800x400?text=Manual+Feature+Input)

### Voice Recording
![Voice Recording](https://via.placeholder.com/800x400?text=Voice+Recording)

### Prediction Result
![Result](https://via.placeholder.com/800x400?text=Prediction+Result)

## 🔧 Configuration

### Backend Port
Edit `backend/app.py`:
```python
app.run(debug=True, port=5000, host='0.0.0.0')
```

### Frontend Port
Edit `vite.config.js`:
```javascript
server: {
  port: 3000,
}
```

### API URL
Edit `index.html`:
```javascript
const API_BASE_URL = "http://localhost:5000/api";
```

## 🧪 Testing

### Test Backend Health
```bash
curl http://localhost:5000/api/health
```

### Test Prediction Endpoint
```bash
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{"features":{"MDVP_Fo_Hz":119.929,"MDVP_Jitter_percent":0.00784,"MDVP_Shimmer":0.04374,"MDVP_PPQ":0.0045,"NHR":0.03708,"HNR":20.655,"MDVP_DDP":0.00481,"spread1":-5.16132,"PPE":0.74544}}'
```

### Test History Endpoint
```bash
curl http://localhost:5000/api/history
```

## 🐛 Troubleshooting

### Port Already in Use
**Backend (Port 5000):**
```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:5000 | xargs kill -9
```

**Frontend (Port 3000):**
```bash
# Windows
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:3000 | xargs kill -9
```

### Backend Won't Start
```bash
pip install --upgrade pip
pip install -r backend/requirements.txt
```

### Frontend Won't Start
```bash
rm -rf node_modules package-lock.json
npm install
```

### CORS Errors
Ensure backend is running and CORS is enabled in `backend/app.py`:
```python
CORS(app)
```

## 🚀 Deployment

### Production Considerations
1. **Use Production WSGI Server**: Replace Flask dev server with Gunicorn
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 backend.app:app
   ```

2. **Build Frontend for Production**:
   ```bash
   npm run build
   ```

3. **Environment Variables**: Use `.env` files for configuration

4. **Security**:
   - Add authentication (JWT)
   - Implement rate limiting
   - Use HTTPS
   - Restrict CORS to production domain

5. **Database**: Replace file storage with PostgreSQL/MongoDB

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👥 Authors

- **Dhanush Shet** - [GitHub](https://github.com/dhanushshet14)

## 🙏 Acknowledgments

- Voice feature dataset based on Parkinson's disease research
- Built with React, Flask, and scikit-learn
- Inspired by medical ML applications

## 📞 Support

For issues, questions, or suggestions:
- Open an issue on [GitHub](https://github.com/dhanushshet14/park-boy-detection/issues)
- Contact: [Your Email]

## 🔮 Future Enhancements

- [ ] Real audio feature extraction using librosa
- [ ] Train and integrate actual ML model
- [ ] User authentication system
- [ ] Historical data visualization
- [ ] Export reports as PDF
- [ ] Mobile app version
- [ ] Multi-language support
- [ ] Cloud deployment

---

**Made with ❤️ for early Parkinson's disease detection**
