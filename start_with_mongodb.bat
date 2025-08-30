@echo off
echo Starting MongoDB and Flask App with Real Analytics...
echo.

echo Installing required packages...
pip install pymongo

echo.
echo Make sure MongoDB is running on localhost:27017
echo If you're using MongoDB Compass, it should start automatically
echo.

cd /d "F:\College\Subject Projects\DSS\AICTE\flask_spam_detector"
echo Starting Flask application...
python simple_app.py

pause
