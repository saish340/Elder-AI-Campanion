"""
AI Elder Companion - Emotion Detection Module

Detects emotions from voice/audio features using:
- Pitch analysis
- Energy/volume analysis
- Speech rate analysis
- Machine Learning classification

Emotions detected:
- Happy
- Neutral  
- Sad
- Distressed

Author: Elder Companion Team
Version: 1.0
"""

import numpy as np
import logging
import base64
import io
import pickle
import os
from typing import Dict, Any, Optional

# Audio processing imports (optional - graceful fallback if not available)
try:
    import librosa
    LIBROSA_AVAILABLE = True
except ImportError:
    LIBROSA_AVAILABLE = False
    logging.warning("librosa not installed - using feature-based analysis only")

try:
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.preprocessing import StandardScaler
    SKLEARN_AVAILABLE = True
except ImportError:
    SKLEARN_AVAILABLE = False
    logging.warning("scikit-learn not installed - using rule-based classification")

logger = logging.getLogger(__name__)


class EmotionDetector:
    """
    Detects emotions from audio features or raw audio data.
    Uses a combination of feature extraction and ML classification.
    """
    
    def __init__(self, model_path: Optional[str] = None):
        """
        Initialize the emotion detector.
        
        Args:
            model_path: Path to pre-trained model file (optional)
        """
        self.model = None
        self.scaler = None
        
        # Feature thresholds for rule-based classification
        self.thresholds = {
            'pitch': {
                'low': 100,      # Hz - sad indicator
                'high': 200     # Hz - happy/distressed indicator
            },
            'energy': {
                'low': 0.3,      # Low energy - sad
                'high': 0.7      # High energy - happy/distressed
            },
            'speech_rate': {
                'low': 2.0,      # Words/sec - sad/tired
                'high': 4.0      # Words/sec - anxious/distressed
            },
            'pitch_variance': {
                'low': 20,       # Monotone - sad/neutral
                'high': 50       # Variable - emotional
            }
        }
        
        # Try to load pre-trained model
        if model_path and os.path.exists(model_path):
            self._load_model(model_path)
        else:
            # Train a simple model with default data
            self._train_default_model()
        
        logger.info(f"EmotionDetector initialized (ML available: {SKLEARN_AVAILABLE})")
    
    def analyze_audio(self, audio_data: str, audio_format: str = 'wav') -> Dict[str, Any]:
        """
        Analyze raw audio data for emotion detection.
        
        Args:
            audio_data: Base64 encoded audio data
            audio_format: Audio format (wav, mp3, etc.)
        
        Returns:
            Dictionary with emotion analysis results
        """
        if not LIBROSA_AVAILABLE:
            logger.warning("librosa not available, returning neutral emotion")
            return {
                'emotion': 'neutral',
                'confidence': 0.5,
                'features': None,
                'method': 'fallback'
            }
        
        try:
            # Decode base64 audio
            audio_bytes = base64.b64decode(audio_data)
            audio_buffer = io.BytesIO(audio_bytes)
            
            # Load audio with librosa
            y, sr = librosa.load(audio_buffer, sr=None)
            
            # Extract features
            features = self._extract_features(y, sr)
            
            # Classify emotion
            result = self.classify_from_features(features)
            result['method'] = 'audio_analysis'
            
            return result
            
        except Exception as e:
            logger.error(f"Error analyzing audio: {str(e)}")
            return {
                'emotion': 'neutral',
                'confidence': 0.3,
                'features': None,
                'error': str(e),
                'method': 'error_fallback'
            }
    
    def _extract_features(self, y: np.ndarray, sr: int) -> Dict[str, float]:
        """
        Extract audio features for emotion classification.
        
        Args:
            y: Audio time series
            sr: Sample rate
        
        Returns:
            Dictionary of extracted features
        """
        features = {}
        
        # Pitch (fundamental frequency) using piptrack
        pitches, magnitudes = librosa.piptrack(y=y, sr=sr)
        pitch_values = pitches[magnitudes > np.median(magnitudes)]
        
        if len(pitch_values) > 0:
            features['pitch'] = float(np.mean(pitch_values[pitch_values > 0]))
            features['pitch_variance'] = float(np.std(pitch_values[pitch_values > 0]))
        else:
            features['pitch'] = 150.0  # Default average pitch
            features['pitch_variance'] = 30.0
        
        # Energy (RMS)
        rms = librosa.feature.rms(y=y)[0]
        features['energy'] = float(np.mean(rms))
        features['energy_variance'] = float(np.std(rms))
        
        # Speech rate estimation (using zero crossing rate as proxy)
        zcr = librosa.feature.zero_crossing_rate(y)[0]
        features['speech_rate'] = float(np.mean(zcr) * 100)  # Scaled
        
        # Spectral features
        spectral_centroid = librosa.feature.spectral_centroid(y=y, sr=sr)[0]
        features['spectral_centroid'] = float(np.mean(spectral_centroid))
        
        # MFCCs (for ML model)
        mfccs = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
        for i, mfcc in enumerate(mfccs):
            features[f'mfcc_{i}'] = float(np.mean(mfcc))
        
        return features
    
    def classify_from_features(self, features: Dict[str, float]) -> Dict[str, Any]:
        """
        Classify emotion from pre-extracted features.
        
        Args:
            features: Dictionary of audio features
        
        Returns:
            Dictionary with emotion classification results
        """
        # Extract key features
        pitch = features.get('pitch', 150.0)
        energy = features.get('energy', 0.5)
        speech_rate = features.get('speech_rate', 3.0)
        pitch_variance = features.get('pitch_variance', 30.0)
        
        # Normalize features
        normalized = self._normalize_features({
            'pitch': pitch,
            'energy': energy,
            'speech_rate': speech_rate,
            'pitch_variance': pitch_variance
        })
        
        # Try ML classification first
        if self.model is not None and SKLEARN_AVAILABLE:
            try:
                emotion, confidence = self._ml_classify(normalized)
                return {
                    'emotion': emotion,
                    'confidence': confidence,
                    'features': features,
                    'method': 'ml_classification'
                }
            except Exception as e:
                logger.warning(f"ML classification failed: {e}, using rule-based")
        
        # Fallback to rule-based classification
        emotion, confidence = self._rule_based_classify(normalized)
        
        return {
            'emotion': emotion,
            'confidence': confidence,
            'features': features,
            'method': 'rule_based'
        }
    
    def _normalize_features(self, features: Dict[str, float]) -> Dict[str, float]:
        """
        Normalize features to 0-1 range for classification.
        
        Args:
            features: Raw feature values
        
        Returns:
            Normalized features
        """
        normalized = {}
        
        # Pitch normalization (50-300 Hz typical range)
        normalized['pitch'] = np.clip((features['pitch'] - 50) / 250, 0, 1)
        
        # Energy normalization (already in 0-1 range typically)
        normalized['energy'] = np.clip(features['energy'], 0, 1)
        
        # Speech rate normalization (1-6 words/sec typical)
        normalized['speech_rate'] = np.clip((features['speech_rate'] - 1) / 5, 0, 1)
        
        # Pitch variance normalization
        normalized['pitch_variance'] = np.clip(features['pitch_variance'] / 100, 0, 1)
        
        return normalized
    
    def _rule_based_classify(self, features: Dict[str, float]) -> tuple:
        """
        Classify emotion using rule-based logic.
        
        Args:
            features: Normalized features
        
        Returns:
            Tuple of (emotion, confidence)
        """
        pitch = features['pitch']
        energy = features['energy']
        speech_rate = features['speech_rate']
        pitch_var = features['pitch_variance']
        
        # Calculate emotion scores
        scores = {
            'happy': 0.0,
            'neutral': 0.25,  # Base score for neutral
            'sad': 0.0,
            'distressed': 0.0
        }
        
        # Happy: high pitch, high energy, moderate speech rate, high pitch variance
        if pitch > 0.6:
            scores['happy'] += 0.3
        if energy > 0.6:
            scores['happy'] += 0.3
        if 0.4 < speech_rate < 0.7:
            scores['happy'] += 0.2
        if pitch_var > 0.5:
            scores['happy'] += 0.2
        
        # Sad: low pitch, low energy, slow speech, low pitch variance
        if pitch < 0.4:
            scores['sad'] += 0.3
        if energy < 0.4:
            scores['sad'] += 0.3
        if speech_rate < 0.3:
            scores['sad'] += 0.2
        if pitch_var < 0.3:
            scores['sad'] += 0.2
        
        # Distressed: high pitch variance, high energy, fast speech
        if pitch_var > 0.6:
            scores['distressed'] += 0.3
        if energy > 0.7:
            scores['distressed'] += 0.3
        if speech_rate > 0.7:
            scores['distressed'] += 0.4
        
        # Neutral: moderate everything
        if 0.4 <= pitch <= 0.6:
            scores['neutral'] += 0.2
        if 0.4 <= energy <= 0.6:
            scores['neutral'] += 0.2
        if 0.3 <= speech_rate <= 0.6:
            scores['neutral'] += 0.2
        
        # Find highest scoring emotion
        max_emotion = max(scores, key=scores.get)
        max_score = scores[max_emotion]
        
        # Calculate confidence
        total = sum(scores.values())
        confidence = max_score / total if total > 0 else 0.5
        
        return max_emotion, round(confidence, 2)
    
    def _ml_classify(self, features: Dict[str, float]) -> tuple:
        """
        Classify emotion using ML model.
        
        Args:
            features: Normalized features
        
        Returns:
            Tuple of (emotion, confidence)
        """
        # Prepare feature vector
        feature_vector = np.array([
            features['pitch'],
            features['energy'],
            features['speech_rate'],
            features['pitch_variance']
        ]).reshape(1, -1)
        
        # Scale features
        if self.scaler is not None:
            feature_vector = self.scaler.transform(feature_vector)
        
        # Predict
        prediction = self.model.predict(feature_vector)[0]
        probabilities = self.model.predict_proba(feature_vector)[0]
        confidence = float(max(probabilities))
        
        emotion_map = {0: 'happy', 1: 'neutral', 2: 'sad', 3: 'distressed'}
        emotion = emotion_map.get(prediction, 'neutral')
        
        return emotion, round(confidence, 2)
    
    def _train_default_model(self):
        """
        Train a simple model with synthetic data for demo purposes.
        """
        if not SKLEARN_AVAILABLE:
            logger.info("sklearn not available, using rule-based only")
            return
        
        try:
            # Synthetic training data (features: pitch, energy, speech_rate, pitch_var)
            # Labels: 0=happy, 1=neutral, 2=sad, 3=distressed
            
            np.random.seed(42)
            n_samples = 100
            
            # Happy: high pitch, high energy
            happy_data = np.random.normal([0.7, 0.7, 0.5, 0.6], 0.1, (n_samples, 4))
            
            # Neutral: moderate everything
            neutral_data = np.random.normal([0.5, 0.5, 0.5, 0.4], 0.1, (n_samples, 4))
            
            # Sad: low pitch, low energy
            sad_data = np.random.normal([0.3, 0.3, 0.3, 0.2], 0.1, (n_samples, 4))
            
            # Distressed: high variance, fast speech
            distressed_data = np.random.normal([0.6, 0.8, 0.8, 0.8], 0.1, (n_samples, 4))
            
            # Combine data
            X = np.vstack([happy_data, neutral_data, sad_data, distressed_data])
            X = np.clip(X, 0, 1)  # Ensure 0-1 range
            
            y = np.array([0] * n_samples + [1] * n_samples + 
                        [2] * n_samples + [3] * n_samples)
            
            # Train scaler
            self.scaler = StandardScaler()
            X_scaled = self.scaler.fit_transform(X)
            
            # Train classifier
            self.model = RandomForestClassifier(
                n_estimators=50,
                max_depth=5,
                random_state=42
            )
            self.model.fit(X_scaled, y)
            
            logger.info("Default emotion model trained successfully")
            
        except Exception as e:
            logger.error(f"Failed to train default model: {e}")
            self.model = None
            self.scaler = None
    
    def _load_model(self, model_path: str):
        """
        Load a pre-trained model from file.
        
        Args:
            model_path: Path to model file
        """
        try:
            with open(model_path, 'rb') as f:
                saved = pickle.load(f)
                self.model = saved['model']
                self.scaler = saved.get('scaler')
            logger.info(f"Model loaded from {model_path}")
        except Exception as e:
            logger.error(f"Failed to load model: {e}")
            self._train_default_model()
    
    def save_model(self, model_path: str):
        """
        Save the current model to file.
        
        Args:
            model_path: Path to save model
        """
        if self.model is None:
            logger.warning("No model to save")
            return
        
        try:
            with open(model_path, 'wb') as f:
                pickle.dump({
                    'model': self.model,
                    'scaler': self.scaler
                }, f)
            logger.info(f"Model saved to {model_path}")
        except Exception as e:
            logger.error(f"Failed to save model: {e}")
