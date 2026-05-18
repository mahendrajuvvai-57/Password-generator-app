import tkinter as tk
from tkinter import messagebox
import random
import string
import re
import csv
from datetime import datetime

BG_COLOR = "#1e1e2f"
FRAME_COLOR = "#2c2c3e"
BTN_COLOR = "#4CAF50"
CHECK_COLOR = "#3a3a4f"
TEXT_COLOR = "white"

def generate_password():
    try:
        length = int(length_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Enter valid length!")
        return

    characters = ""
    if var_upper.get():
        characters += string.ascii_uppercase
    if var_lower.get():
        characters += string.ascii_lowercase
    if var_digit.get():
        characters += string.digits
    if var_symbol.get():
        characters += string.punctuation

    if characters == "":
        messagebox.showerror("Error", "Select at least one option!")
        return

    password = ''.join(random.choice(characters) for _ in range(length))
    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)

    check_strength(password)

def check_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1
    if re.search("[a-z]", password):
        score += 1
    if re.search("[A-Z]", password):
        score += 1
    if re.search("[0-9]", password):
        score += 1
    if re.search("[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1

    if score <= 2:
        strength_label.config(text="Weak", fg="red")
    elif score <= 4:
        strength_label.config(text="Medium", fg="orange")
    else:
        strength_label.config(text="Strong", fg="#00ff99")

def check_manual_password():
    pwd = manual_entry.get()
    if pwd == "":
        messagebox.showerror("Error", "Enter password!")
        return
    check_strength(pwd)

def save_password():
    pwd = password_entry.get()
    if pwd == "":
        messagebox.showerror("Error", "Generate password first!")
        return

    with open("passwords.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([datetime.now(), pwd])

    messagebox.showinfo("Saved", "Password saved successfully!")

root = tk.Tk()
root.title("Secure Password Studio")
root.geometry("500x600")
root.config(bg=BG_COLOR)
root.resizable(False, False)

title = tk.Label(root, text="🔐 Secure Password Studio",
                 bg=BG_COLOR, fg="#00ffcc",
                 font=("Arial", 18, "bold"))
title.pack(pady=15)

gen_frame = tk.Frame(root, bg=FRAME_COLOR, bd=2, relief="ridge")
gen_frame.pack(pady=10, padx=20, fill="x")

tk.Label(gen_frame, text="Password Length",
         bg=FRAME_COLOR, fg=TEXT_COLOR).pack(pady=5)

length_entry = tk.Entry(gen_frame, justify="center")
length_entry.pack(pady=5)
length_entry.insert(0, "12")

var_upper = tk.BooleanVar(value=True)
var_lower = tk.BooleanVar(value=True)
var_digit = tk.BooleanVar(value=True)
var_symbol = tk.BooleanVar(value=True)

tk.Checkbutton(gen_frame, text="Uppercase", variable=var_upper,
               bg=CHECK_COLOR, fg=TEXT_COLOR,
               selectcolor=FRAME_COLOR).pack(pady=2)

tk.Checkbutton(gen_frame, text="Lowercase", variable=var_lower,
               bg=CHECK_COLOR, fg=TEXT_COLOR,
               selectcolor=FRAME_COLOR).pack(pady=2)

tk.Checkbutton(gen_frame, text="Numbers", variable=var_digit,
               bg=CHECK_COLOR, fg=TEXT_COLOR,
               selectcolor=FRAME_COLOR).pack(pady=2)

tk.Checkbutton(gen_frame, text="Symbols", variable=var_symbol,
               bg=CHECK_COLOR, fg=TEXT_COLOR,
               selectcolor=FRAME_COLOR).pack(pady=2)

tk.Button(gen_frame, text="Generate Password",
          bg=BTN_COLOR, fg="white",
          command=generate_password).pack(pady=10)

password_entry = tk.Entry(gen_frame, width=35, justify="center")
password_entry.pack(pady=5)

strength_label = tk.Label(gen_frame, text="Strength",
                          bg=FRAME_COLOR, fg="white",
                          font=("Arial", 12, "bold"))
strength_label.pack(pady=5)

tk.Button(gen_frame, text="Save Password",
          bg="#2196F3", fg="white",
          command=save_password).pack(pady=10)

manual_frame = tk.Frame(root, bg=FRAME_COLOR, bd=2, relief="ridge")
manual_frame.pack(pady=20, padx=20, fill="x")

tk.Label(manual_frame, text="Check Your Own Password",
         bg=FRAME_COLOR, fg="#ffcc00",
         font=("Arial", 12, "bold")).pack(pady=10)

manual_entry = tk.Entry(manual_frame, width=35, justify="center")
manual_entry.pack(pady=5)

tk.Button(manual_frame, text="Check Strength",
          bg="#ff5722", fg="white",
          command=check_manual_password).pack(pady=10)

root.mainloop()
