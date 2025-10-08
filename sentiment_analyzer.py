"""
Simple Sentiment Analysis Module using HuggingFace Transformers
"""

from transformers import pipeline

class SentimentAnalyzer:
    """Simple sentiment analysis using HuggingFace pipeline."""
    
    def __init__(self):
        """Initialize the sentiment analyzer."""
        try:
            self.analyzer = pipeline("sentiment-analysis")
        except Exception as e:
            print(f"Error loading sentiment model: {e}")
            self.analyzer = None
    
    def analyze_sentiment(self, text: str):
        """
        Analyze sentiment of the given text.
        
        Args:
            text (str): Input text to analyze
            
        Returns:
            Dict containing sentiment results
        """
        if not self.analyzer:
            return {"error": "Sentiment analyzer not loaded"}
        
        try:
            result = self.analyzer(text)[0]
            return {
                "label": result["label"],
                "score": result["score"],
                "confidence": f"{result['score']:.2%}"
            }
        except Exception as e:
            return {"error": f"Error analyzing sentiment: {str(e)}"}

