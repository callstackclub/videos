@echo off
rem Double-click to run the tests in this folder. Nothing to install.
set "RUNNER=%~dp0..\run_tests.py"
py -3 -c "" >nul 2>nul && (py -3 "%RUNNER%" "%~dp0." & goto done)
python -c "" >nul 2>nul && (python "%RUNNER%" "%~dp0." & goto done)
echo Python 3 was not found. Get it from https://www.python.org/downloads/
:done
set "RC=%ERRORLEVEL%"
pause
exit /b %RC%
