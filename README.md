# LLM Command Line Chat Application

A simple command line application that uses AirLLM to interact with language models.

## Usage

### Activate the virtual environment first:
```bash
# Windows PowerShell
.\venv312\Scripts\Activate.ps1

# Or Windows Command Prompt
.\venv312\Scripts\activate.bat
```

### Run the application:

#### Interactive Mode (Chat):
```bash
python main.py --model "microsoft/DialoGPT-medium" --interactive
```

#### Single Query Mode:
```bash
python main.py --model "microsoft/DialoGPT-medium" --query "What is artificial intelligence?"
```

#### With custom settings:
```bash
python main.py --model "gpt2" --max-length 256 --interactive
```

## Command Line Arguments

- `--model, -m`: Model path or HuggingFace model name (default: microsoft/DialoGPT-medium)
- `--query, -q`: Single query to process (if not provided, runs in interactive mode)
- `--interactive, -i`: Force interactive mode even if query is provided
- `--max-length`: Maximum length for generated responses (default: 512)

## Interactive Mode Commands

- Type your message and press Enter to chat
- `quit` or `exit`: End the conversation
- `clear`: Clear the screen

## Examples

1. **Quick single question:**
   ```bash
   python main.py -q "Explain machine learning in simple terms"
   ```

2. **Interactive chat with a specific model:**
   ```bash
   python main.py -m "gpt2" -i
   ```

3. **Longer responses:**
   ```bash
   python main.py --max-length 1024 --interactive
   ```

## Notes

- The first time you run with a new model, it will download from HuggingFace
- Model loading may take some time depending on the model size
- Use Ctrl+C to interrupt during interactive mode