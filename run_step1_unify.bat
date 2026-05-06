@echo off
setlocal
cd /d "%~dp0"

set "PYTHON_EXE=C:\Users\Klai\AppData\Local\Programs\Python\Python311\python.exe"

echo Installing required packages...
"%PYTHON_EXE%" -m pip install -r requirements.txt
if errorlevel 1 (
  echo.
  echo Failed to install requirements.
  exit /b 1
)

echo.
echo Running Step 1: unify datasets...
"%PYTHON_EXE%" scripts\unify_datasets.py
if errorlevel 1 (
  echo.
  echo Step 1 failed.
  exit /b 1
)

echo.
echo Step 1 completed.
echo Output: data\processed\unified_problems.jsonl
