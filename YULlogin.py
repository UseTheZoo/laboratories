from __future__ import annotations

import subprocess
import sys
from pathlib import Path
import tkinter as tk
from tkinter import messagebox

from yul_common import create_widget_token, load_chains


APP_DIR = Path(__file__).resolve().parent


class LoginApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("YULlogin")
        self.root.geometry("380x180")
        self.root.resizable(False, False)

        frame = tk.Frame(root, padx=16, pady=16)
        frame.pack(fill="both", expand=True)

        tk.Label(frame, text="체인 코드 입력", font=("맑은 고딕", 11, "bold")).grid(row=0, column=0, sticky="w")

        self.chain_entry = tk.Entry(frame, width=28, font=("맑은 고딕", 11))
        self.chain_entry.grid(row=1, column=0, pady=(8, 14), sticky="w")
        self.chain_entry.focus_set()

        btn_frame = tk.Frame(frame)
        btn_frame.grid(row=2, column=0, sticky="w")

        tk.Button(btn_frame, text="위젯 실행", width=14, command=self.open_widget).pack(side="left", padx=(0, 8))
        tk.Button(btn_frame, text="관리자 메뉴", width=14, command=self.open_admin).pack(side="left")

        self.root.bind("<Return>", lambda *_: self.open_widget())

    def open_admin(self) -> None:
        adm_script = APP_DIR / "YULadm.py"
        subprocess.Popen([sys.executable, str(adm_script)], cwd=str(APP_DIR))

    def open_widget(self) -> None:
        chain_code = self.chain_entry.get().strip()
        if not chain_code:
            messagebox.showwarning("입력 필요", "체인 코드를 입력하세요.")
            return

        if chain_code not in load_chains():
            messagebox.showerror("오류", "등록되지 않은 체인 코드입니다. 관리자 메뉴에서 등록하세요.")
            return

        token = create_widget_token(chain_code)
        widget_script = APP_DIR / "YULwiget.py"
        subprocess.Popen(
            [sys.executable, str(widget_script), "--chain-code", chain_code, "--token", token],
            cwd=str(APP_DIR),
        )


def main() -> None:
    root = tk.Tk()
    LoginApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
