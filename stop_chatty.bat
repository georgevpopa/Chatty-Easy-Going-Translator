@echo off
taskkill /F /IM python.exe /T >nul 2>&1
taskkill /F /IM pythonw.exe /T >nul 2>&1
echo [Chatty] Aplicatia a fost oprita.
timeout /t 2