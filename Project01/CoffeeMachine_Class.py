import tkinter as tk
import customtkinter as ctk

ctk.set_appearance_mode("dark")


class CoffeeMachine:
    def __init__(self):
        # 1) 속성 (Properties)
        self.total_amount = 10          # 자판기가 가지고 있는 총 커피 개수
        self.total_amount_price = 5000  # 자판기가 가지고 있는 총 금액
        self.coffee_price = 300         # 커피 한 개의 가격

        self.put_price = 0              # 사용자가 넣은 돈
        self.req_coffee_nums = 0        # 원하는 커피 개수

        self.remaining_price = 0        # 돌려줄 금액 (거스름돈)
        self.remaining_coffee_nums = 0  # 돌려줄(제공할) 커피 개수

    # 2) 메소드 (Methods)
    def check_amount(self):
        """현재 자판기에 남은 돈과 남아 있는 커피 개수 점검"""
        if self.total_amount <= 0:
            return False, "[ INFO ] 커피가 모두 소진되었습니다."
        if self.total_amount_price < 0:
            return False, "[ INFO ] 자판기에 거스름돈이 부족합니다."
        return True, "[  OK  ] 정상 작동 중"

    def request(self, put_price, req_coffee_nums, menu_name="커피"):
        """사용자로부터 돈과 원하는 커피 개수를 입력받아 get() 호출"""
        self.put_price = put_price
        self.req_coffee_nums = req_coffee_nums
        return self.get(self.put_price, self.req_coffee_nums, menu_name)

    def get(self, put_price, req_coffee_nums, menu_name="커피"):
        """커피를 뽑는 동작"""
        logs = []
        is_ok, status_msg = self.check_amount()
        if not is_ok:
            self.remaining_coffee_nums = 0
            self.remaining_price = put_price
            logs.append(status_msg)
            logs.append(f"[ INFO ] 투입하신 {put_price}원을 반환합니다.")
            return logs

        if req_coffee_nums <= 0:
            self.remaining_coffee_nums = 0
            self.remaining_price = put_price
            logs.append("[ FAIL ] 커피 개수는 1잔 이상 입력해 주세요.")
            return logs

        actual_req = min(req_coffee_nums, self.total_amount)
        max_buyable = put_price // self.coffee_price

        # 돈을 불충분하게 넣은 경우 (1잔도 못 삼)
        if max_buyable == 0:
            self.remaining_coffee_nums = 0
            self.remaining_price = put_price
            logs.append(f"[ FAIL ] 돈이 부족합니다. (1잔: {self.coffee_price}원)")
            logs.append(f"[ INFO ] 거스름돈: {self.remaining_price}원 (전액 반환)")
            logs.append(f"[ INFO ] 남은 커피의 양은 {self.total_amount}잔입니다.")
            return logs

        # 돈을 충분히 넣은 경우 vs 반 정도(일부) 넣은 경우
        if max_buyable >= actual_req:
            self.remaining_coffee_nums = actual_req
            if req_coffee_nums > self.total_amount:
                logs.append(f"[ INFO ] 재고 부족으로 남은 {actual_req}잔만 제공합니다.")
        else:
            self.remaining_coffee_nums = max_buyable
            logs.append(f"[ INFO ] 금액 일부 부족으로 {max_buyable}잔만 제공합니다.")

        total_cost = self.remaining_coffee_nums * self.coffee_price
        self.remaining_price = put_price - total_cost

        # 자판기 거스름돈 보유량 확인
        if self.remaining_price > self.total_amount_price:
            self.remaining_coffee_nums = 0
            self.remaining_price = put_price
            logs.append("[ FAIL ] 자판기 거스름돈이 부족합니다.")
            logs.append(f"[ INFO ] 투입하신 {put_price}원을 반환합니다.")
            return logs

        # 자판기 커피 수량 및 보유 금액 차감
        self.total_amount -= self.remaining_coffee_nums
        if self.remaining_price > 0:
            self.total_amount_price -= self.remaining_price
            logs.append(f"[ INFO ] 거스름돈: {self.remaining_price}원")

        logs.append(f"[  OK  ] {menu_name}가 {self.remaining_coffee_nums}잔 나왔습니다.")
        logs.append(f"[ INFO ] 남은 커피의 양은 {self.total_amount}잔입니다.")
        return logs

    def info(self):
        """자판기에 남은 돈과 남아 있는 커피 개수 반환"""
        return self.total_amount, self.total_amount_price


class CoffeeMachineApp(ctk.CTk):
    # 컬러 팔레트 (커피 자판기 테마)
    BG_CABINET = "#2b211a"
    BG_SECTION = "#352820"
    BG_DARK = "#17120e"
    BORDER_BROWN = "#6b5444"
    AMBER = "#f59e0b"
    ORANGE_BTN = "#d97706"
    ORANGE_HOVER = "#b45309"
    MENU_BG = "#4a3728"
    MENU_SELECTED = "#92400e"
    CUP_WINDOW_BG = "#fff6d6"
    LED_GREEN = "#22c55e"
    LED_RED = "#ef4444"

    def __init__(self):
        super().__init__()
        self.machine = CoffeeMachine()
        self.selected_menu = "블랙커피"
        self.menu_buttons = {}

        self.title("커피 자판기")
        self.geometry("470x760")
        self.resizable(False, False)
        self.configure(fg_color=self.BG_CABINET)

        self._build_top_section()
        self._build_middle_section()
        self._build_bottom_section()

        self.append_log(f"[ INFO ] 자판기 준비 완료 (커피 1잔: {self.machine.coffee_price}원)")
        self.update_status_display()

    # ================= [상단] COIN & ORDER =================
    def _build_top_section(self):
        top_frame = ctk.CTkFrame(
            self,
            fg_color=self.BG_SECTION,
            border_color=self.BORDER_BROWN,
            border_width=2,
            corner_radius=6,
        )
        top_frame.pack(padx=16, pady=(16, 8), fill="x")

        ctk.CTkLabel(
            top_frame,
            text="COIN & ORDER",
            text_color=self.AMBER,
            font=ctk.CTkFont(size=13, weight="bold"),
        ).pack(anchor="w", padx=12, pady=(8, 4))

        grid_frame = ctk.CTkFrame(top_frame, fg_color="transparent")
        grid_frame.pack(padx=12, pady=(0, 12), fill="x")
        grid_frame.columnconfigure(1, weight=1)

        # 투입 금액
        ctk.CTkLabel(
            grid_frame,
            text="투입 금액(원):",
            text_color="#ffffff",
            font=ctk.CTkFont(size=13, weight="bold"),
        ).grid(row=0, column=0, sticky="w", padx=(0, 8), pady=5)

        self.money_entry = ctk.CTkEntry(
            grid_frame,
            fg_color=self.BG_DARK,
            border_color=self.BORDER_BROWN,
            border_width=1,
            text_color=self.AMBER,
            placeholder_text="예: 1000",
            font=ctk.CTkFont(size=14, weight="bold"),
            height=34,
        )
        self.money_entry.grid(row=0, column=1, sticky="ew", padx=(0, 12), pady=5)

        # 커피 개수
        ctk.CTkLabel(
            grid_frame,
            text="커피 개수(잔):",
            text_color="#ffffff",
            font=ctk.CTkFont(size=13, weight="bold"),
        ).grid(row=1, column=0, sticky="w", padx=(0, 8), pady=5)

        self.count_entry = ctk.CTkEntry(
            grid_frame,
            fg_color=self.BG_DARK,
            border_color=self.BORDER_BROWN,
            border_width=1,
            text_color=self.AMBER,
            placeholder_text="예: 3",
            font=ctk.CTkFont(size=14, weight="bold"),
            height=34,
        )
        self.count_entry.grid(row=1, column=1, sticky="ew", padx=(0, 12), pady=5)

        # 커피 뽑기 버튼 (2줄 높이)
        self.order_btn = ctk.CTkButton(
            grid_frame,
            text="커피 뽑기",
            fg_color=self.ORANGE_BTN,
            hover_color=self.ORANGE_HOVER,
            border_color="#fcd34d",
            border_width=1,
            text_color="#ffffff",
            font=ctk.CTkFont(size=16, weight="bold"),
            width=120,
            height=78,
            corner_radius=4,
            command=self.on_order,
        )
        self.order_btn.grid(row=0, column=2, rowspan=2, pady=5)

    # ================= [중단] VENDING MACHINE =================
    def _build_middle_section(self):
        mid_frame = ctk.CTkFrame(
            self,
            fg_color=self.BG_SECTION,
            border_color=self.BORDER_BROWN,
            border_width=2,
            corner_radius=6,
        )
        mid_frame.pack(padx=16, pady=8, fill="both", expand=True)

        ctk.CTkLabel(
            mid_frame,
            text="VENDING MACHINE",
            text_color=self.AMBER,
            font=ctk.CTkFont(size=13, weight="bold"),
        ).pack(anchor="w", padx=12, pady=(8, 4))

        # --- 자판기 본체 그래픽 패널 ---
        machine_body = ctk.CTkFrame(
            mid_frame,
            fg_color="#2a1f18",
            border_color=self.BORDER_BROWN,
            border_width=1,
            corner_radius=4,
        )
        machine_body.pack(padx=24, pady=(4, 10), fill="x")

        # 상단 간판 (HOT COFFEE · 300원)
        sign_frame = ctk.CTkFrame(
            machine_body,
            fg_color=self.BG_DARK,
            border_color=self.ORANGE_BTN,
            border_width=2,
            corner_radius=3,
        )
        sign_frame.pack(padx=14, pady=(12, 10), fill="x")

        ctk.CTkLabel(
            sign_frame,
            text=f"HOT COFFEE  ·  {self.machine.coffee_price}원",
            text_color=self.AMBER,
            font=ctk.CTkFont(size=14, weight="bold"),
        ).pack(pady=6)

        # 본체 내부 (좌: 상태 LED + 메뉴 / 우: 컵 추출구)
        body_inner = ctk.CTkFrame(machine_body, fg_color="transparent")
        body_inner.pack(padx=14, pady=(0, 12), fill="x")

        # 좌측 메뉴 패널
        left_panel = ctk.CTkFrame(
            body_inner,
            fg_color=self.BG_DARK,
            border_color=self.BORDER_BROWN,
            border_width=1,
            corner_radius=3,
        )
        left_panel.pack(side="left", fill="y", padx=(0, 10))

        # LED 상태 표시
        led_row = ctk.CTkFrame(left_panel, fg_color="transparent")
        led_row.pack(padx=10, pady=(10, 8), fill="x")

        self.led_canvas = tk.Canvas(
            led_row, width=18, height=18, bg=self.BG_DARK, highlightthickness=0
        )
        self.led_canvas.pack(side="left", padx=(0, 8))
        self.led_circle = self.led_canvas.create_oval(
            2, 2, 16, 16, fill=self.LED_GREEN, outline=""
        )

        self.led_label = ctk.CTkLabel(
            led_row,
            text="READY",
            text_color="#ffffff",
            font=ctk.CTkFont(size=12, weight="bold"),
        )
        self.led_label.pack(side="left")

        # 커피 종류 선택 버튼
        for menu in ["블랙커피", "밀크커피", "달달커피"]:
            btn = ctk.CTkButton(
                left_panel,
                text=menu,
                width=110,
                height=28,
                corner_radius=3,
                fg_color=self.MENU_SELECTED if menu == self.selected_menu else self.MENU_BG,
                hover_color=self.ORANGE_HOVER,
                border_color=self.ORANGE_BTN,
                border_width=1,
                text_color="#ffffff",
                font=ctk.CTkFont(size=12, weight="bold"),
                command=lambda m=menu: self.select_menu(m),
            )
            btn.pack(padx=10, pady=4)
            self.menu_buttons[menu] = btn

        # 우측 컵 추출구 (Canvas)
        right_panel = ctk.CTkFrame(
            body_inner,
            fg_color=self.CUP_WINDOW_BG,
            border_color=self.BORDER_BROWN,
            border_width=2,
            corner_radius=3,
        )
        right_panel.pack(side="left", fill="both", expand=True)

        self.cup_canvas = tk.Canvas(
            right_panel,
            bg=self.CUP_WINDOW_BG,
            height=145,
            highlightthickness=0,
        )
        self.cup_canvas.pack(fill="both", expand=True, padx=4, pady=4)

        # --- 하단 터미널형 상황 출력창 ---
        self.log_box = ctk.CTkTextbox(
            mid_frame,
            fg_color=self.BG_DARK,
            border_color=self.BORDER_BROWN,
            border_width=2,
            text_color="#e5e7eb",
            font=ctk.CTkFont(size=12),
            height=170,
            corner_radius=4,
            state="disabled",
        )
        self.log_box.pack(padx=12, pady=(0, 12), fill="both", expand=True)

    # ================= [하단] STATUS DISPLAY =================
    def _build_bottom_section(self):
        bottom_frame = ctk.CTkFrame(
            self,
            fg_color=self.BG_SECTION,
            border_color=self.BORDER_BROWN,
            border_width=2,
            corner_radius=6,
        )
        bottom_frame.pack(padx=16, pady=(8, 16), fill="x")

        ctk.CTkLabel(
            bottom_frame,
            text="STATUS DISPLAY",
            text_color=self.AMBER,
            font=ctk.CTkFont(size=13, weight="bold"),
        ).pack(anchor="w", padx=12, pady=(8, 4))

        # 남은 커피 LED 바
        coffee_bar = ctk.CTkFrame(bottom_frame, fg_color=self.BG_DARK, corner_radius=3)
        coffee_bar.pack(padx=12, pady=(2, 6), fill="x")

        self.coffee_status_label = ctk.CTkLabel(
            coffee_bar,
            text="",
            text_color=self.LED_GREEN,
            font=ctk.CTkFont(size=14, weight="bold"),
        )
        self.coffee_status_label.pack(anchor="w", padx=12, pady=6)

        # 남은 거스름돈 LED 바
        money_bar = ctk.CTkFrame(bottom_frame, fg_color=self.BG_DARK, corner_radius=3)
        money_bar.pack(padx=12, pady=(0, 12), fill="x")

        self.money_status_label = ctk.CTkLabel(
            money_bar,
            text="",
            text_color=self.AMBER,
            font=ctk.CTkFont(size=14, weight="bold"),
        )
        self.money_status_label.pack(anchor="w", padx=12, pady=6)

    # ================= 동작 및 UI 갱신 =================
    def select_menu(self, menu_name):
        self.selected_menu = menu_name
        for name, btn in self.menu_buttons.items():
            btn.configure(
                fg_color=self.MENU_SELECTED if name == menu_name else self.MENU_BG
            )

    def draw_cups(self, count):
        """추출구 캔버스에 나온 커피 수만큼 컵 그리기"""
        self.cup_canvas.delete("all")
        if count <= 0:
            return

        self.cup_canvas.update_idletasks()
        w = self.cup_canvas.winfo_width() or 180
        h = self.cup_canvas.winfo_height() or 145

        # 최대 한 줄에 5잔씩 배치
        per_row = min(count, 5)
        rows = (count + 4) // 5
        cup_w = 22 if per_row <= 4 else 18
        cup_h = 42 if rows == 1 else 34
        gap_x = 10
        gap_y = 12

        coffee_colors = {
            "블랙커피": "#4a2511",
            "밀크커피": "#8d5524",
            "달달커피": "#a66a38",
        }
        fill_color = coffee_colors.get(self.selected_menu, "#5c2e0e")

        drawn = 0
        for r in range(rows):
            row_count = min(5, count - drawn)
            total_row_w = row_count * cup_w + (row_count - 1) * gap_x
            start_x = (w - total_row_w) / 2
            y_bottom = h - 14 - (rows - 1 - r) * (cup_h + gap_y)
            y_top = y_bottom - cup_h

            for c in range(row_count):
                x1 = start_x + c * (cup_w + gap_x)
                x2 = x1 + cup_w
                # 컵 외곽선 (흰색 컵)
                self.cup_canvas.create_rectangle(
                    x1, y_top, x2, y_bottom, fill="#ffffff", outline="#7c2d12", width=2
                )
                # 컵 내부 커피
                self.cup_canvas.create_rectangle(
                    x1 + 3, y_top + 10, x2 - 3, y_bottom - 3, fill=fill_color, outline=""
                )
                drawn += 1

    def append_log(self, message):
        self.log_box.configure(state="normal")
        self.log_box.insert("end", message + "\n")
        self.log_box.see("end")
        self.log_box.configure(state="disabled")

    def update_status_display(self):
        rem_coffee, rem_money = self.machine.info()
        self.coffee_status_label.configure(text=f"남아있는 커피 개수: {rem_coffee}잔")
        self.money_status_label.configure(text=f"남아있는 거스름돈: {rem_money:,}원")

        # 재고가 없으면 LED 빨간불 + SOLD OUT 전환
        if rem_coffee <= 0:
            self.led_canvas.itemconfig(self.led_circle, fill=self.LED_RED)
            self.led_label.configure(text="SOLD OUT", text_color=self.LED_RED)
        else:
            self.led_canvas.itemconfig(self.led_circle, fill=self.LED_GREEN)
            self.led_label.configure(text="READY", text_color="#ffffff")

    def on_order(self):
        try:
            money = int(self.money_entry.get())
            count = int(self.count_entry.get())
        except ValueError:
            self.append_log("[ FAIL ] 금액과 수량은 숫자로만 입력해 주세요.")
            self.draw_cups(0)
            return

        logs = self.machine.request(money, count, self.selected_menu)
        for line in logs:
            self.append_log(line)

        self.draw_cups(self.machine.remaining_coffee_nums)
        self.update_status_display()

        self.money_entry.delete(0, "end")
        self.count_entry.delete(0, "end")


if __name__ == "__main__":
    app = CoffeeMachineApp()
    app.mainloop()