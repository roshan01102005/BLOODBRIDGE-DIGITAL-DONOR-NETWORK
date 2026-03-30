@echo off
echo Starting Blood-Bridge Django Server...

:: Change directory to the project folder
cd /d "d:\ROSHAN\PROJECT\MINE\Blood\Blood-Bank-System-main"

:: Open the browser
echo Opening browser...
start http://127.0.0.1:8000/

:: Activate the virtual environment
echo Activating virtual environment...
call venv\Scripts\activate

:: Start the Django development server
echo Starting server...
python manage.py runserver

pause
