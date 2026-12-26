@echo off
title Suchi2Sheet — Voter OCR Tool
cd /d "%~dp0"
echo.
echo ==========================================
echo   Suchi2Sheet — Starting...
echo ==========================================
echo.
start "" streamlit run app.py
timeout /t 6 /nobreak
start http://localhost:8501