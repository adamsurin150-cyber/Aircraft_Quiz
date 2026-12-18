import tkinter as tk
import random
import os
import sys
from PIL import Image, ImageTk

if getattr(sys, 'frozen', False):
    BASE_DIR = sys._MEIPASS
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

ASSETS_DIR = os.path.join(BASE_DIR, 'assets')

aircraft_data = [
    #easy
    {'name': 'F-16 Fighting Falcon', 'country': 'USA', 'role': 'Multirole fighter', 'gen': '4th', 'diff': 'easy', 'img': 'f16.jpg'},
    {'name': 'A-10 Thunderbolt II', 'country': 'USA', 'role': 'Close air support', 'gen': '3rd', 'diff': 'easy', 'img': 'a10.jpg'},


]

score = 0
total = 0
current = None
answered = False
current_photo = None

def start_quiz():
    global score, total
    score = 0
    total = 0
    next_question()

def next_question():
    global current, answered, current_photo
    answered = False
    current = random.choice(aircraft_data)
    
    img_path = os.path.join(ASSETS_DIR, current['img'])
    if os.path.exists(img_path):
        try:
            img = Image.open(img_path)
            img.thumbnail((420, 260))
            current_photo = ImageTk.PhotoImage(img)
            image_label.config(image=current_photo)
        except Exception:
            image_label.config(image='')
            current_photo = None
    else:
        image_label.config(image='')
        current_photo = None

    question_label.config(text='What aircraft is shown?')

    choices = [current['name']]
    others = [a['name'] for a in aircraft_data if a['name'] !=  current['name']]
    choices += random.sample(others, 3)
    random.shuffle(choices)

    for i, choice in enumerate(choices):
        option_buttons[i].config(
            text=choice,
            state='normal',
            bg='#2d2d2d',
            fg='white',
            command=lambda c=choice: check_answear(c) 
        )

    feedback_label.config(text='')
    next_button.config(state='disabled')
    update_score()

def check_answear(chosen):
    global score, total, answered
    if answered:
        return
    answered = True
    total += 1

    for btn in option_buttons:
        btn.config(state='disabled')

    if chosen == current['name']:
        score += 1
        feedback_label.config(text=f'CORRECT{current['name']}', fg='#4CAF50')    
    else:
        feedback_label.config(text=f'WRONG Correct answer: {current['name']}', fg='#f44336')

        next_button.config(state='normal')
        update_score()

def update_score():
    score_label.config(text=f'Score: {score} / {total}')

root = tk.Tk()
root.title('AircraftQuiz - Military Aircraft Recognition')
root.geometry('760x760')
root.configure(bg='#1e1e1e')

title= tk.Label(root, text='Aircraft Quiz', font=('Arial', 24, 'bold'), fg='white', bg='#1e1e1e')
title.pack(pady=6)

subtitle = tk.Label(root, text='Miltay Aircraft Recognition', font=('Arial', 11), fg='#aaaaaa', bg='#1e1e1e')
subtitle.pack()

score_label = tk.Label(root, text='Score: 0 / 0', font=('Arial', 13, 'bold'), fg='#4CAF50', bg='#1e1e1e')
score_label.pack(pady=6)

image_label= tk.Label(root, bg='#1e1e1e')
image_label.pack(pady=6)

question_label= tk.Label(root, text='Click "Start Quiz" to begin', font=('Arial', 13, 'bold'), fg='white', bg='#1e1e1e')
question_label.pack(pady=4)

options_frame = tk.Frame(root, bg='#1e1e1e')
options_frame.pack(pady=6)

option_buttons = []
for i in range(4):
    btn = tk.Button(
        options_frame,
        text='',
        font=('Arial', 11),
        width=40,
        height=1,
        bg='#2d2d2d',
        fg='white',
        activebackground='#3d3d3d',
        state='disabled'
    )
    btn.pack(pady=3)
    option_buttons.append(btn)

feedback_label = tk.Label(root, text='', font=('Arial', 12, 'bold'), bg='#1e1e1e', fg='white')
feedback_label.pack(pady=6)

control_frame = tk.Frame(root, bg='#1e1e1e')
control_frame.pack(pady=6)

start_button = tk.Button(
    control_frame,
    text='Start Quiz',
    font=('Arial', 12, 'bold'),
    padx = 18,
    pady=6,
    bg='#4CAF50',
    fg='white',
    command=start_quiz
)
start_button.grid(row=0, column=0, padx=8)

next_button = tk.Button(
    control_frame,
    text='Next Question',
    font=('Arial', 12, 'bold'),
    padx=18,
    pady=6,
    bg='#2196F3',
    fg='white',
    state='disabled',
    command= next_question
)
next_button.grid(row=0, column=1, padx=8)

root.mainloop()