import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import random
import string
import pygame  

# Настройки музыки 
def play_music():
    pygame.mixer.init()
    try:
        pygame.mixer.music.load("music8bit.mp3")  
        pygame.mixer.music.play(-1)  # -1 = зациклено
        pygame.mixer.music.set_volume(0.5)
    except Exception as e:
        print("Музыка не загружена:", e)

# Генерация ключа 
def generate_key():
    def block():
        letters = random.sample(string.ascii_uppercase, 3)
        digits = random.sample(string.digits, 2)
        all_chars = letters + digits
        random.shuffle(all_chars)
        return ''.join(all_chars)

    key = '-'.join(block() for _ in range(3))
    key_entry.delete(0, tk.END)
    key_entry.insert(0, key)

# Анимация заголовка 
def animate_label():
    global color_phase
    r = int(128 + 127 * abs((color_phase % 200) - 100) / 100)  # от 128 до 255
    g = 0
    b = 0
    color = f"#{r:02x}{g:02x}{b:02x}"
    title_label.config(fg=color)
    color_phase += 5
    root.after(80, animate_label)

# Окно
root = tk.Tk()
root.title("The Witcher 3")
root.geometry("600x400")
root.resizable(False, False)

# Фон 
bg_image = Image.open("witcher_bg.jpg").resize((600, 400))
bg_photo = ImageTk.PhotoImage(bg_image)
bg_label = tk.Label(root, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)


# Рамка 
frame = tk.Frame(root, bg="black", bd=2)
frame.place(relx=0.5, rely=0.5, anchor="center")

# Заголовок
title_label = tk.Label(frame, text="The Witcher 3",
                       font=("Consolas", 13, "bold"),
                       fg="red", bg="black")
title_label.pack(pady=10)

# Поле для ключа
key_entry = tk.Entry(frame, font=("Consolas", 14), width=25, justify="center")
key_entry.pack(pady=10)

# Кнопка
style = ttk.Style()
style.configure("TButton", font=("Segoe UI", 12, "bold"), padding=6)
btn = ttk.Button(frame, text="Сгенерировать ключ", command=generate_key)
btn.pack(pady=10)

# Запуск анимации и музыки
color_phase = 0
animate_label()
play_music()

root.mainloop()
