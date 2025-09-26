"""
Model Manager for AirLLM - Simple Llama 3.1 405B Model Interface
"""

from airllm import AutoModel


class ModelManager:
    def __init__(self):
        """Initialize the model manager with specific Llama 3.1 model."""
        self.MAX_LENGTH = 128
        self.model = None
        self.model_name = "unsloth/Meta-Llama-3.1-405B-Instruct-bnb-4bit"
        
    def load_model(self):
        """Load the Llama 3.1 405B model."""
        try:
            print("Loading Llama 3.1 405B model...")
            print("This may take several minutes...")
            
            self.model = AutoModel.from_pretrained(self.model_name)
            
            print("Model loaded successfully!")
            return True
            
        except Exception as e:
            print(f"Error loading model: {e}")
            return False
    
    def generate_response(self, user_input: str) -> str:
        """
        Generate response from the model.
        
        Args:
            user_input: User's input text
            
        Returns:
            Generated response
        """
        if not self.model:
            return "Model not loaded!"
        
        try:
            # Tokenize input
            input_tokens = self.model.tokenizer(
                [user_input],
                return_tensors="pt", 
                return_attention_mask=False, 
                truncation=True, 
                max_length=self.MAX_LENGTH, 
                padding=False
            )
            
            # Generate response
            generation_output = self.model.generate(
                input_tokens['input_ids'].cuda(), 
                max_new_tokens=50,  # Increased for better responses
                use_cache=True,
                return_dict_in_generate=True
            )
            
            # Decode output
            output = self.model.tokenizer.decode(generation_output.sequences[0])
            
            # Clean up the output (remove the input part)
            if user_input in output:
                response = output.replace(user_input, "").strip()
            else:
                response = output.strip()
                
            return response
            
        except Exception as e:
            return f"Error generating response: {e}"