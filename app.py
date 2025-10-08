"""
Simple AI Text Generator Streamlit App

A Streamlit web application for text generation and sentiment analysis.
"""

import streamlit as st
from text_generator import TextGenerator
from sentiment_analyzer import SentimentAnalyzer

# Initialize components
@st.cache_resource
def load_models():
    """Load AI models with caching"""
    text_gen = TextGenerator()
    sentiment_analyzer = SentimentAnalyzer()
    return text_gen, sentiment_analyzer

# Page config
st.set_page_config(
    page_title="AI Text Generator",
    page_icon="🤖",
    layout="wide"
)

def main():
    """Main Streamlit app"""
    st.title("🤖 AI Text Generator")
    st.markdown("Generate creative text and analyze sentiment using AI")
    
    # Load models
    text_gen, sentiment_analyzer = load_models()
    
    # Create tabs
    tab1, tab2 = st.tabs(["📝 Text Generation", "💭 Sentiment Analysis"])
    
    with tab1:
        st.header("Text Generation")
        
        # Input for text generation
        prompt = st.text_area(
            "Enter your prompt:",
            placeholder="Once upon a time...",
            height=100
        )
        
        col1, col2 = st.columns(2)
        with col1:
            max_length = st.slider("Max Length", 10, 300, 100)
        with col2:
            generate_btn = st.button("Generate Text", type="primary")
        
        if generate_btn and prompt:
            with st.spinner("Generating text..."):
                result = text_gen.generate_text(prompt, max_length)
                
            st.subheader("Generated Text:")
            st.write(result)
        
        elif generate_btn and not prompt:
            st.warning("Please enter a prompt first!")
    
    with tab2:
        st.header("Sentiment Analysis")
        
        # Input for sentiment analysis
        text_to_analyze = st.text_area(
            "Enter text to analyze:",
            placeholder="I love this new AI tool!",
            height=100
        )
        
        analyze_btn = st.button("Analyze Sentiment", type="primary")
        
        if analyze_btn and text_to_analyze:
            with st.spinner("Analyzing sentiment..."):
                result = sentiment_analyzer.analyze_sentiment(text_to_analyze)
            
            st.subheader("Sentiment Analysis Results:")
            
            if "error" in result:
                st.error(result["error"])
            else:
                # Display results
                col1, col2 = st.columns(2)
                with col1:
                    st.metric("Sentiment", result["label"])
                with col2:
                    st.metric("Confidence", result["confidence"])
                
                # Color-coded sentiment
                if result["label"] == "POSITIVE":
                    st.success(f"😊 Positive sentiment detected!")
                elif result["label"] == "NEGATIVE":
                    st.error(f"😞 Negative sentiment detected!")
                else:
                    st.info(f"😐 Neutral sentiment detected!")
        
        elif analyze_btn and not text_to_analyze:
            st.warning("Please enter text to analyze first!")

if __name__ == "__main__":
    main()