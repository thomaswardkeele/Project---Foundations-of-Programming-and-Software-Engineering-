import tkinter as tk
from tkinter import messagebox
import csv
import os
import math

from budget_tracker import(
    income_1,
    expense1,
    budget_summary


)

#main window
root = tk.Tk()
root.geometry("350x350")
root.title("Budget Tracker")

#clearing a preivous menu

def menuclear():    
    for widget in root.winfo_children():
        widget.destroy()

#creating headings

def heading(text):
    tk.Label(root, text=text, font=("Arial", 16)).pack(pady=15)

#creating buttons

def button(text,function):
    tk.Button
    (   root,
        text = text
        font = ("Arial, 12"),
        width=25
        command = function 
    ).pack (pady = 5)

#main menu

def menu_1():
    menuclear()

    heading("Welcome to Budget Tracker")

    button("Add Income" , income_1)
    button("Add Expense", expense1)  
    button("View Budget Summary", budget_summary )         
    button("Exit", root.destory)

def income1_gui():
    menuclear()

    heading("what type of income is this?")

    button("Salary" , 
           lambda: amount_input("Income","Salary", income_1))
    button ("Other Income",
            lambda: amount_input("Income", "Salary", income_1))
    button ("Back", first_menu)
    
            

root.mainloop()
