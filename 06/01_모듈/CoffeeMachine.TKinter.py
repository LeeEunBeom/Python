import tkinter as tk
from tkinter import messagebox

COFFEE_PRICE = 300

# 자판기 컬러 팔레트
BG_BODY = "#2c221e"       # 자판기 외형 (다크 브라운)
BG_PANEL = "#3b2e28"      # 내부 패널
BG_DISPLAY = "#181412"    # 디스플레이/로그 창
FG_LIGHT = "#f8f5f0"      # 밝은 텍스트
FG_ACCENT = "#ffb703"     # 강조 텍스트 (가격/잔돈/메뉴)
BTN_BG = "#d97706"        # 주문 버튼 배경
BTN_FG = "#ffffff"        # 주문 버튼 글자


class CoffeeMachineApp:
    def __init__(self, root):
        self.root = root
        self.root.title("커피 자판기")
        self.root.geometry("440x700")
        self.root.config(bg=BG_BODY)

        self.coffee_stock = 5
        self.last_change = 0

        self._build_top_frame()
        self._build_middle_frame()
        self._build_bottom_frame()
        self._update_status_labels()
        self._append_log(f"[ INFO ] 자판기 준비 완료 (커피 1잔: {COFFEE_PRICE}원)")

    def _build_top_frame(self):
        top_frame = tk.LabelFrame(
            self.root,
            text="  COIN & ORDER  ",
            bg=BG_PANEL,
            fg=FG_ACCENT,
            font=("Arial", 10, "bold"),
            bd=3,
            relief="ridge",
            padx=12,
            pady=10,
        )
        top_frame.pack(side="top", fill="x", padx=14, pady=(14, 8))

        tk.Label(
            top_frame, text="투입 금액(원):", bg=BG_PANEL, fg=FG_LIGHT, font=("Arial", 10, "bold")
        ).grid(row=0, column=0, sticky="w", pady=5)
        self.money_entry = tk.Entry(
            top_frame, width=14, bg=BG_DISPLAY, fg=FG_ACCENT, insertbackground=FG_ACCENT,
            font=("Arial", 10, "bold"), relief="flat"
        )
        self.money_entry.grid(row=0, column=1, padx=8, pady=5, ipady=3)

        tk.Label(
            top_frame, text="커피 개수(잔):", bg=BG_PANEL, fg=FG_LIGHT, font=("Arial", 10, "bold")
        ).grid(row=1, column=0, sticky="w", pady=5)
        self.count_entry = tk.Entry(
            top_frame, width=14, bg=BG_DISPLAY, fg=FG_ACCENT, insertbackground=FG_ACCENT,
            font=("Arial", 10, "bold"), relief="flat"
        )
        self.count_entry.grid(row=1, column=1, padx=8, pady=5, ipady=3)

        self.order_btn = tk.Button(
            top_frame,
            text="커피 뽑기",
            command=self.handle_order,
            bg=BTN_BG,
            fg=BTN_FG,
            activebackground="#b45309",
            activeforeground=BTN_FG,
            font=("Arial", 11, "bold"),
            relief="raised",
            bd=2,
            width=11,
        )
        self.order_btn.grid(row=0, column=2, rowspan=2, padx=(10, 2), ipady=14)

    def _build_middle_frame(self):
        mid_frame = tk.LabelFrame(
            self.root,
            text="  VENDING MACHINE  ",
            bg=BG_PANEL,
            fg=FG_ACCENT,
            font=("Arial", 10, "bold"),
            bd=3,
            relief="ridge",
            padx=12,
            pady=10,
        )
        mid_frame.pack(side="top", fill="both", expand=True, padx=14, pady=6)

        # 자판기 전면 패널 (배경과 어울리도록 구성)
        self.canvas = tk.Canvas(
            mid_frame,
            width=260,
            height=190,
            bg=BG_PANEL,
            highlightbackground="#6f4e37",
            highlightthickness=2,
        )
        self.canvas.pack(pady=(2, 8))
        self._draw_vending_machine()

        # 진행과정 디스플레이
        self.log_text = tk.Text(
            mid_frame,
            height=6,
            state="disabled",
            bg=BG_DISPLAY,
            fg="#e5e7eb",
            font=("Consolas", 9),
            relief="sunken",
            bd=2,
            padx=8,
            pady=6,
        )
        self.log_text.pack(fill="both", expand=True)

    def _build_bottom_frame(self):
        bot_frame = tk.LabelFrame(
            self.root,
            text="  STATUS DISPLAY  ",
            bg=BG_PANEL,
            fg=FG_ACCENT,
            font=("Arial", 10, "bold"),
            bd=3,
            relief="ridge",
            padx=12,
            pady=10,
        )
        bot_frame.pack(side="bottom", fill="x", padx=14, pady=(6, 14))

        self.stock_label = tk.Label(
            bot_frame, text="", bg=BG_DISPLAY, fg="#4ade80",
            font=("Arial", 11, "bold"), anchor="w", padx=10, pady=4
        )
        self.stock_label.pack(fill="x")

        self.change_label = tk.Label(
            bot_frame, text="", bg=BG_DISPLAY, fg=FG_ACCENT,
            font=("Arial", 11, "bold"), anchor="w", padx=10, pady=4
        )
        self.change_label.pack(fill="x", pady=(6, 0))

    def _draw_vending_machine(self, count=0, dispensed=False):
        self.canvas.delete("all")

        # 상단 메뉴판
        self.canvas.create_rectangle(20, 12, 240, 44, fill=BG_DISPLAY, outline="#d97706", width=2)
        self.canvas.create_text(
            130, 28, text=f"HOT COFFEE  ·  {COFFEE_PRICE}원",
            font=("Arial", 10, "bold"), fill=FG_ACCENT
        )

        # 좌측 버튼/LED 구역
        self.canvas.create_rectangle(20, 54, 118, 176, fill=BG_DISPLAY, outline="#5c4033", width=1)
        led_color = "#22c55e" if self.coffee_stock > 0 else "#ef4444"
        self.canvas.create_oval(30, 64, 42, 76, fill=led_color, outline="")
        self.canvas.create_text(
            78, 70, text="READY" if self.coffee_stock > 0 else "SOLD OUT",
            font=("Arial", 8, "bold"), fill=FG_LIGHT
        )

        for idx, menu in enumerate(["블랙커피", "밀크커피", "달달커피"]):
            y0 = 86 + idx * 28
            self.canvas.create_rectangle(28, y0, 110, y0 + 21, fill="#4b382f", outline="#a16207")
            self.canvas.create_text(69, y0 + 10.5, text=menu, font=("Arial", 8, "bold"), fill=FG_LIGHT)

        # 우측 컵 배출구
        tray_color = "#fef3c7" if dispensed else BG_DISPLAY
        self.canvas.create_rectangle(128, 54, 240, 176, fill=tray_color, outline="#5c4033", width=2)

        if dispensed and count > 0:
            show_cups = min(count, 5)
            cup_w = 14
            gap = 4
            total_w = show_cups * cup_w + (show_cups - 1) * gap
            start_x = 184 - total_w // 2
            for i in range(show_cups):
                x0 = start_x + i * (cup_w + gap)
                x1 = x0 + cup_w
                self.canvas.create_rectangle(x0, 118, x1, 160, fill="#ffffff", outline="#78350f", width=1)
                self.canvas.create_rectangle(x0 + 2, 130, x1 - 2, 158, fill="#78350f", outline="")
        else:
            self.canvas.create_text(184, 115, text="CUP TRAY", font=("Arial", 9, "bold"), fill="#9ca3af")

    def _append_log(self, message):
        self.log_text.config(state="normal")
        self.log_text.insert("end", message + "\n")
        self.log_text.see("end")
        self.log_text.config(state="disabled")

    def _update_status_labels(self):
        self.stock_label.config(text=f"남아있는 커피 개수: {self.coffee_stock}잔")
        self.change_label.config(text=f"잔돈: {self.last_change}원")

    def handle_order(self):
        if self.coffee_stock <= 0:
            self._append_log("[ INFO ] 커피가 다 떨어졌습니다.")
            self._append_log("[ INFO ] 자판기를 종료합니다")
            self.order_btn.config(state="disabled")
            return

        try:
            money = int(self.money_entry.get())
            count = int(self.count_entry.get())
        except ValueError:
            messagebox.showwarning("입력 오류", "돈과 커피 개수를 숫자로 입력해주세요.")
            return

        if count <= 0 or money < 0:
            messagebox.showwarning("입력 오류", "올바른 금액과 수량을 입력해주세요.")
            return

        total = count * COFFEE_PRICE
        self._draw_vending_machine(count=0, dispensed=False)

        if self.coffee_stock < count:
            self._append_log("[ FAIL ] 커피 수량이 부족합니다")
            self._append_log(f"[ INFO ] 남은 커피의 양은 {self.coffee_stock}입니다")
        elif money == total:
            self.coffee_stock -= count
            self.last_change = 0
            self._append_log(f"[  OK  ] 커피가 {count}잔 나왔습니다")
            self._append_log(f"[ INFO ] 남은 커피의 양은 {self.coffee_stock}입니다")
            self._draw_vending_machine(count=count, dispensed=True)
        elif money > total:
            change = money - total
            self.coffee_stock -= count
            self.last_change = change
            self._append_log(f"[ INFO ] 거스름돈: {change}원")
            self._append_log(f"[  OK  ] 커피가 {count}잔 나왔습니다.")
            self._append_log(f"[ INFO ] 남은 커피의 양은 {self.coffee_stock}입니다")
            self._draw_vending_machine(count=count, dispensed=True)
        else:
            self._append_log("[ FAIL ] 돈이 부족합니다.")
            self._append_log(f"[ INFO ] 남은 커피의 양은 {self.coffee_stock}잔 입니다")

        self._update_status_labels()

        if self.coffee_stock == 0:
            self._append_log("[ INFO ] 커피가 다 떨어졌습니다.")
            self._append_log("[ INFO ] 자판기를 종료합니다")
            self.order_btn.config(state="disabled")


if __name__ == "__main__":
    root = tk.Tk()
    app = CoffeeMachineApp(root)
    root.mainloop()