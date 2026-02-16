from __future__ import annotations

import hashlib
import hmac
import json
import time
from pathlib import Path
from typing import Dict, Tuple

APP_DIR = Path(__file__).resolve().parent
DATA_FILE = APP_DIR / "chain_data.json"

# 오프라인 데모용 내장 관리자 계정
ADMIN_ID = "yuladmin"
ADMIN_PW = "YUL@2026"

# login -> widget 흐름 검증용 시크릿
WIDGET_SECRET = "yul-widget-offline-secret"


def ensure_data_file() -> None:
    if DATA_FILE.exists():
        return
    default = {
        "chains": {
            "mirae3": {
                "name": "미래3점",
                "owner": "김승환",
            }
        }
    }
    DATA_FILE.write_text(json.dumps(default, ensure_ascii=False, indent=2), encoding="utf-8")


def load_chains() -> Dict[str, Dict[str, str]]:
    ensure_data_file()
    raw = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    return raw.get("chains", {})


def save_chains(chains: Dict[str, Dict[str, str]]) -> None:
    data = {"chains": chains}
    DATA_FILE.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def authenticate_admin(user_id: str, password: str) -> bool:
    return user_id == ADMIN_ID and password == ADMIN_PW


def create_widget_token(chain_code: str) -> str:
    ts = int(time.time())
    payload = f"{chain_code}:{ts}"
    digest = hmac.new(WIDGET_SECRET.encode(), payload.encode(), hashlib.sha256).hexdigest()
    return f"{ts}:{digest}"


def verify_widget_token(chain_code: str, token: str, max_age_sec: int = 60) -> bool:
    try:
        ts_s, digest = token.split(":", 1)
        ts = int(ts_s)
    except ValueError:
        return False

    if int(time.time()) - ts > max_age_sec:
        return False

    expected_payload = f"{chain_code}:{ts}"
    expected = hmac.new(WIDGET_SECRET.encode(), expected_payload.encode(), hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, digest)


def resolve_store(chain_code: str) -> Tuple[str, str]:
    chains = load_chains()
    info = chains.get(chain_code)
    if not info:
        return "미등록 체인점", "담당자 미지정"
    return info.get("name", "미등록 체인점"), info.get("owner", "담당자 미지정")
