from tkinter import *
import random

# Window setup
ws = Tk()
ws.title('🎯 Number Guessing Game')
ws.geometry('600x450')
ws.config(bg='#1e1f2e')

# Variables
ranNum = random.randint(1, 20)
chance = 5
var = IntVar()
disp = StringVar()

def check_guess():
    global ranNum, chance
    user_ip = var.get()

    if chance > 0:
        if user_ip == ranNum:
            msg = f'🎉 You won! {ranNum} is the correct answer!'
            disp.set(msg)
            disable_game()
        elif user_ip > ranNum:
            chance -= 1
            msg = f'📈 {user_ip} is too high! Attempts left: {chance}'
            disp.set(msg)
        elif user_ip < ranNum:
            chance -= 1
            msg = f'📉 {user_ip} is too low! Attempts left: {chance}'
            disp.set(msg)
    if chance == 0 and user_ip != ranNum:
        msg = f'❌ You lost! The number was {ranNum}.'
        disp.set(msg)
        disable_game()

def restart_game():
    global ranNum, chance
    ranNum = random.randint(1, 20)
    chance = 5
    disp.set('New game started! Guess the number.')
    var.set('')
    btn_submit.config(state=NORMAL)

def disable_game():
    btn_submit.config(state=DISABLED)

# --- GUI Widgets ---

Label(
    ws, text='🎯 Number Guessing Game',
    font=('Poppins', 22, 'bold'),
    fg='white', bg='#1e1f2e'
).pack(pady=(20, 10))

Label(
    ws, text='Guess a number between 1 and 20',
    font=('Poppins', 14),
    fg='#F2C14E', bg='#1e1f2e'
).pack()

Entry(
    ws, textvariable=var, font=('Poppins', 18),
    justify='center', width=10
).pack(pady=(30, 15))

btn_submit = Button(
    ws, text='Submit Guess', font=('Poppins', 16, 'bold'),
    bg='#F27D16', fg='white', activebackground='#F2C14E',
    command=check_guess, cursor='hand2'
)
btn_submit.pack(pady=5)

Button(
    ws, text='🔁 Restart Game', font=('Poppins', 14),
    bg='#3949AB', fg='white', command=restart_game, cursor='hand2'
).pack(pady=(10, 20))

Label(
    ws, textvariable=disp,
    bg='#1e1f2e', fg='white',
    font=('Poppins', 14)
).pack(pady=(10, 0))

disp.set('Start guessing! You have 5 attempts.')
ws.mainloop()
