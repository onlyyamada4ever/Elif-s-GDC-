import tkinter as tk
from tkinter import ttk
from collections.abc import Callable

def create_scientific_ui(
    parent: ttk.Frame,
    display_var: tk.StringVar,
    button_command: Callable[[str], None]
) -> ttk.Frame:

    calculator_frame = ttk.Frame(parent)
    calculator_frame.grid(
        row=0,
        column=0,
        sticky="nsew"
    )

    parent.rowconfigure(0, weight=1)
    parent.columnconfigure(0, weight=1)

    for column in range(4):
        calculator_frame.columnconfigure(
            column,
            weight=1
        )

    calculator_frame.rowconfigure(0, weight=0)

    for row in range(1, 6):
        calculator_frame.rowconfigure(
            row,
            weight=1
        )

    display_entry = ttk.Entry(
        calculator_frame,
        textvariable=display_var,
        font=("Arial", 28),
        justify="right",
        state="readonly"
    )
    display_entry.grid(
        row=0,
        column=0,
        columnspan=4,
        sticky="ew",
        padx=10,
        pady=(10, 20),
        ipady=15
    )

    buttons = [
        ["AC", "⌫", "%", "÷"],
        ["7",  "8",  "9", "×"],
        ["4",  "5",  "6", "−"],
        ["1",  "2",  "3", "+"],
        ["±",  "0",  ".", "="]
    ]

    for row_index, button_row in enumerate(
        buttons,
        start=1
    ):
        for column_index, button_text in enumerate(
            button_row
        ):
            button = ttk.Button(
                calculator_frame,
                text=button_text,
                command=lambda value=button_text:
                    button_command(value)
            )

            button.grid(
                row=row_index,
                column=column_index,
                sticky="nsew",
                padx=5,
                pady=5,
                ipady=15
            )

    return calculator_frame