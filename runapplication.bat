@echo off
echo Starting backend...
call env\Scripts\activate
start "PostGuard backend" cmd /k python main.py
echo Starting frontend...
cd frontend
npm start
