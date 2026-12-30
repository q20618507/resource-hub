@echo off
cd /d %~dp0
.venv\Scripts\python.exe run_local.py migrate
.venv\Scripts\python.exe run_local.py ensure_admin
.venv\Scripts\python.exe run_local.py runserver 0.0.0.0:8082
