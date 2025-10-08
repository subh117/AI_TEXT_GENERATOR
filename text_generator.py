"""
Simple Text Generator using HuggingFace GPT-2 Pipeline
"""

from transformers import pipeline

class TextGenerator:
    """Simple text generation using HuggingFace GPT-2 pipeline."""
    
    def __init__(self, model_name: str = "gpt2"):
        """
        Initialize the text generator.
        
        Args:
            model_name (str): Name of the model to use (default: "gpt2")
        """
        try:
            self.generator = pipeline('text-generation', model=model_name)
            print(f"Successfully loaded model: {model_name}")
        except Exception as e:
            print(f"Error loading model {model_name}: {e}")
            self.generator = None
    
    def generate_text(self, prompt: str, max_length: int = 100):
        """
        Generate text based on a prompt.
        
        Args:
            prompt (str): Input text to start generation from
            max_length (int): Maximum length of generated text
            
        Returns:
            Generated text string
        """
        if not self.generator:
            return "Error: Text generator not loaded"
        
        try:
            result = self.generator(
                prompt,
                max_length=max_length,
                num_return_sequences=1,
                temperature=0.7,
                do_sample=True,
                pad_token_id=50256
            )
            
            # Extract generated text (remove the original prompt)
            generated_text = result[0]['generated_text']
            if generated_text.startswith(prompt):
                generated_text = generated_text[len(prompt):].strip()
            
            return generated_text
            
        except Exception as e:
            return f"Error generating text: {str(e)}"