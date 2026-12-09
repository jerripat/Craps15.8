import tkinter as tk

import main


splash = tk.Tk()
splash.title("Splash")
splash.geometry("300x200")
splash.configure(bg="green")

tk.Label(
    splash,
    text="Welcome to my Casino",
    fg="white",
    bg="green",
    font=("Helvetica", 16, "bold"),
).pack(pady=20)


def main_window():
    splash.destroy()
    main.main()


splash.after(3000, main_window)
splash.mainloop()