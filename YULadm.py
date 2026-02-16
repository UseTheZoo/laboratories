from __future__ import annotations

import tkinter as tk
from tkinter import messagebox

from yul_common import authenticate_admin, load_chains, save_chains


class AdminLoginWindow:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("YULadm - 관리자 로그인")
        self.root.geometry("340x190")
        self.root.resizable(False, False)

        frame = tk.Frame(root, padx=16, pady=16)
        frame.pack(fill="both", expand=True)

        tk.Label(frame, text="관리자 ID").grid(row=0, column=0, sticky="w")
        tk.Label(frame, text="비밀번호").grid(row=2, column=0, sticky="w", pady=(10, 0))

        self.id_entry = tk.Entry(frame, width=28)
        self.id_entry.grid(row=1, column=0, sticky="w")

        self.pw_entry = tk.Entry(frame, width=28, show="*")
        self.pw_entry.grid(row=3, column=0, sticky="w")

        tk.Button(frame, text="로그인", width=12, command=self.login).grid(row=4, column=0, sticky="w", pady=(16, 0))

        self.id_entry.focus_set()
        self.root.bind("<Return>", lambda *_: self.login())

    def login(self) -> None:
        if not authenticate_admin(self.id_entry.get().strip(), self.pw_entry.get().strip()):
            messagebox.showerror("로그인 실패", "ID 또는 비밀번호가 올바르지 않습니다.")
            return

        self.root.destroy()
        open_admin_menu()


class AdminMenuWindow:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("YULadm - 관리자 메뉴")
        self.root.geometry("500x360")
        self.root.resizable(False, False)

        self.chains = load_chains()

        main = tk.Frame(root, padx=16, pady=16)
        main.pack(fill="both", expand=True)

        tk.Label(main, text="체인코드 등록", font=("맑은 고딕", 10, "bold")).grid(row=0, column=0, sticky="w")

        form = tk.Frame(main)
        form.grid(row=1, column=0, sticky="w", pady=(10, 10))

        tk.Label(form, text="체인 코드").grid(row=0, column=0, sticky="w")
        tk.Label(form, text="체인점명").grid(row=2, column=0, sticky="w", pady=(8, 0))
        tk.Label(form, text="점주명").grid(row=4, column=0, sticky="w", pady=(8, 0))

        self.code_entry = tk.Entry(form, width=35)
        self.code_entry.grid(row=1, column=0, sticky="w")
        self.name_entry = tk.Entry(form, width=35)
        self.name_entry.grid(row=3, column=0, sticky="w")
        self.owner_entry = tk.Entry(form, width=35)
        self.owner_entry.grid(row=5, column=0, sticky="w")

        tk.Button(form, text="등록/수정", width=12, command=self.save_entry).grid(row=6, column=0, sticky="w", pady=(12, 0))

        tk.Label(main, text="등록 목록", font=("맑은 고딕", 10, "bold")).grid(row=2, column=0, sticky="w", pady=(8, 6))
        self.listbox = tk.Listbox(main, width=62, height=10)
        self.listbox.grid(row=3, column=0, sticky="w")

        self.refresh_list()

    def save_entry(self) -> None:
        code = self.code_entry.get().strip()
        name = self.name_entry.get().strip()
        owner = self.owner_entry.get().strip()

        if not code or not name:
            messagebox.showwarning("입력 필요", "체인 코드와 체인점명은 필수입니다.")
            return

        self.chains[code] = {"name": name, "owner": owner or "담당자 미지정"}
        save_chains(self.chains)

        messagebox.showinfo("저장 완료", f"[{code}] 체인점 정보가 저장되었습니다.")
        self.refresh_list()

    def refresh_list(self) -> None:
        self.listbox.delete(0, tk.END)
        for code in sorted(self.chains.keys()):
            info = self.chains[code]
            self.listbox.insert(tk.END, f"{code} | {info.get('name', '')} | 점주: {info.get('owner', '')}")


def open_admin_menu() -> None:
    root = tk.Tk()
    AdminMenuWindow(root)
    root.mainloop()


def main() -> None:
    root = tk.Tk()
    AdminLoginWindow(root)
    root.mainloop()


if __name__ == "__main__":
    main()
