# Chatty Easy Going Translator

A local, offline AI-powered translator with a Streamlit web interface. Supports multiple languages with automatic detection, translation styles (formal, casual, etc.), and runs entirely on your machine using LLaMA models.

---

## Features

- Automatic language detection
- Multiple translation styles (formal, casual, technical)
- Local AI model (LLaMA via llama-cpp-python) — no API keys needed
- Streamlit-based web UI
- Hardware auto-detection for optimal model configuration
- Works offline after initial model download

---

## Requirements

| Requirement | Minimum |
|---|---|
| Python | 3.10+ |
| RAM | 8 GB+ recommended |
| Disk Space | ~5 GB (model + dependencies) |
| OS | Windows, Linux |

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/georgevpopa/Chatty-Easy-Going-Translator.git
cd Chatty-Easy-Going-Translator
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

> Note: `llama-cpp-python` is installed from a custom index for CPU support.

### 3. Run the application

**Windows:**
```cmd
run_windows.bat
```

**Linux:**
```bash
chmod +x run_linux.sh
./run_linux.sh
```

**Manual:**
```bash
streamlit run chatty_launcher.py
```

---

## Usage

1. Launch the app — it opens in your browser
2. Select source language (or leave on "Auto-detect")
3. Select target language
4. Type or paste your text
5. Choose translation style
6. Click translate

---

## Project Structure

```
Chatty-Easy-Going-Translator/
├── chatty_launcher.py     # Main Streamlit app
├── core/
│   ├── hardware_check.py  # System specs detection
│   ├── model_manager.py   # Model download & management
│   └── translator_core.py # Translation engine (LLaMA)
├── requirements.txt       # Python dependencies
├── run_windows.bat        # Windows launcher
├── run_linux.sh           # Linux launcher
├── run_debug.bat          # Debug mode launcher
└── stop_chatty.bat        # Stop the app (Windows)
```

---

## Tech Stack

- **UI**: Streamlit
- **AI Engine**: llama-cpp-python (LLaMA models)
- **Hardware Detection**: psutil
- **Model Hub**: Hugging Face Hub

---

## License

MIT License

---

## Star History

[![Star History Chart](https://api.star-history.com/svg?repos=georgevpopa/Chatty-Easy-Going-Translator&type=Date)](https://star-history.com/#georgevpopa/Chatty-Easy-Going-Translator&Date)
