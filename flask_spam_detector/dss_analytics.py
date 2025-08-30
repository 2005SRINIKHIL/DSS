"""
📊 DSS Analytics Module for AI Email Assistant
Advanced Data Science and Statistics Implementation
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import json
from collections import Counter, defaultdict
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from textstat import flesch_reading_ease, flesch_kincaid_grade
import re
from wordcloud import WordCloud
import base64
from io import BytesIO

class DSS_Analytics:
    """Advanced Data Science and Statistics for Email Analysis"""
    
    def __init__(self):
        self.prediction_logs = []
        self.user_interactions = []
        self.performance_metrics = defaultdict(list)
        self.email_trends = defaultdict(list)
        
    # 📈 1. PREDICTIVE ANALYTICS
    def track_prediction(self, email_text, prediction, confidence, timestamp=None):
        """Track predictions for pattern analysis"""
        if timestamp is None:
            timestamp = datetime.now()
            
        log_entry = {
            'timestamp': timestamp,
            'email_length': len(email_text),
            'word_count': len(email_text.split()),
            'prediction': prediction,
            'confidence': confidence,
            'hour': timestamp.hour,
            'day_of_week': timestamp.weekday(),
            'readability': flesch_reading_ease(email_text),
            'complexity': flesch_kincaid_grade(email_text)
        }
        self.prediction_logs.append(log_entry)
        
    def get_prediction_trends(self, days=7):
        """Analyze prediction trends over time"""
        cutoff = datetime.now() - timedelta(days=days)
        recent_logs = [log for log in self.prediction_logs if log['timestamp'] > cutoff]
        
        if not recent_logs:
            return {"error": "No data available"}
            
        df = pd.DataFrame(recent_logs)
        
        trends = {
            'spam_rate': (df['prediction'] == 'spam').mean() * 100,
            'avg_confidence': df['confidence'].mean() * 100,
            'daily_volume': df.groupby(df['timestamp'].dt.date).size().to_dict(),
            'hourly_patterns': df.groupby('hour')['prediction'].apply(lambda x: (x == 'spam').mean()).to_dict(),
            'readability_stats': {
                'avg_readability': df['readability'].mean(),
                'avg_complexity': df['complexity'].mean()
            }
        }
        return trends

    # 📊 2. STATISTICAL EMAIL ANALYSIS
    def analyze_email_statistics(self, email_text):
        """Comprehensive statistical analysis of email content"""
        words = email_text.split()
        sentences = email_text.split('.')
        
        # Basic statistics
        stats = {
            'character_count': len(email_text),
            'word_count': len(words),
            'sentence_count': len(sentences),
            'avg_word_length': np.mean([len(word) for word in words]),
            'avg_sentence_length': np.mean([len(sentence.split()) for sentence in sentences if sentence.strip()]),
            'readability_score': flesch_reading_ease(email_text),
            'grade_level': flesch_kincaid_grade(email_text),
        }
        
        # Advanced linguistic features
        stats.update({
            'exclamation_count': email_text.count('!'),
            'question_count': email_text.count('?'),
            'uppercase_ratio': sum(1 for c in email_text if c.isupper()) / len(email_text),
            'digit_ratio': sum(1 for c in email_text if c.isdigit()) / len(email_text),
            'special_char_ratio': sum(1 for c in email_text if not c.isalnum() and not c.isspace()) / len(email_text)
        })
        
        # Spam indicators
        spam_keywords = ['free', 'money', 'winner', 'urgent', 'limited', 'offer', 'click']
        stats['spam_keyword_count'] = sum(1 for word in words if word.lower() in spam_keywords)
        
        return stats

    # 🎯 3. SENTIMENT & TONE ANALYSIS
    def analyze_email_sentiment(self, email_text):
        """Advanced sentiment and tone analysis"""
        # Simple sentiment scoring (can be enhanced with VADER or TextBlob)
        positive_words = ['good', 'great', 'excellent', 'amazing', 'wonderful', 'fantastic', 'love']
        negative_words = ['bad', 'terrible', 'awful', 'hate', 'horrible', 'worst', 'annoying']
        
        words = email_text.lower().split()
        positive_score = sum(1 for word in words if word in positive_words)
        negative_score = sum(1 for word in words if word in negative_words)
        
        sentiment_score = (positive_score - negative_score) / len(words) if words else 0
        
        # Tone analysis
        formal_indicators = ['please', 'thank you', 'sincerely', 'regards', 'dear']
        informal_indicators = ['hey', 'hi', 'yeah', 'ok', 'lol', 'btw']
        
        formal_score = sum(1 for word in words if word in formal_indicators)
        informal_score = sum(1 for word in words if word in informal_indicators)
        
        return {
            'sentiment_score': sentiment_score,
            'sentiment_label': 'positive' if sentiment_score > 0 else 'negative' if sentiment_score < 0 else 'neutral',
            'formality_score': formal_score / (formal_score + informal_score + 1),
            'tone': 'formal' if formal_score > informal_score else 'informal'
        }

    # 📈 4. PERFORMANCE METRICS
    def calculate_model_performance(self, true_labels, predictions, confidences):
        """Calculate comprehensive model performance metrics"""
        metrics = {
            'accuracy': accuracy_score(true_labels, predictions),
            'precision': precision_score(true_labels, predictions, pos_label='spam', average='binary'),
            'recall': recall_score(true_labels, predictions, pos_label='spam', average='binary'),
            'f1_score': f1_score(true_labels, predictions, pos_label='spam', average='binary'),
            'avg_confidence': np.mean(confidences),
            'confidence_std': np.std(confidences)
        }
        
        # Confusion matrix data
        from sklearn.metrics import confusion_matrix
        cm = confusion_matrix(true_labels, predictions, labels=['ham', 'spam'])
        metrics['confusion_matrix'] = {
            'true_negatives': int(cm[0][0]),
            'false_positives': int(cm[0][1]),
            'false_negatives': int(cm[1][0]),
            'true_positives': int(cm[1][1])
        }
        
        return metrics

    # 📊 5. DATA VISUALIZATION
    def generate_analytics_charts(self):
        """Generate various analytical charts and graphs"""
        if not self.prediction_logs:
            return {"error": "No data for visualization"}
            
        df = pd.DataFrame(self.prediction_logs)
        charts = {}
        
        # 1. Spam vs Ham distribution
        spam_counts = df['prediction'].value_counts()
        fig_distribution = px.pie(values=spam_counts.values, names=spam_counts.index, 
                                 title="Email Classification Distribution")
        charts['distribution'] = fig_distribution.to_json()
        
        # 2. Confidence score distribution
        fig_confidence = px.histogram(df, x='confidence', nbins=20, 
                                    title="Prediction Confidence Distribution")
        charts['confidence_dist'] = fig_confidence.to_json()
        
        # 3. Hourly spam patterns
        hourly_spam = df.groupby('hour')['prediction'].apply(lambda x: (x == 'spam').mean()).reset_index()
        fig_hourly = px.line(hourly_spam, x='hour', y='prediction', 
                           title="Hourly Spam Detection Patterns")
        charts['hourly_patterns'] = fig_hourly.to_json()
        
        return charts

    # 🔍 6. ANOMALY DETECTION
    def detect_anomalies(self, email_text):
        """Detect unusual patterns in email content"""
        stats = self.analyze_email_statistics(email_text)
        anomalies = []
        
        # Check for suspicious patterns
        if stats['uppercase_ratio'] > 0.3:
            anomalies.append("Excessive uppercase text (possible spam indicator)")
            
        if stats['exclamation_count'] > 5:
            anomalies.append("Too many exclamation marks")
            
        if stats['digit_ratio'] > 0.4:
            anomalies.append("Unusually high number density")
            
        if stats['avg_word_length'] < 3:
            anomalies.append("Suspiciously short words")
            
        if stats['readability_score'] < 30:
            anomalies.append("Very low readability score")
            
        return {
            'anomaly_count': len(anomalies),
            'anomalies': anomalies,
            'risk_score': min(len(anomalies) * 20, 100)
        }

    # 📝 7. TEXT ANALYTICS
    def advanced_text_analysis(self, email_text):
        """Advanced NLP and text mining"""
        # Word frequency analysis
        words = re.findall(r'\b\w+\b', email_text.lower())
        word_freq = Counter(words)
        
        # Most common words (excluding stopwords)
        stopwords = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by'}
        meaningful_words = {word: count for word, count in word_freq.items() if word not in stopwords}
        
        # Character analysis
        char_analysis = {
            'alpha_ratio': sum(c.isalpha() for c in email_text) / len(email_text),
            'numeric_ratio': sum(c.isdigit() for c in email_text) / len(email_text),
            'space_ratio': sum(c.isspace() for c in email_text) / len(email_text),
            'punctuation_ratio': sum(not c.isalnum() and not c.isspace() for c in email_text) / len(email_text)
        }
        
        return {
            'top_words': dict(Counter(meaningful_words).most_common(10)),
            'unique_words': len(set(words)),
            'vocabulary_richness': len(set(words)) / len(words) if words else 0,
            'character_analysis': char_analysis
        }

    # 💾 8. DATA EXPORT & REPORTING
    def generate_comprehensive_report(self, email_text):
        """Generate a comprehensive DSS analysis report"""
        report = {
            'timestamp': datetime.now().isoformat(),
            'basic_statistics': self.analyze_email_statistics(email_text),
            'sentiment_analysis': self.analyze_email_sentiment(email_text),
            'anomaly_detection': self.detect_anomalies(email_text),
            'text_analytics': self.advanced_text_analysis(email_text),
            'trends': self.get_prediction_trends() if self.prediction_logs else None
        }
        return report

    # 🎯 9. MACHINE LEARNING INSIGHTS
    def get_ml_insights(self):
        """Get machine learning model insights"""
        if not self.prediction_logs:
            return {"error": "Insufficient data"}
            
        df = pd.DataFrame(self.prediction_logs)
        
        insights = {
            'feature_importance': {
                'email_length': df['email_length'].corr(df['prediction'].map({'spam': 1, 'ham': 0})),
                'word_count': df['word_count'].corr(df['prediction'].map({'spam': 1, 'ham': 0})),
                'readability': df['readability'].corr(df['prediction'].map({'spam': 1, 'ham': 0}))
            },
            'model_confidence': {
                'high_confidence_rate': (df['confidence'] > 0.8).mean(),
                'low_confidence_rate': (df['confidence'] < 0.6).mean(),
                'avg_spam_confidence': df[df['prediction'] == 'spam']['confidence'].mean(),
                'avg_ham_confidence': df[df['prediction'] == 'ham']['confidence'].mean()
            }
        }
        return insights

# Global analytics instance
dss_analytics = DSS_Analytics()
