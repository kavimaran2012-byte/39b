from tkinter import *
from tkinter import messagebox
root = Tk()
root.geometry("200x200")
def msg():
   messagebox.askquestion("Question Box", "Do you want to continue?")
   messagebox.showwarning("Alert", "Stop! Virus Found.")
button = Button(root,text="Scan for Virus", command = msg)
button.place(x=40, y=40)
root.mainloop()