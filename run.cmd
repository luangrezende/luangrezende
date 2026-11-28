@echo off
rem Rebuilds the generated README sections locally (same script the GitHub Action runs).
cd /d "%~dp0"
for /f "delims=" %%t in ('gh auth token') do set "GITHUB_TOKEN=%%t"
python scripts\update_readme.py
set "GITHUB_TOKEN="
start "" README.md
