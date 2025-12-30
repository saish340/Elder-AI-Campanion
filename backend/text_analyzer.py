"""
AI Elder Companion - Text Analyzer Module

Analyzes text input for:
- Emergency keyword detection
- Intent classification (NORMAL vs EMERGENCY)
- Basic sentiment/emotion from text
- Keyword extraction

Author: Elder Companion Team
Version: 1.0
"""

import re
import logging
from typing import Dict, List, Any

logger = logging.getLogger(__name__)


class TextAnalyzer:
    """
    Analyzes text for emergency detection and intent classification.
    Uses keyword matching and simple NLP techniques.
    """
    
    def __init__(self):
        """Initialize the text analyzer with keyword dictionaries."""
        
        # Emergency keywords - high priority
        self.emergency_keywords = {
            'critical': [
                'help', 'emergency', 'ambulance', 'hospital',
                'dying', 'death', 'unconscious', 'not breathing'
            ],
            'medical': [
                'pain', 'chest pain', 'heart', 'stroke', 'attack',
                'breathing', 'cant breathe', 'suffocating',
                'bleeding', 'blood', 'wound', 'injury'
            ],
            'accident': [
                'fall', 'fell', 'fallen', 'slip', 'slipped',
                'accident', 'hurt', 'injured', 'broken'
            ],
            'distress': [
                'dizzy', 'faint', 'fainting', 'weak', 'collapse',
                'numb', 'paralyzed', 'cant move', 'cant see'
            ]
        }
        
        # Emotion keywords
        self.emotion_keywords = {
            'happy': [
                'happy', 'good', 'great', 'wonderful', 'excellent',
                'fine', 'well', 'better', 'fantastic', 'amazing',
                'joy', 'pleased', 'delighted', 'cheerful', 'content'
            ],
            'sad': [
                'sad', 'unhappy', 'down', 'depressed', 'lonely',
                'alone', 'miss', 'missing', 'tired', 'exhausted',
                'bored', 'empty', 'hopeless', 'disappointed'
            ],
            'distressed': [
                'worried', 'anxious', 'scared', 'afraid', 'fear',
                'nervous', 'panic', 'stress', 'stressed', 'upset',
                'angry', 'frustrated', 'confused', 'lost'
            ],
            'neutral': [
                'okay', 'ok', 'alright', 'normal', 'usual', 'same'
            ]
        }
        
        # Intent patterns
        self.intent_patterns = {
            'greeting': r'\b(hello|hi|hey|good morning|good afternoon|good evening)\b',
            'farewell': r'\b(bye|goodbye|see you|take care|good night)\b',
            'gratitude': r'\b(thank|thanks|appreciate)\b',
            'affirmation': r'\b(yes|yeah|sure|okay|ok|done|finished|took)\b',
            'negation': r'\b(no|nope|not|dont|didnt|cant|wont)\b',
            'question': r'\?|what|where|when|how|why|who'
        }
        
        logger.info("TextAnalyzer initialized")
    
    def analyze(self, text: str, language: str = 'en-IN') -> Dict[str, Any]:
        """
        Perform comprehensive text analysis.
        
        Args:
            text: The text to analyze
            language: Language code (currently only English supported)
        
        Returns:
            Dictionary containing analysis results
        """
        # Normalize text
        normalized_text = self._normalize_text(text)
        
        # Detect emergency keywords
        emergency_result = self._detect_emergency(normalized_text)
        
        # Classify intent
        intent = 'EMERGENCY' if emergency_result['is_emergency'] else 'NORMAL'
        
        # Detect emotion from text
        emotion = self._detect_emotion(normalized_text)
        
        # Calculate confidence based on keyword matches
        confidence = self._calculate_confidence(
            emergency_result['keywords'],
            normalized_text
        )
        
        return {
            'is_emergency': emergency_result['is_emergency'],
            'intent': intent,
            'keywords': emergency_result['keywords'],
            'keyword_categories': emergency_result['categories'],
            'emotion': emotion,
            'confidence': confidence,
            'original_text': text,
            'normalized_text': normalized_text
        }
    
    def _normalize_text(self, text: str) -> str:
        """
        Normalize text for analysis.
        
        Args:
            text: Raw input text
        
        Returns:
            Normalized lowercase text
        """
        # Convert to lowercase
        text = text.lower().strip()
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Handle common contractions
        contractions = {
            "can't": "cant",
            "won't": "wont",
            "don't": "dont",
            "didn't": "didnt",
            "isn't": "isnt",
            "aren't": "arent",
            "wasn't": "wasnt",
            "i'm": "i am",
            "i've": "i have",
            "i'll": "i will"
        }
        for contraction, expansion in contractions.items():
            text = text.replace(contraction, expansion)
        
        return text
    
    def _detect_emergency(self, text: str) -> Dict[str, Any]:
        """
        Detect emergency keywords in text.
        
        Args:
            text: Normalized text
        
        Returns:
            Dictionary with emergency detection results
        """
        found_keywords = []
        found_categories = []
        
        # Check each category of emergency keywords
        for category, keywords in self.emergency_keywords.items():
            for keyword in keywords:
                if keyword in text:
                    found_keywords.append(keyword)
                    if category not in found_categories:
                        found_categories.append(category)
        
        # Determine if emergency based on findings
        is_emergency = len(found_keywords) > 0
        
        # Critical keywords always trigger emergency
        critical_found = any(
            kw in text for kw in self.emergency_keywords['critical']
        )
        
        return {
            'is_emergency': is_emergency,
            'is_critical': critical_found,
            'keywords': found_keywords,
            'categories': found_categories
        }
    
    def _detect_emotion(self, text: str) -> str:
        """
        Detect emotion from text content.
        
        Args:
            text: Normalized text
        
        Returns:
            Detected emotion string
        """
        emotion_scores = {
            'happy': 0,
            'sad': 0,
            'distressed': 0,
            'neutral': 0
        }
        
        # Count keyword matches for each emotion
        for emotion, keywords in self.emotion_keywords.items():
            for keyword in keywords:
                if keyword in text:
                    emotion_scores[emotion] += 1
        
        # Find dominant emotion
        max_score = max(emotion_scores.values())
        
        if max_score == 0:
            return 'neutral'
        
        # Return emotion with highest score
        for emotion, score in emotion_scores.items():
            if score == max_score:
                return emotion
        
        return 'neutral'
    
    def _calculate_confidence(self, keywords: List[str], text: str) -> float:
        """
        Calculate confidence score for the analysis.
        
        Args:
            keywords: Found emergency keywords
            text: Normalized text
        
        Returns:
            Confidence score (0.0 to 1.0)
        """
        if not keywords:
            return 0.5  # Neutral confidence when no keywords found
        
        # More keywords = higher confidence
        keyword_factor = min(len(keywords) * 0.15, 0.4)
        
        # Longer matching text = higher confidence
        text_length = len(text.split())
        length_factor = min(text_length * 0.02, 0.2)
        
        # Base confidence
        base_confidence = 0.4
        
        confidence = base_confidence + keyword_factor + length_factor
        
        return min(confidence, 1.0)
    
    def get_intent_type(self, text: str) -> str:
        """
        Get the general intent type of the text.
        
        Args:
            text: Input text
        
        Returns:
            Intent type string
        """
        normalized = self._normalize_text(text)
        
        for intent, pattern in self.intent_patterns.items():
            if re.search(pattern, normalized):
                return intent
        
        return 'statement'
    
    def extract_entities(self, text: str) -> Dict[str, List[str]]:
        """
        Extract named entities from text (simple pattern matching).
        
        Args:
            text: Input text
        
        Returns:
            Dictionary of entity types and values
        """
        entities = {
            'time': [],
            'body_parts': [],
            'symptoms': []
        }
        
        # Time patterns
        time_pattern = r'\b(\d{1,2}:\d{2}|\d{1,2}\s*(am|pm|o\'clock))\b'
        time_matches = re.findall(time_pattern, text.lower())
        entities['time'] = [m[0] if isinstance(m, tuple) else m for m in time_matches]
        
        # Body parts
        body_parts = ['head', 'chest', 'arm', 'leg', 'back', 'stomach', 'heart', 'hand', 'foot']
        for part in body_parts:
            if part in text.lower():
                entities['body_parts'].append(part)
        
        # Symptoms
        symptoms = ['pain', 'ache', 'nausea', 'dizziness', 'fatigue', 'fever']
        for symptom in symptoms:
            if symptom in text.lower():
                entities['symptoms'].append(symptom)
        
        return entities
