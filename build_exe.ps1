python -m pip install -r requirements.txt

pyinstaller --noconfirm --onefile --name YULlogin YULlogin.py
pyinstaller --noconfirm --onefile --name YULwiget YULwiget.py
pyinstaller --noconfirm --onefile --name YULadm YULadm.py

Write-Host "빌드 완료: dist 폴더에서 YULlogin.exe / YULwiget.exe / YULadm.exe 확인"
