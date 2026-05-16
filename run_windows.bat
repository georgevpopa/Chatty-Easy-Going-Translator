@echo off
TITLE Chatty - Easy Going Translator
cd /d "%~dp0"
SET PY_EXE=".\python_bin\python.exe"

echo [Chatty] Verific si pornesc...
%PY_EXE% -m pip install -r requirements.txt --prefer-binary >nul 2>&1

:: Pornim aplicatia si fortam deschiderea browser-ului
%PY_EXE% -m streamlit run chatty_launcher.py --server.headless false
pause