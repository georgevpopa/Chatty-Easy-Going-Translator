@echo off
TITLE Chatty v2.0 - Forensic Mode
cd /d "%~dp0"

echo [1/3] Verificare instalare module...
".\python_bin\python.exe" -m pip list | findstr "streamlit llama-cpp-python"
if %ERRORLEVEL% NEQ 0 (
    echo [!] Modulele nu sunt instalate corect. Reincerc instalarea...
    ".\python_bin\python.exe" -m pip install -r requirements.txt --prefer-binary
)

echo [2/3] Verificare structura "core"...
if not exist "core\__init__.py" (
    echo [!] Creez __init__.py pentru ca Python sa vada folderul core...
    echo. > core\__init__.py
)

echo [3/3] Lansare Streamlit (Vizibil)...
".\python_bin\python.exe" -m streamlit run chatty_launcher.py --server.port 8501

pause