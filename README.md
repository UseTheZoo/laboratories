# YUL 체인점 위젯 프로그램 (오프라인 데모)

요청하신 구조로 3개 실행 파일 기반 프로그램 소스를 구성했습니다.

- `YULlogin.exe`: 체인코드 입력 + 관리자 메뉴 버튼
- `YULwiget.exe`: 체인점 정보를 보여주는 위젯 창
- `YULadm.exe`: 관리자 로그인 후 체인코드/체인점명 등록

## 먼저 안내 (중요)

이 채팅에서 제가 직접 `.exe` 파일 자체를 첨부/전달해드리지는 못합니다.
대신, 아래 스크립트로 **동일한 exe를 바로 생성**할 수 있게 구성해두었습니다.

## 동작 방식

- `YULwiget`은 직접 실행 시 차단되고, **반드시 `YULlogin` 경유**로 실행되도록 토큰 검증을 넣었습니다.
- 서버 연결 없이, 로컬 JSON(`chain_data.json`)을 저장소로 사용합니다.
- 관리자 계정은 프로그램 내장값입니다.

## 관리자 계정(기본값)

- ID: `yuladmin`
- PW: `YUL@2026`

> 필요하면 `yul_common.py`의 `ADMIN_ID`, `ADMIN_PW`만 바꾸면 됩니다.

## 실행(소스)

```bash
python YULlogin.py
```

## exe 빌드 (Windows)

### 방법 1) PowerShell

```powershell
./build_exe.ps1
```

### 방법 2) CMD 더블클릭

- `build_exe.bat` 실행

빌드 후 `dist/` 안에 아래 파일이 생성됩니다.

- `YULlogin.exe`
- `YULwiget.exe`
- `YULadm.exe`
