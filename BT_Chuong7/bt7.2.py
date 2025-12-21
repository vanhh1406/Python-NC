from tkinter import * 

window = Tk() 
window.title("Welcome to DHKL18A1HN") 

lbl = Label(window, text="Hello", font=("Arial Bold", 50))

window.geometry('350x80') 

lbl.grid(column=0, row=0) 
window.mainloop()