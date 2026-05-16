#!/bin/bash
VENV_DIR=".venv"

if [ ! -d "$VENV_DIR" ]; then
    echo "[Chatty] Creez mediul virtual..."
    python3 -m venv $VENV_DIR
    echo "[Chatty] Instalez dependintele..."
    $VENV_DIR/bin/pip install --upgrade pip
    $VENV_DIR/bin/pip install -r requirements.txt
fi

echo "[Chatty] Pornesc aplicatia..."
$VENV_DIR/bin/streamlit run chatty_launcher.py