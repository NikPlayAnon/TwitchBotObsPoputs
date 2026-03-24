@echo off

setlocal

rem Resolve base folder (folder where this .bat sits)
set "BASE=%~dp0"

rem First window: ./web
pushd "%BASE%web" || (
  echo Failed to change directory to "%BASE%web"
  pause
  exit /b 1
)
start "WebWindow" cmd /k "cd /d \"%CD%\" & python -m http.server 80 & pause"
cmd /c "timeout /t 3 /nobreak >nul & start "" "http://localhost" & timeout /t 3 /nobreak >nul"
popd

rem Second window: ./bot
pushd "%BASE%bot" || (
  echo Failed to change directory to "%BASE%bot"
  pause
  exit /b 1
)
start "botWindow" cmd /k "cd /d \"%CD%\" & python .\listenerPythonServer.py & pause"
popd

rem Third window: ./DIYStreamlabs
pushd "%BASE%DIYStreamlabs" || (
  echo Failed to change directory to "%BASE%DIYStreamlabs"
  pause
  exit /b 1
)
start "DIYStreamlabsWindow" cmd /k "cd /d \"%CD%\" & python -m uvicorn main:app --reload & pause"
popd

endlocal