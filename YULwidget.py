from __future__ import annotations

import argparse
import tkinter as tk
from tkinter import messagebox

from yul_common import resolve_store, verify_widget_token


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--chain-code", required=True)
    parser.add_argument("--token", required=True)
    return parser.parse_args()


class WidgetWindow:
    def __init__(self, root: tk.Tk, chain_code: str) -> None:
        self.root = root
        self.root.title("체인관리YUL")
        self.root.geometry("760x340")
        self.root.configure(bg="#53a1e8")

        panel = tk.Frame(root, bg="#b6f300", bd=0, highlightthickness=0)
        panel.place(relx=0.5, rely=0.5, anchor="center", width=730, height=300)

        tk.Label(
            panel,
            text="체인관리YUL",
            font=("맑은 고딕", 30, "bold"),
            bg="#b6f300",
            fg="black",
        ).place(x=30, y=25)

        close_btn = tk.Button(
            panel,
            text="X",
            font=("맑은 고딕", 26, "bold"),
            bg="#b6f300",
            relief="flat",
            activebackground="#b6f300",
            command=self.root.destroy,
            cursor="hand2",
        )
        close_btn.place(x=670, y=18, width=40, height=44)

        store_name, owner = resolve_store(chain_code)

        tk.Label(
            panel,
            text=f"체인점명 : {store_name} (점주 {owner})",
            font=("맑은 고딕", 34, "bold"),
            bg="#b6f300",
            fg="black",
        ).place(x=55, y=118)

        tk.Label(
            panel,
            text=f"체인코드 : {chain_code}",
            font=("맑은 고딕", 34, "bold"),
            bg="#b6f300",
            fg="black",
        ).place(x=55, y=192)


def main() -> None:
    args = parse_args()

    if not verify_widget_token(args.chain_code, args.token):
        root = tk.Tk()
        root.withdraw()
        messagebox.showerror("실행 차단", "YULlogin.exe를 통해서만 YULwiget.exe를 실행할 수 있습니다.")
        root.destroy()
        return

    root = tk.Tk()
    WidgetWindow(root, args.chain_code)
    root.mainloop()


if __name__ == "__main__":
    main()
