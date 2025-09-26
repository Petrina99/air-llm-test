#!/usr/bin/env python3
"""
Simple AI Chat Application using Llama 3.1 405B
"""

import sys
from model_manager import ModelManager


def main():
    """Simple main function - just load model and chat."""
    
    # Initialize model manager
    model_manager = ModelManager()
    
    # Load the model
    if not model_manager.load_model():
        print("Failed to load model. Exiting.")
        sys.exit(1)
    
    print("\n" + "="*50)
    print("AI Chat - Llama 3.1 405B Loaded!")
    print("Type 'quit' to exit")
    print("="*50)
    
    # Simple chat loop
    while True:
        try:
            # Get user input with Serbian prompt
            user_input = input("\nNapisi nesto AI-u konjino: ").strip()
            
            # Exit condition
            if user_input.lower() == 'quit':
                print("Aj bok majmune!")
                break
            
            # Skip empty input
            if not user_input:
                continue
            
            # Generate and display response
            print("\nAI razmislja...")
            response = model_manager.generate_response(user_input)
            print(f"\nAI: {response}")
            
        except KeyboardInterrupt:
            print("\n\nZbogom!")
            break
        except Exception as e:
            print(f"\nGreska: {e}")


if __name__ == "__main__":
    main()
