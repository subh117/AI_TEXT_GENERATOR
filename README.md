# 🤖 Simple AI Text Generator

A simple Streamlit web application for **text generation** and **sentiment analysis** using HuggingFace transformers.

## ✨ Features

- **📝 Text Generation**: Generate text using GPT-2 model
- **💭 Sentiment Analysis**: Analyze text sentiment using HuggingFace pipeline
- **🌐 Web Interface**: Easy-to-use Streamlit interface
- **⚡ Fast Setup**: Minimal dependencies and quick installation

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Internet connection (for model downloads)

### Installation

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the application**
   ```bash
   streamlit run app.py
   ```

3. **Open your browser**
   The app will automatically open at `http://localhost:8501`

## 📋 Dependencies

```
streamlit>=1.28.0
transformers>=4.35.0
torch>=2.1.0
```

## 🔧 Usage

### Text Generation
1. Go to the "📝 Text Generation" tab
2. Enter your prompt (e.g., "Once upon a time...")
3. Adjust the max length slider
4. Click "Generate Text"

### Sentiment Analysis
1. Go to the "💭 Sentiment Analysis" tab
2. Enter text to analyze
3. Click "Analyze Sentiment"
4. View results with confidence scores

## 🏗️ Project Structure

```
ai_text_generator/
├── app.py                 # Main Streamlit application
├── text_generator.py      # Simple GPT-2 text generation
├── sentiment_analyzer.py  # HuggingFace sentiment analysis
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## 💻 Code Examples

### Text Generation
```python
from text_generator import TextGenerator

generator = TextGenerator()
result = generator.generate_text("Hello world", max_length=50)
print(result)
```

### Sentiment Analysis
```python
from sentiment_analyzer import SentimentAnalyzer

analyzer = SentimentAnalyzer()
result = analyzer.analyze_sentiment("I love this!")
print(result)  # {'label': 'POSITIVE', 'score': 0.99, 'confidence': '99%'}
```

## 🔍 Troubleshooting

**Import Errors**: Make sure to install all dependencies:
```bash
pip install -r requirements.txt
```

**Model Loading**: First run may take time to download models. Ensure stable internet connection.

**Memory Issues**: Close other applications if you encounter memory problems.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📝 License

MIT License - feel free to use and modify!

---

**Simple, Fast, and Effective** | Built with Streamlit & HuggingFace