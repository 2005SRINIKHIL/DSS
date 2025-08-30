"""
MongoDB Database Connection and Operations for Spam Detector Analytics
Connects to local MongoDB Compass instance
"""

from pymongo import MongoClient
from datetime import datetime, timedelta
import json
from bson import ObjectId
import logging

class SpamDetectorDB:
    def __init__(self, connection_string="mongodb://localhost:27017/", db_name="spam_detector_analytics"):
        """
        Initialize MongoDB connection
        """
        try:
            self.client = MongoClient(connection_string)
            self.db = self.client[db_name]
            
            # Collections
            self.predictions = self.db.predictions
            self.user_sessions = self.db.user_sessions
            self.model_performance = self.db.model_performance
            self.text_analytics = self.db.text_analytics
            
            # Test connection
            self.client.admin.command('ping')
            print("✅ Connected to MongoDB successfully!")
            
            # Create indexes for better performance
            self._create_indexes()
            
        except Exception as e:
            print(f"❌ MongoDB connection error: {e}")
            self.client = None
            self.db = None
    
    def _create_indexes(self):
        """Create database indexes for better performance"""
        try:
            # Index on timestamp for time-based queries
            self.predictions.create_index("timestamp")
            self.user_sessions.create_index("timestamp")
            
            # Index on prediction results
            self.predictions.create_index("prediction")
            self.predictions.create_index("confidence")
            
            print("✅ Database indexes created")
        except Exception as e:
            print(f"⚠️ Index creation warning: {e}")
    
    def is_connected(self):
        """Check if database is connected"""
        return self.client is not None
    
    def store_prediction(self, message, prediction, confidence, probabilities, user_ip=None):
        """
        Store a spam prediction result in the database
        """
        if not self.is_connected():
            return False
        
        try:
            prediction_doc = {
                "timestamp": datetime.utcnow(),
                "message": message,
                "message_length": len(message),
                "word_count": len(message.split()),
                "prediction": prediction,  # 'Spam' or 'Ham'
                "confidence": confidence,
                "probabilities": probabilities,
                "user_ip": user_ip,
                "processed": True
            }
            
            result = self.predictions.insert_one(prediction_doc)
            print(f"✅ Prediction stored with ID: {result.inserted_id}")
            return True
            
        except Exception as e:
            print(f"❌ Error storing prediction: {e}")
            return False
    
    def store_user_session(self, session_data):
        """Store user session information"""
        if not self.is_connected():
            return False
        
        try:
            session_doc = {
                "timestamp": datetime.utcnow(),
                "session_id": session_data.get("session_id"),
                "user_ip": session_data.get("user_ip"),
                "user_agent": session_data.get("user_agent"),
                "page_visited": session_data.get("page_visited", "/"),
                "duration": session_data.get("duration", 0)
            }
            
            result = self.user_sessions.insert_one(session_doc)
            return True
            
        except Exception as e:
            print(f"❌ Error storing session: {e}")
            return False
    
    def get_prediction_stats(self, days=30):
        """Get prediction statistics for the last N days"""
        if not self.is_connected():
            return {}
        
        try:
            start_date = datetime.utcnow() - timedelta(days=days)
            
            # Total predictions
            total_predictions = self.predictions.count_documents({
                "timestamp": {"$gte": start_date}
            })
            
            # Spam vs Ham counts
            spam_count = self.predictions.count_documents({
                "timestamp": {"$gte": start_date},
                "prediction": "Spam"
            })
            
            ham_count = self.predictions.count_documents({
                "timestamp": {"$gte": start_date},
                "prediction": "Ham"
            })
            
            # Average confidence
            confidence_pipeline = [
                {"$match": {"timestamp": {"$gte": start_date}}},
                {"$group": {"_id": None, "avg_confidence": {"$avg": "$confidence"}}}
            ]
            
            confidence_result = list(self.predictions.aggregate(confidence_pipeline))
            avg_confidence = confidence_result[0]["avg_confidence"] if confidence_result else 0
            
            # High confidence predictions (>80%)
            high_confidence = self.predictions.count_documents({
                "timestamp": {"$gte": start_date},
                "confidence": {"$gte": 80}
            })
            
            return {
                "total_predictions": total_predictions,
                "spam_count": spam_count,
                "ham_count": ham_count,
                "spam_percentage": round((spam_count / total_predictions * 100) if total_predictions > 0 else 0, 2),
                "ham_percentage": round((ham_count / total_predictions * 100) if total_predictions > 0 else 0, 2),
                "average_confidence": round(avg_confidence, 2),
                "high_confidence_count": high_confidence,
                "high_confidence_percentage": round((high_confidence / total_predictions * 100) if total_predictions > 0 else 0, 2)
            }
            
        except Exception as e:
            print(f"❌ Error getting prediction stats: {e}")
            return {}
    
    def get_daily_predictions(self, days=7):
        """Get daily prediction counts for chart data"""
        if not self.is_connected():
            return [], []
        
        try:
            start_date = datetime.utcnow() - timedelta(days=days)
            
            pipeline = [
                {"$match": {"timestamp": {"$gte": start_date}}},
                {
                    "$group": {
                        "_id": {
                            "year": {"$year": "$timestamp"},
                            "month": {"$month": "$timestamp"},
                            "day": {"$dayOfMonth": "$timestamp"},
                            "prediction": "$prediction"
                        },
                        "count": {"$sum": 1}
                    }
                },
                {"$sort": {"_id.year": 1, "_id.month": 1, "_id.day": 1}}
            ]
            
            results = list(self.predictions.aggregate(pipeline))
            
            # Process results into chart-friendly format
            dates = []
            spam_counts = []
            ham_counts = []
            
            # Create date range
            current_date = start_date.date()
            end_date = datetime.utcnow().date()
            
            while current_date <= end_date:
                dates.append(current_date.strftime("%Y-%m-%d"))
                
                # Find counts for this date
                spam_count = 0
                ham_count = 0
                
                for result in results:
                    result_date = f"{result['_id']['year']}-{result['_id']['month']:02d}-{result['_id']['day']:02d}"
                    if result_date == current_date.strftime("%Y-%m-%d"):
                        if result['_id']['prediction'] == 'Spam':
                            spam_count = result['count']
                        elif result['_id']['prediction'] == 'Ham':
                            ham_count = result['count']
                
                spam_counts.append(spam_count)
                ham_counts.append(ham_count)
                
                current_date += timedelta(days=1)
            
            return {
                "dates": dates,
                "spam_counts": spam_counts,
                "ham_counts": ham_counts
            }
            
        except Exception as e:
            print(f"❌ Error getting daily predictions: {e}")
            return {"dates": [], "spam_counts": [], "ham_counts": []}
    
    def get_confidence_distribution(self):
        """Get confidence score distribution"""
        if not self.is_connected():
            return {}
        
        try:
            pipeline = [
                {
                    "$bucket": {
                        "groupBy": "$confidence",
                        "boundaries": [0, 50, 60, 70, 80, 90, 100],
                        "default": "Other",
                        "output": {
                            "count": {"$sum": 1},
                            "predictions": {"$push": "$prediction"}
                        }
                    }
                }
            ]
            
            results = list(self.predictions.aggregate(pipeline))
            
            confidence_ranges = []
            counts = []
            
            for result in results:
                if result["_id"] != "Other":
                    confidence_ranges.append(f"{result['_id']}-{result['_id']+10}%")
                    counts.append(result["count"])
            
            return {
                "confidence_ranges": confidence_ranges,
                "counts": counts
            }
            
        except Exception as e:
            print(f"❌ Error getting confidence distribution: {e}")
            return {"confidence_ranges": [], "counts": []}
    
    def get_text_analytics(self):
        """Get text analytics from stored messages"""
        if not self.is_connected():
            return {}
        
        try:
            # Average message length by type
            pipeline = [
                {
                    "$group": {
                        "_id": "$prediction",
                        "avg_length": {"$avg": "$message_length"},
                        "avg_words": {"$avg": "$word_count"},
                        "count": {"$sum": 1}
                    }
                }
            ]
            
            results = list(self.predictions.aggregate(pipeline))
            
            analytics = {}
            for result in results:
                analytics[result["_id"].lower()] = {
                    "avg_length": round(result["avg_length"], 2),
                    "avg_words": round(result["avg_words"], 2),
                    "count": result["count"]
                }
            
            return analytics
            
        except Exception as e:
            print(f"❌ Error getting text analytics: {e}")
            return {}
    
    def get_recent_predictions(self, limit=10):
        """Get recent predictions for display"""
        if not self.is_connected():
            return []
        
        try:
            results = self.predictions.find().sort("timestamp", -1).limit(limit)
            
            predictions = []
            for result in results:
                predictions.append({
                    "timestamp": result["timestamp"].strftime("%Y-%m-%d %H:%M:%S"),
                    "message": result["message"][:100] + "..." if len(result["message"]) > 100 else result["message"],
                    "prediction": result["prediction"],
                    "confidence": result["confidence"]
                })
            
            return predictions
            
        except Exception as e:
            print(f"❌ Error getting recent predictions: {e}")
            return []
    
    def clear_old_data(self, days=90):
        """Clear data older than specified days"""
        if not self.is_connected():
            return False
        
        try:
            cutoff_date = datetime.utcnow() - timedelta(days=days)
            
            result1 = self.predictions.delete_many({"timestamp": {"$lt": cutoff_date}})
            result2 = self.user_sessions.delete_many({"timestamp": {"$lt": cutoff_date}})
            
            print(f"✅ Cleaned up {result1.deleted_count} predictions and {result2.deleted_count} sessions")
            return True
            
        except Exception as e:
            print(f"❌ Error cleaning up data: {e}")
            return False

# Global database instance
db = SpamDetectorDB()
