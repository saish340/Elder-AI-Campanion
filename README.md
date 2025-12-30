# 🤝 AI Elder Companion

A voice-powered AI companion web application designed to provide health and emotional support for elderly people. Features multi-language support (English, Hindi, Marathi) with Google Gemini AI integration.

![Elder Companion](https://img.shields.io/badge/Elder-Companion-blue)
![Python](https://img.shields.io/badge/Python-3.10+-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

## 📱 Overview
A web-based AI companion application designed to provide voice-based health and emotional support for elderly people. Works in any modern web browser - no app installation required!

## 🌟 Key Features

- 🎤 **Voice Interaction** - Talk naturally using Web Speech API
- 🤖 **AI-Powered Responses** - Google Gemini AI for intelligent conversations
- 🌐 **Multi-Language** - English, Hindi (हिंदी), Marathi (मराठी)
- 💊 **Medicine Reminders** - Never miss medications
- 😊 **Emotion Detection** - Understands how you're feeling
- 🚨 **Emergency Alerts** - One-tap caregiver notification
- 📊 **Health Dashboard** - Track wellbeing over time
- 👴 **Elder-Friendly UI** - Large buttons, high contrast, simple design

## 🏗️ Project Structure

```
AI_COMPANION/
├── webapp/                         # Web Application (HTML/CSS/JS)
│   ├── index.html                  # Main HTML page
│   ├── css/
│   │   └── styles.css              # Elder-friendly styles
│   └── js/
│       └── app.js                  # Application logic
│
├── backend/                        # Python Flask Backend
│   ├── app.py                      # Main Flask application
│   ├── ai_companion.py             # Gemini AI integration
│   ├── emotion_detector.py         # Voice emotion ML module
│   ├── text_analyzer.py            # NLP text analysis
│   ├── risk_calculator.py          # Risk scoring logic
│   ├── database.py                 # SQLite database handler
│   └── requirements.txt            # Python dependencies
│
└── README.md                       # This file
```

## ✨ Features

### Core Functionality
- 🎤 **Voice Interaction** - Talk using Web Speech API
- 💬 **Text Chat** - Type messages as backup
- 💊 **Medication Reminders** - With voice alerts
- 😊 **Emotion Tracking** - Track daily moods
- 🚨 **Emergency Alerts** - One-tap emergency
- 📊 **Health Status** - Risk score dashboard

### UI Design (Elder-Friendly)
- Large buttons (60px+ height)
- High-contrast colors
- 18px+ font sizes
- Voice guidance

## 🚀 Quick Start

### Step 1: Start the Backend
```bash
cd backend
pip install -r requirements.txt
python app.py
```
Server runs at `http://127.0.0.1:5000`

### Step 2: Open the Web App
Simply open `webapp/index.html` in Chrome or Edge!

Or serve with Python:
```bash
cd webapp
python -m http.server 8080
```
Then open `http://localhost:8080`

## 📊 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/analyzeText` | POST | Analyze text for emergency keywords |
| `/analyzeEmotion` | POST | Detect emotion from audio |
| `/riskScore` | POST | Calculate risk score |
| `/health` | GET | Health check endpoint |

## 🌐 Browser Support

| Browser | Voice Input | Voice Output |
|---------|-------------|--------------|
| Chrome | ✅ Full | ✅ Full |
| Edge | ✅ Full | ✅ Full |
| Safari | ⚠️ Partial | ✅ Full |
| Firefox | ❌ None | ✅ Full |

## 🔒 Privacy & Security
- All data stored locally in browser
- No cloud storage of raw data
- Backend runs on your own machine

## 👥 Target Users
- Elderly individuals living alone
- Caregivers and family members
- Healthcare providers

---
Made with ❤️ for our elderly loved ones
