@echo off
set DS2_WIDE_BAT=1
where py >nul 2>nul
if %ERRORLEVEL%==0 (
  py -3 "%~dp0ds2_wide.py" %*
) else (
  python "%~dp0ds2_wide.py" %*
)
pause
