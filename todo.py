from tkinter import *

root = Tk()
root.title("To Do List")
root.geometry("300x400")

Label(root, text="Name: Dhanshree Tembhe").pack()
Label(root, text="Roll No: 26").pack()
Label(root, text="TO DO LIST", font=("Arial", 16, "bold")).pack()

entry = Entry(root, width=25)
entry.pack(pady=10)

listbox = Listbox(root, width=30, height=10)
listbox.pack()

def add_task():
    t = entry.get()
    if t != "":
        listbox.insert(END, t)
        entry.delete(0, END)

def delete_task():
    s = listbox.curselection()
    if s:
        listbox.delete(s[0])

Button(root, text="Add Task", command=add_task).pack(pady=5)
Button(root, text="Delete Task", command=delete_task).pack(pady=5)
Label(root, text="Thank You").pack(pady=10)

root.mainloop()
