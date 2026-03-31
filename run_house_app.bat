@echo off
cd /d "%~dp0"

echo ==============================
echo Installing required packages...
echo ==============================

py -m pip install --upgrade pip
py -m pip install streamlit pandas scikit-learn joblib

echo ==============================
echo Starting Housing App...
echo ==============================

py -m streamlit run app/house_app.py

pause