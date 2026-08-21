@echo off
echo Starting Weather App Server...
echo The app will open in your default browser in a moment.
echo Do not close this window while you are using the app!
echo.
start /b cmd /c "timeout /t 2 /nobreak >nul && start http://127.0.0.1:5000"
python run.py
pause
