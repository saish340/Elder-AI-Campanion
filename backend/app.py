"""
AI Elder Companion - Flask Backend Server

Main application file providing REST API endpoints for:
- Text analysis (emergency detection, intent classification)
- Emotion detection from voice features
- Risk score calculation
- Health check

Author: Elder Companion Team
Version: 1.0
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import logging
from datetime import datetime

# Import custom modules
from text_analyzer import TextAnalyzer
from emotion_detector import EmotionDetector
from risk_calculator import RiskCalculator
from database import Database
from ai_companion import ai_companion

# ==================== App Configuration ====================

app = Flask(__name__)
CORS(app)  # Enable Cross-Origin Resource Sharing

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# ==================== Initialize Components ====================

text_analyzer = TextAnalyzer()
emotion_detector = EmotionDetector()
risk_calculator = RiskCalculator()
database = Database()

# ==================== API Endpoints ====================

@app.route('/health', methods=['GET'])
def health_check():
    """
    Health check endpoint to verify server is running.
    
    Returns:
        JSON with status and timestamp
    """
    return jsonify({
        'status': 'healthy',
        'service': 'Elder Companion API',
        'version': '1.0',
        'timestamp': datetime.now().isoformat()
    }), 200


@app.route('/analyzeText', methods=['POST'])
def analyze_text():
    """
    Analyze text for emergency keywords and classify intent.
    
    Request Body:
        {
            "text": "string - The text to analyze",
            "language": "string - Language code (default: en-IN)"
        }
    
    Returns:
        JSON with analysis results:
        - is_emergency: boolean
        - intent: NORMAL | EMERGENCY
        - keywords: list of detected keywords
        - confidence: float (0-1)
        - emotion: detected emotion from text
    """
    try:
        data = request.get_json()
        
        if not data or 'text' not in data:
            return jsonify({
                'error': 'Missing required field: text'
            }), 400
        
        text = data['text']
        language = data.get('language', 'en-IN')
        
        logger.info(f"Analyzing text: '{text[:50]}...' (lang: {language})")
        
        # Perform analysis
        result = text_analyzer.analyze(text, language)
        
        # Log to database
        database.log_conversation(text, 'user', result.get('emotion', 'neutral'))
        
        logger.info(f"Analysis result: emergency={result['is_emergency']}, intent={result['intent']}")
        
        return jsonify(result), 200
        
    except Exception as e:
        logger.error(f"Error in analyze_text: {str(e)}")
        return jsonify({
            'error': 'Internal server error',
            'message': str(e)
        }), 500


@app.route('/analyzeEmotion', methods=['POST'])
def analyze_emotion():
    """
    Analyze emotion from audio features or audio data.
    
    Request Body:
        {
            "audio": "string - Base64 encoded audio data",
            "format": "string - Audio format (wav, mp3)",
            "features": {  // Alternative: provide pre-extracted features
                "pitch": float,
                "energy": float,
                "speech_rate": float
            }
        }
    
    Returns:
        JSON with emotion analysis:
        - emotion: happy | neutral | sad | distressed
        - confidence: float (0-1)
        - features: extracted audio features
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({
                'error': 'Missing request body'
            }), 400
        
        # Check if raw audio or features provided
        if 'features' in data:
            # Use provided features
            features = data['features']
            result = emotion_detector.classify_from_features(features)
        elif 'audio' in data:
            # Extract features from audio
            audio_data = data['audio']
            audio_format = data.get('format', 'wav')
            result = emotion_detector.analyze_audio(audio_data, audio_format)
        else:
            return jsonify({
                'error': 'Either audio or features must be provided'
            }), 400
        
        # Log emotion
        database.log_emotion(result['emotion'], result['confidence'])
        
        logger.info(f"Emotion detected: {result['emotion']} (confidence: {result['confidence']:.2f})")
        
        return jsonify(result), 200
        
    except Exception as e:
        logger.error(f"Error in analyze_emotion: {str(e)}")
        return jsonify({
            'error': 'Internal server error',
            'message': str(e)
        }), 500


@app.route('/riskScore', methods=['POST'])
def calculate_risk_score():
    """
    Calculate risk score based on various factors.
    
    Request Body:
        {
            "emotion": "string - Current emotion",
            "intent": "string - Current intent (NORMAL/EMERGENCY)",
            "medicine_missed": boolean,
            "previous_score": int (optional)
        }
    
    Returns:
        JSON with risk score:
        - risk_score: int (0-10)
        - risk_level: LOW | MEDIUM | HIGH
        - factors: list of contributing factors
        - alert_triggered: boolean
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({
                'error': 'Missing request body'
            }), 400
        
        emotion = data.get('emotion', 'neutral')
        intent = data.get('intent', 'NORMAL')
        medicine_missed = data.get('medicine_missed', False)
        previous_score = data.get('previous_score', 0)
        
        # Calculate risk score
        result = risk_calculator.calculate(
            emotion=emotion,
            intent=intent,
            medicine_missed=medicine_missed,
            previous_score=previous_score
        )
        
        # Log risk score
        database.log_risk_score(result['risk_score'], result['factors'])
        
        logger.info(f"Risk score calculated: {result['risk_score']} ({result['risk_level']})")
        
        return jsonify(result), 200
        
    except Exception as e:
        logger.error(f"Error in calculate_risk_score: {str(e)}")
        return jsonify({
            'error': 'Internal server error',
            'message': str(e)
        }), 500


@app.route('/conversation', methods=['GET'])
def get_conversations():
    """
    Get recent conversation history.
    
    Query Parameters:
        limit: int - Number of conversations to return (default: 20)
    
    Returns:
        JSON with conversation list
    """
    try:
        limit = request.args.get('limit', 20, type=int)
        conversations = database.get_conversations(limit)
        
        return jsonify({
            'conversations': conversations,
            'count': len(conversations)
        }), 200
        
    except Exception as e:
        logger.error(f"Error in get_conversations: {str(e)}")
        return jsonify({
            'error': 'Internal server error',
            'message': str(e)
        }), 500


@app.route('/emotions/today', methods=['GET'])
def get_today_emotions():
    """
    Get today's emotion summary.
    
    Returns:
        JSON with emotion counts
    """
    try:
        emotions = database.get_today_emotions()
        
        return jsonify({
            'emotions': emotions,
            'date': datetime.now().strftime('%Y-%m-%d')
        }), 200
        
    except Exception as e:
        logger.error(f"Error in get_today_emotions: {str(e)}")
        return jsonify({
            'error': 'Internal server error',
            'message': str(e)
        }), 500


@app.route('/emergency', methods=['POST'])
def log_emergency():
    """
    Log an emergency event.
    
    Request Body:
        {
            "type": "string - Emergency type",
            "details": "string - Additional details"
        }
    
    Returns:
        JSON confirmation
    """
    try:
        data = request.get_json()
        
        emergency_type = data.get('type', 'unknown')
        details = data.get('details', '')
        
        database.log_emergency(emergency_type, details)
        
        logger.warning(f"EMERGENCY LOGGED: {emergency_type} - {details}")
        
        return jsonify({
            'status': 'logged',
            'type': emergency_type,
            'timestamp': datetime.now().isoformat()
        }), 200
        
    except Exception as e:
        logger.error(f"Error in log_emergency: {str(e)}")
        return jsonify({
            'error': 'Internal server error',
            'message': str(e)
        }), 500


@app.route('/chat', methods=['POST'])
def ai_chat():
    """
    Get AI response for user message.
    
    Request Body:
        {
            "message": "string - User's message",
            "emotion": "string - Detected emotion (optional)",
            "language": "string - Language code: en, hi, mr (optional)"
        }
    
    Returns:
        JSON with AI response:
        - response: AI generated response text
        - detected_emotion: Emotion detected from text
    """
    try:
        data = request.get_json()
        
        if not data or 'message' not in data:
            return jsonify({
                'error': 'Missing required field: message'
            }), 400
        
        message = data['message']
        language = data.get('language', 'en')
        provided_emotion = data.get('emotion', None)
        
        logger.info(f"AI Chat request: '{message[:50]}...' (lang: {language})")
        
        # Detect emotion from text if not provided
        detected_emotion = ai_companion.analyze_emotion_from_text(message, language)
        emotion = provided_emotion if provided_emotion else detected_emotion
        
        # Get AI response
        response = ai_companion.get_response(message, emotion, language)
        
        # Log conversation
        database.log_conversation(message, 'user', emotion)
        database.log_conversation(response, 'ai', 'neutral')
        
        logger.info(f"AI Response generated: '{response[:50]}...'")
        
        return jsonify({
            'response': response,
            'detected_emotion': detected_emotion,
            'language': language
        }), 200
        
    except Exception as e:
        logger.error(f"Error in ai_chat: {str(e)}")
        return jsonify({
            'error': 'Internal server error',
            'message': str(e)
        }), 500


# ==================== Error Handlers ====================

@app.errorhandler(404)
def not_found(error):
    return jsonify({
        'error': 'Not found',
        'message': 'The requested endpoint does not exist'
    }), 404


@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        'error': 'Internal server error',
        'message': 'An unexpected error occurred'
    }), 500


# ==================== Main Entry Point ====================

if __name__ == '__main__':
    logger.info("Starting Elder Companion API Server...")
    
    # Initialize database
    database.initialize()
    
    # Run server
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True,
        threaded=True
    )
