from tkinter import *
import random
ws = Tk()
ws.title('Number Guessing Game')
ws.geometry('600x400')
ws.config(bg='#5761A6')
ranNum = random.randint(0, 10)
chance = 3
var = IntVar()
disp = StringVar()

def check_guess():
    global ranNum, chance
    user_ip = var.get()
    if chance > 0:
        if user_ip == ranNum:
            msg = f'🎉 You won! {ranNum} is the right answer.'
            disp.set(msg)
        elif user_ip > ranNum:
            chance -= 1
            msg = f'{user_ip} is greater. You have {chance} attempt(s) left.'
            disp.set(msg)
        elif user_ip < ranNum:
            chance -= 1
            msg = f'{user_ip} is smaller. You have {chance} attempt(s) left.'
            disp.set(msg)
    else:
        msg = f'❌ You lost! The number was {ranNum}.'
        disp.set(msg)
Label(
    ws,
    text='🎯 Number Guessing Game',
    font=('sans-serif', 20, 'bold'),
    relief=SOLID,
    padx=10,
    pady=10,
    bg='#F27D16'
).pack(pady=(10, 0))
Entry(
    ws,
    textvariable=var,
    font=('sans-serif', 18),
    justify='center'
).pack(pady=(40, 10))
Button(
    ws,
    text='Submit Guess',
    font=('sans-serif', 18, 'bold'),
    bg='#F27D16',
    fg='white',
    command=check_guess
).pack(pady=(5, 10))
Label(
    ws,
    textvariable=disp,
    bg='#5761A6',
    fg='white',
    font=('sans-serif', 14)
).pack(pady=(20, 0))
ws.mainloop()
