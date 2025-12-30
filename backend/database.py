"""
AI Elder Companion - Database Module

SQLite database for storing:
- Conversation history
- Emotion logs
- Risk score history
- Emergency events

Author: Elder Companion Team
Version: 1.0
"""

import sqlite3
import logging
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
import threading

logger = logging.getLogger(__name__)


class Database:
    """
    SQLite database handler for the Elder Companion backend.
    Thread-safe implementation for Flask.
    """
    
    def __init__(self, db_path: str = 'elder_companion.db'):
        """
        Initialize database connection.
        
        Args:
            db_path: Path to SQLite database file
        """
        self.db_path = db_path
        self._local = threading.local()
        
        logger.info(f"Database initialized: {db_path}")
    
    def _get_connection(self) -> sqlite3.Connection:
        """
        Get thread-local database connection.
        
        Returns:
            SQLite connection object
        """
        if not hasattr(self._local, 'connection'):
            self._local.connection = sqlite3.connect(
                self.db_path,
                check_same_thread=False
            )
            self._local.connection.row_factory = sqlite3.Row
        return self._local.connection
    
    def initialize(self):
        """
        Initialize database tables.
        Creates tables if they don't exist.
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        
        # Conversations table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS conversations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                message TEXT NOT NULL,
                sender TEXT NOT NULL,
                emotion TEXT,
                timestamp TEXT NOT NULL
            )
        ''')
        
        # Emotions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS emotions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                emotion TEXT NOT NULL,
                confidence REAL,
                timestamp TEXT NOT NULL
            )
        ''')
        
        # Risk scores table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS risk_scores (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                score INTEGER NOT NULL,
                level TEXT NOT NULL,
                factors TEXT,
                timestamp TEXT NOT NULL
            )
        ''')
        
        # Emergencies table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS emergencies (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                type TEXT NOT NULL,
                details TEXT,
                timestamp TEXT NOT NULL
            )
        ''')
        
        # Medicine logs table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS medicine_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                reminder_id INTEGER,
                taken INTEGER NOT NULL,
                timestamp TEXT NOT NULL
            )
        ''')
        
        conn.commit()
        logger.info("Database tables initialized")
    
    # ==================== Conversation Methods ====================
    
    def log_conversation(
        self,
        message: str,
        sender: str,
        emotion: Optional[str] = None
    ) -> int:
        """
        Log a conversation message.
        
        Args:
            message: The message text
            sender: 'user' or 'ai'
            emotion: Detected emotion (optional)
        
        Returns:
            ID of inserted record
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO conversations (message, sender, emotion, timestamp)
            VALUES (?, ?, ?, ?)
        ''', (message, sender, emotion, datetime.now().isoformat()))
        
        conn.commit()
        return cursor.lastrowid
    
    def get_conversations(self, limit: int = 20) -> List[Dict[str, Any]]:
        """
        Get recent conversations.
        
        Args:
            limit: Maximum number of conversations to return
        
        Returns:
            List of conversation dictionaries
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, message, sender, emotion, timestamp
            FROM conversations
            ORDER BY timestamp DESC
            LIMIT ?
        ''', (limit,))
        
        rows = cursor.fetchall()
        
        conversations = []
        for row in rows:
            conversations.append({
                'id': row['id'],
                'message': row['message'],
                'sender': row['sender'],
                'emotion': row['emotion'],
                'timestamp': row['timestamp']
            })
        
        return list(reversed(conversations))  # Return in chronological order
    
    # ==================== Emotion Methods ====================
    
    def log_emotion(self, emotion: str, confidence: float = 0.0) -> int:
        """
        Log a detected emotion.
        
        Args:
            emotion: Detected emotion
            confidence: Confidence score (0-1)
        
        Returns:
            ID of inserted record
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO emotions (emotion, confidence, timestamp)
            VALUES (?, ?, ?)
        ''', (emotion, confidence, datetime.now().isoformat()))
        
        conn.commit()
        return cursor.lastrowid
    
    def get_today_emotions(self) -> Dict[str, int]:
        """
        Get emotion counts for today.
        
        Returns:
            Dictionary of emotion counts
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        
        today = datetime.now().strftime('%Y-%m-%d')
        
        cursor.execute('''
            SELECT emotion, COUNT(*) as count
            FROM emotions
            WHERE timestamp LIKE ?
            GROUP BY emotion
        ''', (f'{today}%',))
        
        rows = cursor.fetchall()
        
        emotions = {
            'happy': 0,
            'neutral': 0,
            'sad': 0,
            'distressed': 0
        }
        
        for row in rows:
            emotion = row['emotion']
            if emotion in emotions:
                emotions[emotion] = row['count']
        
        return emotions
    
    def get_emotion_history(self, days: int = 7) -> List[Dict[str, Any]]:
        """
        Get emotion history for specified number of days.
        
        Args:
            days: Number of days to look back
        
        Returns:
            List of daily emotion summaries
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        
        start_date = (datetime.now() - timedelta(days=days)).strftime('%Y-%m-%d')
        
        cursor.execute('''
            SELECT DATE(timestamp) as date, emotion, COUNT(*) as count
            FROM emotions
            WHERE timestamp >= ?
            GROUP BY DATE(timestamp), emotion
            ORDER BY date
        ''', (start_date,))
        
        rows = cursor.fetchall()
        
        # Organize by date
        history = {}
        for row in rows:
            date = row['date']
            if date not in history:
                history[date] = {'happy': 0, 'neutral': 0, 'sad': 0, 'distressed': 0}
            history[date][row['emotion']] = row['count']
        
        return [{'date': k, 'emotions': v} for k, v in history.items()]
    
    # ==================== Risk Score Methods ====================
    
    def log_risk_score(
        self,
        score: int,
        factors: List[Dict[str, Any]]
    ) -> int:
        """
        Log a risk score.
        
        Args:
            score: Risk score (0-10)
            factors: Contributing factors
        
        Returns:
            ID of inserted record
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        
        # Determine level
        if score >= 6:
            level = 'HIGH'
        elif score >= 3:
            level = 'MEDIUM'
        else:
            level = 'LOW'
        
        # Convert factors to string
        factors_str = str(factors)
        
        cursor.execute('''
            INSERT INTO risk_scores (score, level, factors, timestamp)
            VALUES (?, ?, ?, ?)
        ''', (score, level, factors_str, datetime.now().isoformat()))
        
        conn.commit()
        return cursor.lastrowid
    
    def get_latest_risk_score(self) -> Optional[Dict[str, Any]]:
        """
        Get the most recent risk score.
        
        Returns:
            Risk score dictionary or None
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT score, level, factors, timestamp
            FROM risk_scores
            ORDER BY timestamp DESC
            LIMIT 1
        ''')
        
        row = cursor.fetchone()
        
        if row:
            return {
                'score': row['score'],
                'level': row['level'],
                'factors': row['factors'],
                'timestamp': row['timestamp']
            }
        return None
    
    def get_risk_score_history(self, days: int = 7) -> List[Dict[str, Any]]:
        """
        Get risk score history.
        
        Args:
            days: Number of days to look back
        
        Returns:
            List of daily risk score averages
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        
        start_date = (datetime.now() - timedelta(days=days)).strftime('%Y-%m-%d')
        
        cursor.execute('''
            SELECT DATE(timestamp) as date, 
                   AVG(score) as avg_score,
                   MAX(score) as max_score
            FROM risk_scores
            WHERE timestamp >= ?
            GROUP BY DATE(timestamp)
            ORDER BY date
        ''', (start_date,))
        
        rows = cursor.fetchall()
        
        return [{
            'date': row['date'],
            'average_score': round(row['avg_score'], 1),
            'max_score': row['max_score']
        } for row in rows]
    
    # ==================== Emergency Methods ====================
    
    def log_emergency(self, emergency_type: str, details: str = '') -> int:
        """
        Log an emergency event.
        
        Args:
            emergency_type: Type of emergency
            details: Additional details
        
        Returns:
            ID of inserted record
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO emergencies (type, details, timestamp)
            VALUES (?, ?, ?)
        ''', (emergency_type, details, datetime.now().isoformat()))
        
        conn.commit()
        
        logger.warning(f"Emergency logged: {emergency_type}")
        return cursor.lastrowid
    
    def get_emergencies(self, days: int = 30) -> List[Dict[str, Any]]:
        """
        Get emergency history.
        
        Args:
            days: Number of days to look back
        
        Returns:
            List of emergency records
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        
        start_date = (datetime.now() - timedelta(days=days)).strftime('%Y-%m-%d')
        
        cursor.execute('''
            SELECT id, type, details, timestamp
            FROM emergencies
            WHERE timestamp >= ?
            ORDER BY timestamp DESC
        ''', (start_date,))
        
        rows = cursor.fetchall()
        
        return [{
            'id': row['id'],
            'type': row['type'],
            'details': row['details'],
            'timestamp': row['timestamp']
        } for row in rows]
    
    # ==================== Medicine Log Methods ====================
    
    def log_medicine(self, reminder_id: int, taken: bool) -> int:
        """
        Log medicine taken/missed event.
        
        Args:
            reminder_id: ID of the reminder
            taken: Whether medicine was taken
        
        Returns:
            ID of inserted record
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO medicine_logs (reminder_id, taken, timestamp)
            VALUES (?, ?, ?)
        ''', (reminder_id, 1 if taken else 0, datetime.now().isoformat()))
        
        conn.commit()
        return cursor.lastrowid
    
    def get_medicine_compliance(self, days: int = 7) -> Dict[str, Any]:
        """
        Get medicine compliance statistics.
        
        Args:
            days: Number of days to analyze
        
        Returns:
            Compliance statistics dictionary
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        
        start_date = (datetime.now() - timedelta(days=days)).strftime('%Y-%m-%d')
        
        cursor.execute('''
            SELECT taken, COUNT(*) as count
            FROM medicine_logs
            WHERE timestamp >= ?
            GROUP BY taken
        ''', (start_date,))
        
        rows = cursor.fetchall()
        
        taken = 0
        missed = 0
        
        for row in rows:
            if row['taken'] == 1:
                taken = row['count']
            else:
                missed = row['count']
        
        total = taken + missed
        compliance_rate = (taken / total * 100) if total > 0 else 100
        
        return {
            'taken': taken,
            'missed': missed,
            'total': total,
            'compliance_rate': round(compliance_rate, 1),
            'days': days
        }
    
    # ==================== Utility Methods ====================
    
    def clear_old_data(self, days_to_keep: int = 90):
        """
        Clear data older than specified days.
        
        Args:
            days_to_keep: Number of days of data to retain
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cutoff_date = (datetime.now() - timedelta(days=days_to_keep)).strftime('%Y-%m-%d')
        
        tables = ['conversations', 'emotions', 'risk_scores', 'medicine_logs']
        
        for table in tables:
            cursor.execute(f'''
                DELETE FROM {table}
                WHERE timestamp < ?
            ''', (cutoff_date,))
        
        conn.commit()
        logger.info(f"Cleared data older than {days_to_keep} days")
    
    def close(self):
        """Close database connection."""
        if hasattr(self._local, 'connection'):
            self._local.connection.close()
            del self._local.connection
            logger.info("Database connection closed")
