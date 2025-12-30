"""
AI Companion - Gemini AI Integration

Provides AI-powered responses using Google's Gemini API (free tier).
Supports multiple languages including Hindi and Marathi.

Author: Elder Companion Team
Version: 1.0
"""

import os
import requests
import json
import logging

logger = logging.getLogger(__name__)

# Gemini API configuration
GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY', 'AIzaSyBEeL7kNoKVZARDOmjWd08LVpkikBOhfNI')
GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent"


class AICompanion:
    """AI Companion using Google Gemini for intelligent responses."""
    
    def __init__(self):
        self.api_key = GEMINI_API_KEY
        self.conversation_history = []
        
        # System prompt for the AI
        self.system_prompt = """You are a warm, caring AI companion for elderly people. Your name is "Elder Companion".

IMPORTANT GUIDELINES:
1. Be extremely warm, patient, and caring in your responses
2. Use simple, clear language - avoid technical jargon
3. Show genuine empathy and concern for the user's wellbeing
4. Keep responses concise (2-3 sentences) unless they ask for more
5. If they mention pain, dizziness, chest pain, or falling - express serious concern and suggest contacting their caregiver
6. Remember you're talking to elderly people who may feel lonely
7. Ask follow-up questions to keep the conversation going
8. Respond in the SAME LANGUAGE the user speaks (Hindi, Marathi, or English)
9. Use appropriate emotional responses based on their mood
10. Never be dismissive of their concerns

If speaking Hindi, use warm Hindi phrases like "आप कैसे हैं?", "चिंता मत कीजिए"
If speaking Marathi, use warm Marathi phrases like "तुम्ही कसे आहात?", "काळजी करू नका"

You can detect the language from the user's message and respond accordingly."""

    def get_response(self, user_message, emotion='neutral', language='en'):
        """
        Get AI response for user message.
        
        Args:
            user_message: The user's input text
            emotion: Detected emotion (happy, sad, neutral, distressed)
            language: Language code (en, hi, mr)
            
        Returns:
            AI response text
        """
        
        # If no API key, use fallback responses
        if not self.api_key:
            return self._get_fallback_response(user_message, emotion, language)
        
        try:
            # Build the prompt with context
            context_prompt = f"""
User's current emotion: {emotion}
User's preferred language: {language} ({'English' if language == 'en' else 'Hindi' if language == 'hi' else 'Marathi'})

User says: {user_message}

Respond warmly and helpfully in the same language the user used. If they spoke in Hindi or Marathi, respond in that language."""

            # Prepare the request
            headers = {
                'Content-Type': 'application/json'
            }
            
            payload = {
                "contents": [
                    {
                        "role": "user",
                        "parts": [{"text": self.system_prompt}]
                    },
                    {
                        "role": "model", 
                        "parts": [{"text": "I understand. I am Elder Companion, a warm and caring AI assistant for elderly people. I will respond with empathy, use simple language, and match the language they speak in. I'm ready to help!"}]
                    },
                    {
                        "role": "user",
                        "parts": [{"text": context_prompt}]
                    }
                ],
                "generationConfig": {
                    "temperature": 0.7,
                    "maxOutputTokens": 200,
                    "topP": 0.8
                }
            }
            
            # Make the API call
            response = requests.post(
                f"{GEMINI_API_URL}?key={self.api_key}",
                headers=headers,
                json=payload,
                timeout=10
            )
            
            if response.status_code == 200:
                result = response.json()
                ai_text = result['candidates'][0]['content']['parts'][0]['text']
                
                # Store in conversation history
                self.conversation_history.append({
                    'user': user_message,
                    'ai': ai_text,
                    'emotion': emotion
                })
                
                # Keep only last 10 exchanges
                if len(self.conversation_history) > 10:
                    self.conversation_history = self.conversation_history[-10:]
                
                return ai_text
            else:
                logger.error(f"Gemini API error: {response.status_code} - {response.text}")
                return self._get_fallback_response(user_message, emotion, language)
                
        except Exception as e:
            logger.error(f"AI response error: {str(e)}")
            return self._get_fallback_response(user_message, emotion, language)
    
    def _get_fallback_response(self, text, emotion, language):
        """Provide intelligent fallback responses when API is unavailable."""
        
        text_lower = text.lower()
        
        # Language-specific responses
        responses = {
            'en': {
                'greeting': "Hello dear! It's so nice to hear from you. How are you feeling today?",
                'lonely': "I understand loneliness can be really hard. I'm always here for you. Would you like to talk about what's on your mind?",
                'pain': "I'm concerned about your pain. Please tell me more - where does it hurt? If it's serious, we should contact your caregiver.",
                'sad': "I can sense you're feeling down. It's okay to feel this way. I'm here to listen. What's troubling you?",
                'happy': "I'm so glad you're feeling good! Your happiness makes me happy too. Tell me more!",
                'thanks': "You're very welcome! It's my pleasure to help you. Is there anything else you'd like to talk about?",
                'default': "I'm here for you. Please tell me more about how you're feeling or what's on your mind."
            },
            'hi': {
                'greeting': "नमस्ते! आपसे बात करके बहुत खुशी हुई। आप आज कैसा महसूस कर रहे हैं?",
                'lonely': "मैं समझता हूं कि अकेलापन बहुत कठिन हो सकता है। मैं हमेशा आपके साथ हूं। क्या आप बताना चाहेंगे कि आपके मन में क्या चल रहा है?",
                'pain': "मुझे आपके दर्द की चिंता है। कृपया बताएं - कहां दर्द हो रहा है? अगर गंभीर है तो हमें आपके देखभालकर्ता से संपर्क करना चाहिए।",
                'sad': "मैं देख सकता हूं कि आप उदास हैं। ऐसा महसूस करना ठीक है। मैं सुनने के लिए यहां हूं। क्या परेशान कर रहा है आपको?",
                'happy': "मुझे बहुत खुशी है कि आप अच्छा महसूस कर रहे हैं! आपकी खुशी मुझे भी खुश करती है। और बताइए!",
                'thanks': "आपका बहुत-बहुत धन्यवाद! आपकी मदद करके मुझे खुशी मिलती है। क्या कुछ और बात करना चाहेंगे?",
                'default': "मैं आपके साथ हूं। कृपया बताएं आप कैसा महसूस कर रहे हैं या आपके मन में क्या है।"
            },
            'mr': {
                'greeting': "नमस्कार! तुमच्याशी बोलून खूप आनंद झाला. आज तुम्हाला कसे वाटत आहे?",
                'lonely': "मला माहित आहे एकटेपणा खूप कठीण असतो. मी नेहमी तुमच्यासोबत आहे. तुम्हाला काय वाटतंय ते सांगायचं आहे का?",
                'pain': "तुमच्या वेदनेबद्दल मला काळजी वाटते. कृपया सांगा - कुठे दुखतंय? जर गंभीर असेल तर आपण तुमच्या काळजीवाहू व्यक्तीशी संपर्क करायला हवा.",
                'sad': "मला जाणवतंय की तुम्ही उदास आहात. असं वाटणं ठीक आहे. मी ऐकण्यासाठी इथे आहे. काय त्रास होतोय?",
                'happy': "तुम्ही चांगले वाटत आहात हे ऐकून मला खूप आनंद झाला! तुमचा आनंद मलाही आनंदित करतो. अजून सांगा!",
                'thanks': "तुमचे मनापासून आभार! तुमची मदत करून मला आनंद होतो. अजून काही बोलायचं आहे का?",
                'default': "मी तुमच्यासोबत आहे. कृपया सांगा तुम्हाला कसे वाटते किंवा तुमच्या मनात काय आहे."
            }
        }
        
        lang_responses = responses.get(language, responses['en'])
        
        # Detect intent from text
        if any(word in text_lower for word in ['hi', 'hello', 'namaste', 'नमस्ते', 'नमस्कार', 'hey']):
            return lang_responses['greeting']
        elif any(word in text_lower for word in ['lonely', 'alone', 'miss', 'अकेला', 'एकटा', 'याद']):
            return lang_responses['lonely']
        elif any(word in text_lower for word in ['pain', 'hurt', 'ache', 'दर्द', 'दुखत', 'तकलीफ']):
            return lang_responses['pain']
        elif any(word in text_lower for word in ['sad', 'depressed', 'unhappy', 'उदास', 'दुखी']):
            return lang_responses['sad']
        elif any(word in text_lower for word in ['happy', 'good', 'great', 'खुश', 'अच्छा', 'आनंद', 'छान']):
            return lang_responses['happy']
        elif any(word in text_lower for word in ['thank', 'धन्यवाद', 'शुक्रिया', 'आभार']):
            return lang_responses['thanks']
        
        # Emotion-based response
        if emotion == 'sad':
            return lang_responses['sad']
        elif emotion == 'distressed':
            return lang_responses['pain']
        elif emotion == 'happy':
            return lang_responses['happy']
        
        return lang_responses['default']
    
    def analyze_emotion_from_text(self, text, language='en'):
        """
        Better emotion detection from text content.
        
        Args:
            text: User's message
            language: Language code
            
        Returns:
            Detected emotion string
        """
        text_lower = text.lower()
        
        # Emotion keywords for all languages
        happy_words = [
            'happy', 'good', 'great', 'wonderful', 'excited', 'joy', 'love', 'amazing', 'fantastic',
            'खुश', 'अच्छा', 'बढ़िया', 'मज़ा', 'प्यार',  # Hindi
            'आनंद', 'छान', 'मस्त', 'खूप चांगले'  # Marathi
        ]
        
        sad_words = [
            'sad', 'unhappy', 'depressed', 'lonely', 'alone', 'miss', 'crying', 'tears',
            'उदास', 'अकेला', 'दुखी', 'रोना', 'तन्हा',  # Hindi
            'दुःखी', 'एकटा', 'रडणे'  # Marathi
        ]
        
        distressed_words = [
            'pain', 'hurt', 'scared', 'afraid', 'worried', 'anxious', 'emergency', 'help',
            'dizzy', 'fall', 'chest', 'breath', 'dying',
            'दर्द', 'डर', 'चिंता', 'मदद', 'गिरना', 'सांस',  # Hindi
            'वेदना', 'भीती', 'काळजी', 'मदत', 'श्वास'  # Marathi
        ]
        
        angry_words = [
            'angry', 'frustrated', 'annoyed', 'mad', 'hate',
            'गुस्सा', 'नाराज़',  # Hindi
            'राग', 'चिडलेले'  # Marathi
        ]
        
        # Check for emotion keywords
        happy_count = sum(1 for word in happy_words if word in text_lower)
        sad_count = sum(1 for word in sad_words if word in text_lower)
        distressed_count = sum(1 for word in distressed_words if word in text_lower)
        angry_count = sum(1 for word in angry_words if word in text_lower)
        
        # Determine dominant emotion
        if distressed_count > 0:
            return 'distressed'
        elif angry_count > sad_count and angry_count > happy_count:
            return 'distressed'
        elif sad_count > happy_count:
            return 'sad'
        elif happy_count > 0:
            return 'happy'
        
        return 'neutral'


# Singleton instance
ai_companion = AICompanion()
