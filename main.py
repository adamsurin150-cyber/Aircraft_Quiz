import tkinter as tk
import random
import time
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
    {'name': 'F-22 Raptor', 'country': 'USA', 'role': 'Stealth air superiority', 'gen': '5th', 'diff': 'easy', 'img': 'f22.jpg'},
    {'name': 'F-35 Lightning II', 'country': 'USA', 'role': 'Stealth multirole', 'gen': '5th', 'diff': 'easy', 'img': 'f35.jpg'},
    {'name': 'F-14 Tomcat', 'country': 'USA', 'role': 'Interceptor', 'gen': '4th', 'diff': 'easy', 'img': 'f14.jpg'},
    {'name': 'F-117 Nighthawk', 'country': 'USA', 'role': 'Stealth attack', 'gen': '4th', 'diff': 'easy', 'img': 'f117.jpg'},
    {'name': 'AV-8B Harrier II', 'country': 'USA', 'role': 'VTOL<--(hover) Attack', 'gen': '4th', 'diff': 'easy', 'img': 'av8b.jpg'},
    {'name': 'B-52 Stratofortress', 'country': 'USA', 'role': 'Strategic bomber', 'diff': 'easy', 'img': 'b52.jpg'},
    {'name': 'B-2 Spirit', 'country': 'USA', 'role': 'Stealth bomber', 'diff': 'easy', 'img': 'b2.jpg'},
    {'name': 'C-130 Hercules', 'country': 'USA', 'role': 'Military transport', 'diff': 'easy', 'img': 'c130.jpg'},
    {'name': 'MiG-21 Fishbed', 'country': 'Russia', 'role': 'Interceptor', 'gen': '2nd', 'diff': 'easy', 'img': 'mig21.jpg'},
    {'name': 'MiG-29 Fulcrum', 'country': 'Russia', 'role': 'Air superiority fighter', 'gen': '4th', 'diff': 'easy', 'img': 'mig29.jpg'},
    {'name': 'Su-27 Flanker', 'country': 'Russia', 'role': 'Air superiority fighter', 'gen': '4th', 'diff': 'easy', 'img': 'su27.jpg'},
    {'name': 'Su-57 Felon', 'country': 'Russia', 'role': 'Stealth multirole', 'gen': '5th', 'diff': 'easy', 'img': 'su57.jpg'},
    {'name': 'Su-25 Frogfoot', 'country': 'Russia', 'role': 'Close air support', 'gen': '3rd', 'diff': 'easy', 'img': 'su25.jpg'},
    {'name': 'A-4 Skyhawk', 'country': 'USA', 'role': 'Carrier attack', 'gen': '2nd', 'diff': 'easy', 'img': 'a4.jpg'},
    {'name': 'F-5 Tiger II', 'country': 'USA', 'role': 'Light fighter', 'gen': '3rd', 'diff': 'easy', 'img': 'f5.jpg'},
    {'name': 'J-20 Mighty Dragon', 'country': 'China', 'role': 'Stealth air superiority', 'gen': '5th', 'diff': 'easy', 'img': 'j20.jpg'},

    #medium
    {'name': 'F-15 Eagle', 'country': 'USA', 'role': 'Air superiority fighter', 'gen': '4th', 'diff': 'medium', 'img': 'f15.jpg'},
    {'name': 'F/A-18C Hornet', 'country': 'USA', 'role': 'Carrier multirole', 'gen': '4th', 'diff': 'medium', 'img': 'fa18.jpg'},
    {'name': 'F-4 Phantom II', 'country': 'USA', 'role': 'Interceptor/bomber', 'gen': '3rd', 'diff': 'medium', 'img': 'f4.jpg'},
    {'name': 'F-104 Starfighter', 'country': 'USA', 'role': 'Interceptor', 'gen': '2nd', 'diff': 'medium', 'img': 'f104.jpg'},
    {'name': 'B-1B Lancer', 'country': 'USA', 'role': 'Supersonic bomber', 'diff': 'medium', 'img': 'b1.jpg'},
    {'name': 'MiG-23 Flogger', 'country': 'Russia', 'role': 'Fighter-bomber', 'gen': '3rd', 'diff': 'medium', 'img': 'mig23.jpg'},
    {'name': 'MiG-31 Foxhound', 'country': 'Russia', 'role': 'Interceptor', 'gen': '4th', 'diff': 'medium', 'img': 'mig31.jpg'},
    {'name': 'Su-34 Fullback', 'country': 'Russia', 'role': 'Fighter-bomber', 'gen': '4th', 'diff': 'medium', 'img': 'su34.jpg'},
    {'name': 'Eurofighter Typhoon', 'country': 'United Kingdom, Germany, Italy, and Spain.', 'role': 'Multirole fighter', 'gen': '4.5', 'diff': 'medium', 'img': 'typhoon.jpg'},
    {'name': 'Dassault Rafale', 'country': 'France', 'role': 'Multirole fighter', 'gen': '4.5', 'diff': 'medium', 'img':'rafale.jpg'},
    {'name': 'Dassault Mirage 2000', 'country': 'France', 'role': 'Multirole fighter', 'gen': '4th', 'diff': 'medium', 'img': 'mirage2000.jpg'},
    {'name': 'Dassault Mirage F1', 'country': 'France', 'role': 'Multirole fighter', 'gen': '3rd', 'diff': 'medium', 'img': 'miragef1.jpg'},
    {'name': 'Saab JAS 39 Gripen', 'country': 'Sweden', 'role': 'Multirole fighter', 'gen': '4.5', 'diff': 'medium', 'img':'gripen.jpg'},
    {'name': 'Panavia Tornado', 'country': 'Germany, Italy, UK, Saudi Arabia', 'role': 'Strike/ECR fighter', 'gen': '4th', 'diff': 'medium', 'img': 'tornado.jpg'},
    {'name': 'L-39 Albatros', 'country': 'Czechoslovakia', 'role': 'Jet trainer/ light attack', 'diff': 'medium', 'img': 'l39.jpg'},
    {'name': 'JF-17 Thunder', 'country': 'Pakistan/China', 'role': 'Light multirole', 'gen': '4th', 'diff': 'medium', 'img': 'jf17.jpg'},
]



score = 0
total = 0
current = None
answered = False
current_photo = None
MAX_QUESTIONS = 10
remaining_planes = []
quiz_start_time = 0.0
quiz_final_time = 0.0
timer_running = False

def start_quiz():
    global score, total, remaining_planes, quiz_start_time, quiz_final_time, timer_running
    score = 0
    total = 0
    quiz_final_time = 0.0
    remaining_planes = random.sample(aircraft_data, MAX_QUESTIONS)
    quiz_start_time = time.time()
    timer_running = True 
    next_question()

def next_question():
    global current, answered, current_photo, remaining_planes
    if not remaining_planes:
        return
    
    answered = False
    current = remaining_planes.pop()
    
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

    question_label.config(text=f'What aircraft is shown? ({total + 1}/ {MAX_QUESTIONS})')
    info_label.config(text='')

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
        feedback_label.config(text=f'CORRECT:{current['name']}', fg='#4CAF50')    
    else:
        feedback_label.config(text=f'WRONG, Correct answer: {current['name']}', fg='#f44336')
    info_label.config(
        text=f"Countrys: {current.get('country', '-')}  |  Role: {current.get('role', '-')}   |   Gen: {current.get('gen', '-')}"
    )
    if total >= MAX_QUESTIONS:
        global quiz_final_time, timer_running
        quiz_final_time = time.time() - quiz_start_time
        timer_running = False
        next_button.config(state='disabled')
        percent = int(score / total * 100)
        if score == total:
            question_label.config(
            text=f'Perfect {score} / {total}  |  Time: {quiz_final_time:.1f}s Valid'
        )
        else:
            question_label.config(
            text=f'Quiz Finished {score}/{total} ({percent}%)  |  Time: {quiz_final_time:.1f}s (only 10/10 counts)'
        )
    else:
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

subtitle = tk.Label(root, text='Military Aircraft Recognition', font=('Arial', 11), fg='#aaaaaa', bg='#1e1e1e')
subtitle.pack()

score_label = tk.Label(root, text='Score: 0 / 0', font=('Arial', 13, 'bold'), fg='#4CAF50', bg='#1e1e1e')
score_label.pack(pady=6)

timer_label = tk.Label(root, text='Time: 0.0s', font=('Arial', 12, 'bold'), fg= '#FFC107', bg='#1e1e1e')
timer_label.pack(pady=2)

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
info_label = tk.Label(root, text='', font=('Arial', 11), fg= '#cccccc', bg='#1e1e1e', wraplength=600)
info_label.pack(pady=4)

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

def update_timer_label():
    if timer_running:
        elapsed = time.time() - quiz_start_time
        timer_label.config(text=f'Time: {elapsed:.1f}s')
    elif quiz_final_time > 0:
        if score == total:
            timer_label.config(text=f'Time: {quiz_final_time:.1f}s ✓')
        else:
            timer_label.config(text=f'Time: {quiz_final_time:.1f}s X')
    root.after(100, update_timer_label)

update_timer_label()

root.mainloop()