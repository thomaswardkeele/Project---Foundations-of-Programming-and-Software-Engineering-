import tkinter as tk
from tkinter import messagebox
import csv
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

#Expense Menu 

def expense1_gui():
    menuclear()

    heading("What type of Expense is this?")

    button("House Utilities", housing bills)
    button("Personal Expenses", personalexpenses)
    button("Leisure", leisure)
    button("Savings", savings)

    button ("Back", first_menu)

#Housing Bills 

def housing_bills():
    menuclear()

    heading("What type of housing bill is this?")

    button ("Rent", 
        lambda: amount_input("Expense", "Rent", housing_bills))
    button("Electricity",
        lambda: amount_input("Expense", "Electricity", housing_bills))
    button("Gas",
        lambda: amount_input("Expense", "Gas", housing_bills))
    button("Council Tax",
        lambda: amount_input("Expense", "Council",housing_bills))
    button("Water",
        lambda: amount_input("Expense", "Council", housing_bills))
    button("Other Expense",
        lambda: amount_input("Expense","Rent", housing_bills))   

    button ("Back", expense1)

#Personal Bills

def personal_bills():
    menuclear()

    heading("Personal Expenses")

    button("Phone",
           lambda: amount_input("Expense", "Phone", personal_bills))
    button("Fuel",
            lambda: amount_input("Expense", "Fuel", personal_bills))
    button("Subscrption",
           lambda: amount_input("Expense", "Subscription", personal_bills))
    button("Food",
           lambda: amount_input("Expense", "Food", personal_bills))
    button("Other",
               lambda: amount_input("Expense", "Other Personal Bills", personal_bills))

    button("Back", expense1_gui)

#Leisure Bills

def leisure_bills():
    menuclear():


    




    
root.mainloop()
