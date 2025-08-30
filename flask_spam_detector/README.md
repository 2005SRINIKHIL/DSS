# Flask Spam Detection System

A professional, production-ready web interface for spam email detection with enhanced preprocessing, machine learning capabilities, and comprehensive security features.

## 🚀 Features

### Core Features
- **Enhanced Text Preprocessing**: Advanced cleaning, lemmatization, and feature extraction
- **Dual Analysis**: Rule-based enhanced analysis + Original ML model (if available)
- **Risk Assessment**: Detailed spam risk factor identification with severity levels
- **Modern Web UI**: Responsive, professional interface with Bootstrap 5
- **Real-time Processing**: Instant analysis with visual feedback and processing time metrics

### Security & Performance
- **Rate Limiting**: Configurable rate limiting per IP address
- **Input Validation**: Comprehensive input sanitization and validation
- **Error Handling**: Graceful error handling with detailed logging
- **Health Monitoring**: Health check endpoints for monitoring
- **Configuration Management**: Environment-based configuration

### API Features
- **RESTful API**: Clean API endpoints for integration
- **Comprehensive Documentation**: Detailed API documentation
- **JSON Responses**: Structured JSON responses with metadata
- **Processing Metrics**: Response time tracking and performance metrics

## 📁 Project Structure

```
flask_spam_detector/
├── app.py                 # Main Flask application
├── config.py             # Configuration management
├── utils.py              # Utility functions (rate limiting, validation)
├── templates/
│   └── index.html        # Main web interface
├── static/
│   ├── css/
│   │   └── style.css     # Custom styles
│   └── js/
│       └── app.js        # JavaScript functionality
├── requirements.txt      # Python dependencies
├── .env.example         # Environment variables template
├── deploy.sh            # Unix deployment script
├── deploy.bat           # Windows deployment script
├── Dockerfile           # Docker container setup
├── docker-compose.yml   # Docker Compose configuration
└── README.md            # This file
```

## 🛠️ Installation & Setup

### Method 1: Quick Setup (Recommended)

**Windows:**
```cmd
deploy.bat
```

**Linux/Mac:**
```bash
chmod +x deploy.sh
./deploy.sh
```

### Method 2: Manual Setup

1. **Create Virtual Environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   # or
   venv\Scripts\activate     # Windows
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Download NLTK Data**:
   ```bash
   python -c "import nltk; nltk.download('wordnet')"
   ```

4. **Configure Environment**:
   ```bash
   cp .env.example .env
   # Edit .env with your settings
   ```

5. **Run Application**:
   ```bash
   python app.py
   ```

### Method 3: Docker Deployment

1. **Build and Run with Docker Compose**:
   ```bash
   docker-compose up --build
   ```

2. **Or build manually**:
   ```bash
   docker build -t flask-spam-detector .
   docker run -p 5000:5000 flask-spam-detector
   ```

## ⚙️ Configuration

Create a `.env` file based on `.env.example`:

```env
DEBUG=True
HOST=0.0.0.0
PORT=5000
RATE_LIMIT_REQUESTS=100
RATE_LIMIT_WINDOW=60
MAX_EMAIL_LENGTH=10000
LOG_LEVEL=INFO
SECRET_KEY=your-secret-key-here
```

## 📊 API Endpoints

### Web Interface
- **`GET /`** - Main web interface

### Analysis
- **`POST /analyze`** - Analyze email content
  ```json
  {
    "email_text": "Your email content here..."
  }
  ```

### Monitoring
- **`GET /health`** - Health check endpoint
- **`GET /api/stats`** - API usage statistics
- **`GET /api/info`** - API documentation

### Example API Response

```json
{
  "enhanced_result": {
    "prediction": "spam",
    "confidence": 0.85,
    "spam_probability": 0.75,
    "features": {
      "spam_word_ratio": 0.12,
      "caps_ratio": 0.25,
      "url_count": 2,
      "exclamation_count": 3
    }
  },
  "original_result": {
    "prediction": "spam",
    "confidence": 0.82
  },
  "risks": {
    "High spam word density": "High",
    "Multiple URLs": "High"
  },
  "processing_time_seconds": 0.045,
  "timestamp": "2025-08-14T10:30:00"
}
```

## 🔧 Development

### Running in Development Mode
```bash
export DEBUG=True
python app.py
```

### Running Tests
```bash
# Add your test commands here
pytest tests/
```

### Code Quality
```bash
# Format code
black app.py utils.py config.py

# Check linting
flake8 app.py utils.py config.py
```

## 📈 Performance & Monitoring

### Rate Limiting
- Default: 100 requests per minute per IP
- Configurable via environment variables
- Returns 429 status code when exceeded

### Health Monitoring
```bash
curl http://localhost:5000/health
```

### Metrics
- Processing time tracking
- Request logging
- Error rate monitoring

## 🚀 Production Deployment

### Security Considerations
1. Change `SECRET_KEY` in production
2. Set `DEBUG=False`
3. Use a proper WSGI server (Gunicorn, uWSGI)
4. Configure reverse proxy (nginx)
5. Enable HTTPS
6. Set up proper logging

### Sample Production Command
```bash
gunicorn --bind 0.0.0.0:5000 --workers 4 app:app
```

## 🐛 Troubleshooting

### Common Issues

1. **Model not found**: Ensure pickle files are in the correct directory
2. **NLTK data missing**: Run `python -c "import nltk; nltk.download('wordnet')"`
3. **Rate limit exceeded**: Wait or increase rate limit in configuration
4. **Import errors**: Check virtual environment activation

### Logs
Check application logs for detailed error information:
```bash
tail -f app.log
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License.

## 👨‍💻 Author

Built by Karthikeya MV

---

## 🆕 Recent Improvements

### Version 1.0.0 Enhancements
- ✅ **Unified Architecture**: Shared `SpamDetector` class for Flask and Streamlit
- ✅ **Enhanced Security**: Rate limiting, input validation, and sanitization
- ✅ **Better Error Handling**: Comprehensive error handling and logging
- ✅ **Configuration Management**: Environment-based configuration
- ✅ **Production Ready**: Docker support, deployment scripts
- ✅ **API Documentation**: Comprehensive API endpoints and documentation
- ✅ **Performance Monitoring**: Processing time tracking and health checks

### Example API Usage

```bash
curl -X POST http://localhost:5000/analyze \
  -H "Content-Type: application/json" \
  -d '{"email_text": "CONGRATULATIONS! You won $1000000!"}'
```

## 🔧 Features & Capabilities

### Enhanced Preprocessing
- Text cleaning and normalization
- Stopword removal
- Lemmatization
- HTML/URL/email/phone number extraction
- Punctuation analysis

### Feature Extraction (20+ features)
- Character and word counts
- Capitalization ratios
- Spam word detection
- Contact information analysis
- Punctuation patterns
- Advanced text metrics

### Risk Analysis
- **Critical**: Very high spam indicators
- **High**: Strong spam signals
- **Medium**: Moderate risk factors
- **Low**: Minor spam indicators

## 🎯 Usage

1. **Load Sample Emails**: Use the quick test buttons for spam/ham samples
2. **Enter Email Content**: Paste or type email text in the textarea
3. **Analyze**: Click "Analyze Email" or use Ctrl+Enter
4. **View Results**: See detailed analysis, risk factors, and feature breakdown

## 🔗 Integration

This Flask app can be easily integrated with:
- Email clients
- Corporate mail servers
- Security systems
- Other Python applications
- Cloud platforms

## 🚦 Status Indicators

- ✅ **Enhanced Preprocessing**: Always active
- ✅ **ML Model Loaded**: Shows if original model is available
- ⚠️ **ML Model Not Found**: Falls back to enhanced rule-based analysis

## 📱 Mobile Support

The interface is fully responsive and works seamlessly on:
- Desktop computers
- Tablets
- Mobile phones

## 🔒 Security Features

- Input validation
- Error handling
- Safe HTML rendering
- CSRF protection ready

---

**Note**: This Flask application uses the enhanced preprocessing module from the parent directory and can load the original ML models if available. It provides a professional alternative to the Streamlit interface with better customization and deployment options.
