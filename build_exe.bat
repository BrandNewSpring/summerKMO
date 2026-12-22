@echo off
chcp 65001 >nul
echo ====================================================
echo  2027 중등 KMO 스케줄러 Windows 단독 실행파일(.exe) 빌드
echo ====================================================
python --version >nul 2>&1
if errorlevel 1 (
    echo [오류] Python이 설치되어 있지 않거나 PATH에 등록되지 않았습니다.
    pause
    exit /b 1
)

python -m pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo PyInstaller 설치 중...
    python -m pip install pyinstaller
)

echo .exe 빌드 시작...
python -m PyInstaller --noconfirm --onefile --windowed --name "KMO_2027_스케줄러" kmo_2027_scheduler.py

if exist "dist\KMO_2027_스케줄러.exe" (
    echo.
    echo [성공] dist\KMO_2027_스케줄러.exe 파일이 생성되었습니다.
    echo 이 exe 파일 하나만 원하는 폴더로 복사해서 바로 실행하면 됩니다.
) else (
    echo [실패] 빌드 중 오류가 발생했습니다.
)
pause
