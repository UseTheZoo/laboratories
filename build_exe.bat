@echo off
python -m pip install -r requirements.txt
if errorlevel 1 goto :err

pyinstaller --noconfirm --onefile --name YULlogin YULlogin.py
if errorlevel 1 goto :err

pyinstaller --noconfirm --onefile --name YULwiget YULwiget.py
if errorlevel 1 goto :err

pyinstaller --noconfirm --onefile --name YULadm YULadm.py
if errorlevel 1 goto :err

echo 빌드 완료: dist 폴더에서 YULlogin.exe / YULwiget.exe / YULadm.exe 확인
exit /b 0

:err
echo 빌드 중 오류가 발생했습니다.
exit /b 1
