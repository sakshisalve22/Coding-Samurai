import tkinter as tk
class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("✨ Modern Calculator")
        self.root.geometry("320x450")
        self.root.configure(bg='#1e1e2e')
        self.root.resizable(False, False)
        self.current_input = "0"
        self.result_var = tk.StringVar(value="0")
        self.operator = None
        self.previous_value = None
        self.new_input = True
        self.setup_ui()
        self.bind_keyboard()
    def setup_ui(self):
        colors = {
            'bg': '#1e1e2e', 'display_bg': '#11111b', 
            'number': '#585b70', 'operator': '#f38ba8',
            'special': '#9399b2', 'equals': '#a6e3a1'
        }
        display = tk.Label(self.root, textvariable=self.result_var,
                          bg=colors['display_bg'], fg='#cdd6f4',
                          font=('Arial', 24, 'bold'), anchor='e',
                          padx=20, pady=25)
        display.pack(fill=tk.X, padx=15, pady=15)
        btn_frame = tk.Frame(self.root, bg=colors['bg'])
        btn_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=10)
        buttons = [
            ['C', '⌫', '%', '/'],
            ['7', '8', '9', '*'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['0', '.', '=']
        ]
        for i, row in enumerate(buttons):
            for j, text in enumerate(row):
                if text in ['C', '⌫', '%']:
                    bg = colors['special']
                    cmd = lambda t=text: self.special_op(t)
                elif text in ['+', '-', '*', '/']:
                    bg = colors['operator']
                    cmd = lambda t=text: self.set_operator(t)
                elif text == '=':
                    bg = colors['equals']
                    cmd = self.calculate
                else:
                    bg = colors['number']
                    cmd = lambda t=text: self.append_number(t)
                btn = tk.Button(btn_frame, text=text, font=('Arial', 16, 'bold'),
                               bg=bg, fg='#1e1e2e', relief='flat', 
                               border=0, command=cmd)
                span = 2 if text == '0' else 1
                btn.grid(row=i, column=j, columnspan=span, sticky='nsew', padx=2, pady=2)
                self.add_hover(btn, bg)
                btn_frame.grid_columnconfigure(j, weight=1)
            btn_frame.grid_rowconfigure(i, weight=1)
    def add_hover(self, button, bg):
        def on_enter(e): button.config(bg='#cba6f7')
        def on_leave(e): button.config(bg=bg)
        button.bind("<Enter>", on_enter)
        button.bind("<Leave>", on_leave)
    def append_number(self, number):
        if self.new_input or self.current_input == "0":
            self.current_input = number
            self.new_input = False
        else:
            self.current_input += number
        self.result_var.set(self.current_input)
    def append_decimal(self):
        if self.new_input:
            self.current_input = "0."
            self.new_input = False
        elif '.' not in self.current_input:
            self.current_input += '.'
        self.result_var.set(self.current_input)
    def set_operator(self, op):
        if self.operator and not self.new_input:
            self.calculate()
        try:
            self.previous_value = float(self.current_input)
            self.operator = op
            self.new_input = True
        except:
            self.result_var.set("Error")
    def special_op(self, op):
        if op == 'C':
            self.current_input = "0"
            self.result_var.set("0")
            self.operator = self.previous_value = None
            self.new_input = True
        elif op == '⌫':
            self.current_input = self.current_input[:-1] if len(self.current_input) > 1 else "0"
            self.result_var.set(self.current_input)
        elif op == '%':
            try:
                self.current_input = str(float(self.current_input) / 100)
                self.result_var.set(self.current_input)
                self.new_input = True
            except:
                self.result_var.set("Error")
    def calculate(self):
        if self.operator and self.previous_value is not None:
            try:
                current = float(self.current_input)
                ops = {
                    '+': lambda x, y: x + y,
                    '-': lambda x, y: x - y,
                    '*': lambda x, y: x * y,
                    '/': lambda x, y: x / y if y != 0 else None
                }
                result = ops[self.operator](self.previous_value, current)
                if result is None: raise ZeroDivisionError 
                self.current_input = str(int(result)) if result == int(result) else f"{result:.8g}"
                self.result_var.set(self.current_input)
            except ZeroDivisionError:
                self.result_var.set("Error: Div/0")
                self.current_input = "0"
            except:
                self.result_var.set("Error")
                self.current_input = "0"
            self.operator = self.previous_value = None
            self.new_input = True
    def bind_keyboard(self):
        self.root.bind('<Key>', lambda e: self.on_key_press(e))
        self.root.focus_set()
    def on_key_press(self, event):
        key = event.char
        if key.isdigit(): self.append_number(key)
        elif key == '.': self.append_decimal()
        elif key in ['+', '-', '*', '/']: self.set_operator(key)
        elif key in ['\r', '=']: self.calculate()
        elif key in ['\x08', '\x7f']: self.special_op('⌫')
        elif key in ['c', 'C']: self.special_op('C')
if __name__ == "__main__":
    root = tk.Tk()
    Calculator(root)
    root.mainloop()