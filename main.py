# imports the necessary libraries
import os
import tkinter
import pathlib
import shutil

# import from some necessary libraries
from pathlib import Path
from tkinter import filedialog
from PIL import Image, ImageTk

# idk what it does bro but we are still coding
wallpaper = Path('Backgrounds')
wallpaper.mkdir(parents=True, exist_ok=True)

# create a fuction upload thatr does not accept arguments (finnaly i know this!! :) ) xD
def upload():
    files = filedialog.askopenfilenames()
    for file in files:
        shutil.copy(file, wallpaper)