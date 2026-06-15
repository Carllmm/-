@echo off
REM Start Django dev server with --nostatic so that our own /static/ URL pattern
REM handles static asset requests (otherwise Django's StaticFilesHandler intercepts).
cd /d "C:\Users\Administrator\Documents\产品官网"
".venv\Scripts\python.exe" manage.py runserver 127.0.0.1:8000 --noreload --nostatic
