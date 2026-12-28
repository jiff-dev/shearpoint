@echo off
cd /d "%~dp0"
echo Putting the game together...
copy /b Shearpoint.zip.001+Shearpoint.zip.002+Shearpoint.zip.003+Shearpoint.zip.004+Shearpoint.zip.005+Shearpoint.zip.006 Shearpoint.zip > nul
certutil -hashfile Shearpoint.zip SHA256 | findstr /i "6c6bcb51fff76df13b1cd25284242c18df1802904835388d3acfc184f9d62d22" > nul
if errorlevel 1 (
  echo The download is not complete. Please download it again.
  pause
  exit /b 1
)
echo Unpacking, this takes a moment...
tar -xf Shearpoint.zip
if not exist "Shearpoint\Shearpoint.exe" (
  echo Unpacking did not work. Unzip Shearpoint.zip by hand.
  pause
  exit /b 1
)
del Shearpoint.zip
echo Done. Starting the game.
if exist "Shearpoint Launcher.exe" copy /y "Shearpoint Launcher.exe" "Shearpoint\" > nul
if exist "Shearpoint\Shearpoint Launcher.exe" (
  start "" "Shearpoint\Shearpoint Launcher.exe"
) else (
  start "" "Shearpoint\Shearpoint.exe"
)
