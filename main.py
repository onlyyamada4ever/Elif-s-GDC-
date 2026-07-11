import tkinter as tk
from tkinter import ttk

from Window.Sci_UI import create_scientific_ui
from Core.Sci_Calc import ScientificCalculator
class Win(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Elif_918's Calculator")
        self.geometry("1000x800")
        self.minsize(500, 400)
        self.maxsize(1000, 800)
        
        self.sci_calculator = ScientificCalculator()
        self.sci_display_var = tk.StringVar(value="0")

        self.create_widgets()
        self.show_page("main")
        # 기본 창 세팅
####################################################################################################
    def create_widgets(self):
        # UI 버튼 / 위젯 세팅
        self.rowconfigure(0, weight=1)
        self.columnconfigure(0, weight=0)
        self.columnconfigure(1, weight=1)

        self.sidebar = ttk.Frame(
            self,
            width=180,
            padding=10
        )
        self.sidebar.grid(
            row=0,
            column=0,
            sticky="ns"
        )

        self.page_area = ttk.Frame(
            self,
            padding=20
        )
        self.page_area.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

        self.page_area.rowconfigure(0, weight=1)
        self.page_area.columnconfigure(0, weight=1)
        
        ############################################################################################
        # 사이드바 버튼 세팅
        title_label = ttk.Label(
            self.sidebar,
            text="Calculator",
            font=("Arial", 18, "bold")
        )
        title_label.pack(pady=(10, 30))

        scientific_button = ttk.Button(
            self.sidebar,
            text="공학 계산기",
            command=lambda: self.show_page("scientific")
        )
        scientific_button.pack(
            fill="x",
            pady=5
        )
        
        Genshin_button = ttk.Button(
            self.sidebar,
            text="원신 데미지 계산기",
            command=lambda: self. show_page("Genshin")
        )
        Genshin_button.pack(
            fill="x",
            pady=5
        )
        
        Honkai_button = ttk.Button(
            self.sidebar,
            text="붕스 데미지 계산기",
            command=lambda: self. show_page("Honkai")
        )
        Honkai_button.pack(
            fill="x",
            pady=5
        )
####################################################################################################
    def show_page(self, page: str):
        for widget in self.page_area.winfo_children():
            widget.destroy()
        if page == "scientific":
            self.show_scientific_page()
        elif page == "Genshin":
            title = "원신 데미지 계산기"
        elif page == "Honkai":
            title = "붕스 데미지 계산기"
        else:
            title = "알 수 없는 페이지"

        page_label = ttk.Label(
            self.page_area,
            text=title,
            font=("Arial", 24, "bold")
        )
        page_label.grid(
            row=0,
            column=0
        )
####################################################################################################
    def show_scientific_page(self):
        create_scientific_ui(
            parent=self.page_area,
            display_var=self.sci_display_var,
            button_command=self.on_scientific_button
        )
        
    def on_scientific_button(self, value: str):
        result = self.sci_calculator.press_button(value)

        self.sci_display_var.set(result)
        
if __name__ == "__main__":
    app = Win()
    app.mainloop()