import tkinter as tk
from logic import generate_password

def generate():
    length = int(entry.get())
    password = generate_password(length)
    result.set(password)

root = tk.Tk()
root.title("Password Generator")

tk.Label(root, text="Enter Password Length").pack()

entry = tk.Entry(root)
entry.pack()

result = tk.StringVar()

tk.Button(root, text="Generate", command=generate).pack()

tk.Label(root, textvariable=result).pack()

root.mainloop()
