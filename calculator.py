import tkinter as tk
import math

class CalculatorEngine:
    def __init__(self):
        self.memory = 0.0
        self.history = []
        self.last_result = 0.0

    def evaluate(self, expression):
        try:
            # Safe evaluation environment
            safe_dict = {k: v for k, v in math.__dict__.items() if not k.startswith("__")}
            safe_dict['abs'] = abs
            safe_dict['round'] = round

            # Replace visual symbols with python operators
            expression = expression.replace('×', '*').replace('÷', '/')
            expression = expression.replace('^', '**')

            # Evaluate
            result = eval(expression, {"__builtins__": {}}, safe_dict)

            # Formatting result
            if isinstance(result, float) and result.is_integer():
                result = int(result)

            self.last_result = result
            self.add_to_history(expression, result)
            return result
        except ZeroDivisionError:
            return "Error: Div by 0"
        except SyntaxError:
            return "Error: Syntax"
        except Exception as e:
            return "Error"

    def add_to_history(self, expression, result):
        self.history.append(f"{expression} = {result}")

    def get_history(self):
        return self.history

    def memory_add(self, value):
        try:
            self.memory += float(value)
        except ValueError:
            pass

    def memory_subtract(self, value):
        try:
            self.memory -= float(value)
        except ValueError:
            pass

    def memory_recall(self):
        if self.memory.is_integer():
            return int(self.memory)
        return self.memory

    def memory_clear(self):
        self.memory = 0.0


class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Scientific Calculator")
        self.root.geometry("400x600")
        self.root.resizable(False, False)

        self.engine = CalculatorEngine()
        self.input_text = tk.StringVar()

        # Display Screen
        input_frame = tk.Frame(self.root, width=400, height=50, bd=0, highlightbackground="black", highlightcolor="black", highlightthickness=1)
        input_frame.pack(side=tk.TOP)

        input_field = tk.Entry(input_frame, font=('arial', 24, 'bold'), textvariable=self.input_text, bg="#eee", bd=0, justify=tk.RIGHT)
        input_field.pack(expand=True, fill=tk.BOTH, ipady=15) # internal padding to increase height

        # Buttons Frame
        btns_frame = tk.Frame(self.root, width=400, height=450, bg="grey")
        btns_frame.pack()

        # Button Layout
        # Row 1: Scientific functions
        self.create_button(btns_frame, "sin", 1, 0, lambda: self.btn_click("sin("))
        self.create_button(btns_frame, "cos", 1, 1, lambda: self.btn_click("cos("))
        self.create_button(btns_frame, "tan", 1, 2, lambda: self.btn_click("tan("))
        self.create_button(btns_frame, "log", 1, 3, lambda: self.btn_click("log10("))
        self.create_button(btns_frame, "ln", 1, 4, lambda: self.btn_click("log("))

        # Row 2: More Scientific + Memory
        self.create_button(btns_frame, "(", 2, 0, lambda: self.btn_click("("))
        self.create_button(btns_frame, ")", 2, 1, lambda: self.btn_click(")"))
        self.create_button(btns_frame, "√", 2, 2, lambda: self.btn_click("sqrt("))
        self.create_button(btns_frame, "^", 2, 3, lambda: self.btn_click("^"))
        self.create_button(btns_frame, "π", 2, 4, lambda: self.btn_click("pi"))

        # Row 3: Memory & History
        self.create_button(btns_frame, "MC", 3, 0, lambda: self.memory_op("MC"))
        self.create_button(btns_frame, "MR", 3, 1, lambda: self.memory_op("MR"))
        self.create_button(btns_frame, "M+", 3, 2, lambda: self.memory_op("M+"))
        self.create_button(btns_frame, "M-", 3, 3, lambda: self.memory_op("M-"))
        self.create_button(btns_frame, "Hist", 3, 4, self.show_history)

        # Row 4: 7 8 9 / C
        self.create_button(btns_frame, "7", 4, 0, lambda: self.btn_click(7))
        self.create_button(btns_frame, "8", 4, 1, lambda: self.btn_click(8))
        self.create_button(btns_frame, "9", 4, 2, lambda: self.btn_click(9))
        self.create_button(btns_frame, "÷", 4, 3, lambda: self.btn_click("÷"))
        self.create_button(btns_frame, "C", 4, 4, lambda: self.btn_clear(), bg="#ffcccc")

        # Row 5: 4 5 6 * Del
        self.create_button(btns_frame, "4", 5, 0, lambda: self.btn_click(4))
        self.create_button(btns_frame, "5", 5, 1, lambda: self.btn_click(5))
        self.create_button(btns_frame, "6", 5, 2, lambda: self.btn_click(6))
        self.create_button(btns_frame, "×", 5, 3, lambda: self.btn_click("×"))
        self.create_button(btns_frame, "⌫", 5, 4, lambda: self.btn_backspace(), bg="#ffcccc")

        # Row 6: 1 2 3 -
        self.create_button(btns_frame, "1", 6, 0, lambda: self.btn_click(1))
        self.create_button(btns_frame, "2", 6, 1, lambda: self.btn_click(2))
        self.create_button(btns_frame, "3", 6, 2, lambda: self.btn_click(3))
        self.create_button(btns_frame, "-", 6, 3, lambda: self.btn_click("-"))
        # Row 6 Empty slot at 6,4 or span? Let's verify grid.

        # Row 7: 0 . = +
        self.create_button(btns_frame, "0", 7, 0, lambda: self.btn_click(0), columnspan=2)
        self.create_button(btns_frame, ".", 7, 2, lambda: self.btn_click("."))
        self.create_button(btns_frame, "+", 7, 3, lambda: self.btn_click("+"))
        self.create_button(btns_frame, "=", 6, 4, lambda: self.btn_equal(), rowspan=2, bg="#ccffcc") # Large equals button


    def create_button(self, frame, text, row, col, command, columnspan=1, rowspan=1, bg="#fff"):
        tk.Button(frame, text=text, fg="black", width=10 * columnspan, height=3 * rowspan, bd=0, bg=bg, cursor="hand2",
                  command=command).grid(row=row, column=col, padx=1, pady=1, sticky="nsew", columnspan=columnspan, rowspan=rowspan)

        frame.grid_columnconfigure(col, weight=1)
        frame.grid_rowconfigure(row, weight=1)

    def btn_click(self, item):
        current_text = self.input_text.get()
        if current_text.startswith("Error"):
             self.input_text.set(str(item))
        else:
            self.input_text.set(current_text + str(item))

    def btn_clear(self):
        self.input_text.set("")

    def btn_backspace(self):
        current_text = self.input_text.get()
        self.input_text.set(current_text[:-1])

    def btn_equal(self):
        expression = self.input_text.get()
        result = self.engine.evaluate(expression)
        self.input_text.set(result)

    def memory_op(self, op):
        current_val = self.input_text.get()
        if op == "MC":
            self.engine.memory_clear()
        elif op == "MR":
            val = self.engine.memory_recall()
            self.btn_click(val) # This appends the recalled value
        elif op == "M+":
            self.engine.memory_add(current_val)
        elif op == "M-":
            self.engine.memory_subtract(current_val)

    def show_history(self):
        history = self.engine.get_history()
        history_window = tk.Toplevel(self.root)
        history_window.title("History")
        history_window.geometry("300x400")

        listbox = tk.Listbox(history_window, font=('arial', 12))
        listbox.pack(expand=True, fill="both")

        for item in history:
            listbox.insert(tk.END, item)


if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()
