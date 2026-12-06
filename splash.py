from tkinter import *
import main
from datetime import datetime
splash_route = Tk()
splash_route.title("Splash")
splash_route.geometry("300x200")
splash_route.configure(background="green")
splash_label = Label(splash_route, text="Welcome to my Casino",fg="white",bg="green",font=("Helvetica", 16, "bold"))
splash_label.pack(pady=20)


def main_window():
    splash_route.destroy()
    root = Tk()
    root.title("Splash")
    root.geometry("500x500")


splash_route.after(3000, main.main)







mainloop()



