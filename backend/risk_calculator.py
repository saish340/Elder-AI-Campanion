"""
AI Elder Companion - Risk Calculator Module

Calculates health risk scores based on:
- Detected emotions
- Intent classification (emergency vs normal)
- Medicine compliance
- Historical patterns

Risk Scoring Logic:
- Emotion "sad": +2 points
- Emotion "distressed": +4 points
- Intent "EMERGENCY": +5 points
- Medicine missed: +3 points
- High risk threshold: >= 6 (triggers alert)

Author: Elder Companion Team
Version: 1.0
"""

import logging
from typing import Dict, Any, List
from datetime import datetime

logger = logging.getLogger(__name__)


class RiskCalculator:
    """
    Calculates risk scores based on various health indicators.
    """
    
    def __init__(self):
        """Initialize the risk calculator with scoring rules."""
        
        # Emotion risk scores
        self.emotion_scores = {
            'happy': -1,       # Reduces risk
            'neutral': 0,      # No change
            'sad': 2,          # Moderate risk increase
            'distressed': 4    # Significant risk increase
        }
        
        # Intent risk scores
        self.intent_scores = {
            'NORMAL': 0,
            'EMERGENCY': 5
        }
        
        # Other risk factors
        self.medicine_missed_score = 3
        
        # Risk level thresholds
        self.thresholds = {
            'low': 0,
            'medium': 3,
            'high': 6
        }
        
        # Maximum risk score
        self.max_score = 10
        
        logger.info("RiskCalculator initialized")
    
    def calculate(
        self,
        emotion: str,
        intent: str,
        medicine_missed: bool,
        previous_score: int = 0,
        additional_factors: Dict[str, Any] = None
    ) -> Dict[str, Any]:
        """
        Calculate comprehensive risk score.
        
        Args:
            emotion: Current detected emotion
            intent: Current intent (NORMAL/EMERGENCY)
            medicine_missed: Whether medicine was missed
            previous_score: Previous risk score (for trend analysis)
            additional_factors: Any additional risk factors
        
        Returns:
            Dictionary with risk calculation results
        """
        factors = []
        score = 0
        
        # ==================== Emotion Factor ====================
        emotion_lower = emotion.lower()
        emotion_contribution = self.emotion_scores.get(emotion_lower, 0)
        
        if emotion_contribution != 0:
            factors.append({
                'name': f'emotion_{emotion_lower}',
                'contribution': emotion_contribution,
                'description': f'Emotion detected: {emotion}'
            })
            score += emotion_contribution
        
        # ==================== Intent Factor ====================
        intent_upper = intent.upper()
        intent_contribution = self.intent_scores.get(intent_upper, 0)
        
        if intent_contribution > 0:
            factors.append({
                'name': 'emergency_intent',
                'contribution': intent_contribution,
                'description': 'Emergency keywords detected in speech'
            })
            score += intent_contribution
        
        # ==================== Medicine Factor ====================
        if medicine_missed:
            factors.append({
                'name': 'medicine_missed',
                'contribution': self.medicine_missed_score,
                'description': 'Medicine reminder not confirmed'
            })
            score += self.medicine_missed_score
        
        # ==================== Additional Factors ====================
        if additional_factors:
            for factor_name, factor_value in additional_factors.items():
                if isinstance(factor_value, (int, float)) and factor_value > 0:
                    factors.append({
                        'name': factor_name,
                        'contribution': int(factor_value),
                        'description': f'Additional factor: {factor_name}'
                    })
                    score += int(factor_value)
        
        # ==================== Score Normalization ====================
        # Ensure score is within valid range
        score = max(0, min(score, self.max_score))
        
        # ==================== Risk Level Determination ====================
        risk_level = self._get_risk_level(score)
        
        # ==================== Alert Decision ====================
        alert_triggered = score >= self.thresholds['high']
        
        # ==================== Trend Analysis ====================
        trend = self._analyze_trend(score, previous_score)
        
        # ==================== Recommendations ====================
        recommendations = self._get_recommendations(risk_level, factors)
        
        return {
            'risk_score': score,
            'risk_level': risk_level,
            'factors': factors,
            'alert_triggered': alert_triggered,
            'trend': trend,
            'recommendations': recommendations,
            'previous_score': previous_score,
            'timestamp': datetime.now().isoformat()
        }
    
    def _get_risk_level(self, score: int) -> str:
        """
        Determine risk level from score.
        
        Args:
            score: Calculated risk score
        
        Returns:
            Risk level string (LOW/MEDIUM/HIGH)
        """
        if score >= self.thresholds['high']:
            return 'HIGH'
        elif score >= self.thresholds['medium']:
            return 'MEDIUM'
        else:
            return 'LOW'
    
    def _analyze_trend(self, current: int, previous: int) -> Dict[str, Any]:
        """
        Analyze risk score trend.
        
        Args:
            current: Current risk score
            previous: Previous risk score
        
        Returns:
            Trend analysis dictionary
        """
        difference = current - previous
        
        if difference > 2:
            direction = 'increasing_rapidly'
            concern = 'high'
        elif difference > 0:
            direction = 'increasing'
            concern = 'moderate'
        elif difference < -2:
            direction = 'decreasing_rapidly'
            concern = 'low'
        elif difference < 0:
            direction = 'decreasing'
            concern = 'low'
        else:
            direction = 'stable'
            concern = 'moderate' if current >= 3 else 'low'
        
        return {
            'direction': direction,
            'difference': difference,
            'concern_level': concern
        }
    
    def _get_recommendations(
        self,
        risk_level: str,
        factors: List[Dict[str, Any]]
    ) -> List[str]:
        """
        Generate recommendations based on risk level and factors.
        
        Args:
            risk_level: Current risk level
            factors: Contributing risk factors
        
        Returns:
            List of recommendation strings
        """
        recommendations = []
        
        # Risk level based recommendations
        if risk_level == 'HIGH':
            recommendations.append("Caregiver has been notified of elevated risk")
            recommendations.append("Please check in with the elder immediately")
        elif risk_level == 'MEDIUM':
            recommendations.append("Consider checking in with the elder")
            recommendations.append("Monitor for any changes in condition")
        else:
            recommendations.append("Risk level is normal")
        
        # Factor-specific recommendations
        factor_names = [f['name'] for f in factors]
        
        if 'emotion_sad' in factor_names:
            recommendations.append("Elder may benefit from a friendly conversation")
        
        if 'emotion_distressed' in factor_names:
            recommendations.append("Elder appears anxious - consider calming activities")
        
        if 'medicine_missed' in factor_names:
            recommendations.append("Follow up on missed medication")
        
        if 'emergency_intent' in factor_names:
            recommendations.append("Verify if immediate medical attention is needed")
        
        return recommendations
    
    def calculate_weekly_average(self, daily_scores: List[int]) -> Dict[str, Any]:
        """
        Calculate weekly risk average and patterns.
        
        Args:
            daily_scores: List of daily risk scores
        
        Returns:
            Weekly analysis dictionary
        """
        if not daily_scores:
            return {
                'average': 0,
                'max': 0,
                'min': 0,
                'high_risk_days': 0,
                'pattern': 'insufficient_data'
            }
        
        average = sum(daily_scores) / len(daily_scores)
        high_risk_days = sum(1 for s in daily_scores if s >= self.thresholds['high'])
        
        # Determine pattern
        if len(daily_scores) >= 3:
            recent = daily_scores[-3:]
            if all(s >= s2 for s, s2 in zip(recent[1:], recent[:-1])):
                pattern = 'increasing'
            elif all(s <= s2 for s, s2 in zip(recent[1:], recent[:-1])):
                pattern = 'decreasing'
            else:
                pattern = 'fluctuating'
        else:
            pattern = 'insufficient_data'
        
        return {
            'average': round(average, 1),
            'max': max(daily_scores),
            'min': min(daily_scores),
            'high_risk_days': high_risk_days,
            'pattern': pattern,
            'total_days': len(daily_scores)
        }
