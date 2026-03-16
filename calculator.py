import tkinter as tk
from tkinter import *
import math
import speech_recognition as sr
import pyttsx3

# ---------------- VOICE ENGINE ----------------
engine = pyttsx3.init()
engine.setProperty('rate', 160)

def speak(text):
    engine.stop()
    engine.say(text)
    engine.runAndWait()

# ---------------- WINDOW ----------------
root = Tk()
root.title("ALGONIVE CASIO Scientific Calculator")
root.geometry("550x750")
root.configure(bg="#bfbfbf")
root.resizable(False, False)

# ---------------- DISPLAY ----------------
display = Entry(root,
                font=("Consolas", 24, "bold"),
                bd=10,
                relief=RIDGE,
                justify="right",
                bg="#1c1c1c",
                fg="#00ff66",
                insertbackground="white")
display.pack(fill=BOTH, ipadx=8, ipady=25, padx=15, pady=15)

# ---------------- CALCULATE ----------------
def calculate():
    try:
        expression = display.get()

        result = eval(expression, {
            "__builtins__": None,
            "sin": lambda x: math.sin(math.radians(float(x))),
            "cos": lambda x: math.cos(math.radians(float(x))),
            "tan": lambda x: math.tan(math.radians(float(x))),
            "sqrt": math.sqrt,
            "log": math.log10,
            "ln": math.log,
            "factorial": math.factorial,
            "pi": math.pi,
            "e": math.e
        })

        display.delete(0, END)
        display.insert(END, result)
        speak(f"The answer is {result}")

    except:
        display.delete(0, END)
        display.insert(END, "Error")
        speak("Error")

def click(value):
    display.insert(END, value)

def clear():
    display.delete(0, END)

# ---------------- VOICE ----------------
def voice_input():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        display.delete(0, END)
        display.insert(END, "Listening...")
        root.update()

        try:
            audio = recognizer.listen(source)
            text = recognizer.recognize_google(audio).lower()

            text = text.replace("plus", "+")
            text = text.replace("minus", "-")
            text = text.replace("multiply", "*")
            text = text.replace("multiplied by", "*")
            text = text.replace("into", "*")
            text = text.replace("x", "*")
            text = text.replace("divided by", "/")
            text = text.replace("power", "**")

            if text.startswith("sin"):
                number = text.replace("sin", "").strip()
                text = f"sin({number})"
            elif text.startswith("cos"):
                number = text.replace("cos", "").strip()
                text = f"cos({number})"
            elif text.startswith("tan"):
                number = text.replace("tan", "").strip()
                text = f"tan({number})"
            elif text.startswith("square root"):
                number = text.replace("square root", "").strip()
                text = f"sqrt({number})"
            elif "factorial" in text:
                number = text.replace("factorial", "").strip()
                text = f"factorial({number})"

            display.delete(0, END)
            display.insert(END, text)

            calculate()

        except:
            display.delete(0, END)
            display.insert(END, "Voice Error")
            speak("Voice error")

# ---------------- BUTTON STYLE ----------------
def create_button(text, row, col, bg, fg="white", cmd=None):
    Button(button_frame,
           text=text,
           width=6,
           height=2,
           font=("Arial", 14, "bold"),
           bg=bg,
           fg=fg,
           activebackground="#888888",
           command=cmd if cmd else lambda: click(text)
           ).grid(row=row, column=col, padx=4, pady=4)

button_frame = Frame(root, bg="#bfbfbf")
button_frame.pack()

# -------- ROW 0 (Scientific) --------
create_button("sin", 0, 0, "#4d79ff")
create_button("cos", 0, 1, "#4d79ff")
create_button("tan", 0, 2, "#4d79ff")
create_button("log", 0, 3, "#4d79ff")
create_button("ln", 0, 4, "#4d79ff")

# -------- ROW 1 --------
create_button("√", 1, 0, "#4d79ff", cmd=lambda: click("sqrt("))
create_button("x²", 1, 1, "#4d79ff", cmd=lambda: click("**2"))
create_button("xʸ", 1, 2, "#4d79ff", cmd=lambda: click("**"))
create_button("π", 1, 3, "#4d79ff", cmd=lambda: click("pi"))
create_button("e", 1, 4, "#4d79ff")

# -------- ROW 2 --------
create_button("7", 2, 0, "#333333")
create_button("8", 2, 1, "#333333")
create_button("9", 2, 2, "#333333")
create_button("/", 2, 3, "#ff9933")
create_button("C", 2, 4, "#cc0000", cmd=clear)

# -------- ROW 3 --------
create_button("4", 3, 0, "#333333")
create_button("5", 3, 1, "#333333")
create_button("6", 3, 2, "#333333")
create_button("*", 3, 3, "#ff9933")
create_button("!", 3, 4, "#4d79ff", cmd=lambda: click("factorial("))

# -------- ROW 4 --------
create_button("1", 4, 0, "#333333")
create_button("2", 4, 1, "#333333")
create_button("3", 4, 2, "#333333")
create_button("-", 4, 3, "#ff9933")
create_button("(", 4, 4, "#666666")

# -------- ROW 5 --------
create_button("0", 5, 0, "#333333")
create_button(".", 5, 1, "#333333")
create_button(")", 5, 2, "#666666")
create_button("+", 5, 3, "#ff9933")
create_button("=", 5, 4, "#00b300", cmd=calculate)

# -------- VOICE BUTTON --------
Button(root,
       text="🎤 VOICE INPUT",
       font=("Arial", 16, "bold"),
       bg="#0066cc",
       fg="white",
       height=2,
       command=voice_input).pack(fill=BOTH, padx=20, pady=15)

root.mainloop()