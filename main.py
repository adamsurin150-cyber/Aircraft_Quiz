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
            
