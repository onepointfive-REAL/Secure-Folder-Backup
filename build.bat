@echo off
echo Builder v1.2
echo.
where python >nul 2>&1
if errorlevel 1 (
    echo Python is not installed or not in PATH!
    pause
    goto end
) else (
    echo Python found!
)
echo.
echo Checking for pyinstaller...
py -m pip show pyinstaller >nul 2>&1 || pip install pyinstaller
echo Checking for cryptography...
py -m pip show cryptography >nul 2>&1 || pip install cryptography
echo.
echo Building encrypt...
echo.
py -m PyInstaller --onefile --console --clean --noconfirm --name encrypt encrypt.py
echo Building decrypt...
echo.
py -m PyInstaller --onefile --console --clean --noconfirm --name decrypt decrypt.py
echo Building GUI...
echo.
py -m PyInstaller --onedir --windowed --clean --noconfirm --icon=icon.ico --add-data "icon.ico;." --add-data "dist\encrypt.exe;." --add-data "dist\decrypt.exe;." --add-data "encrypt.py;." --add-data "decrypt.py;." gui.py
echo.
echo Cleaning temporary build files...
rmdir /s /q build
del /q *.spec
echo.
echo Result is in %cd%\dist\gui\
echo.
:end
pause
