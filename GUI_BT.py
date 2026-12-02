import csv
import io
import os
import tkinter as tk
from datetime import date
from unicodedata import category

from budget_tracker import(
    savedata, budget_summary as viewbudget
)
from tkinter import messagebox
from contextlib import redirect_stdout






CSV_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "budgettracker.csv"
)
print(CSV_FILE)

def savedata(amount, transaction_type, category):

    transaction_date = date.today().strftime("%d/%m/%Y") # copied from budget_tracker.py

    with open(CSV_FILE, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            amount,
            transaction_type,
            category,
            transaction_date
        ])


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
    tk.Button(
        root,
        text=text,
        font=("Arial", 12),
        width=25,
        command=function
    ).pack(pady=5)

#main menu

def menu_1():
    menuclear()

    heading("Welcome to Budget Tracker")

    button("Add Income", income1_gui)
    button("Add Expense", expense1_gui)
    button("View Budget Summary", budget_summary)
    button("Exit", root.destroy)

def income1_gui():
    menuclear()

    heading("What type of income is this?")

    button("Salary",
           lambda: amount_input("Income", "Salary", income1_gui))

    button("Other Income",
           lambda: amount_input("Income", "Other Income", income1_gui))

    button("Back", menu_1)

#Expense Menu 

def expense1_gui():
    menuclear()

    heading("What type of Expense is this?")

    button("House Utilities", housing_bills)
    button("Personal Expenses", personal_bills)
    button("Leisure", leisure_bills)
    button("Savings", savings_menu)

    button ("Back", menu_1)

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

    button ("Back", expense1_gui)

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
    menuclear()

    heading ("leisure_bills")

    button("Eating/ Drinking Out",
           lambda:amount_input("Expense", "Entertainment", leisure_bills))
    button("Clothes",
               lambda:amount_input("Expense", "Clothes", leisure_bills))
    button("Hobbies",
               lambda:amount_input("Expense", "Hobbies", leisure_bills))
    button("Other",
               lambda:amount_input("Expense", "Other", leisure_bills))

    button("Back", expense1_gui)

#Savings Menu

def savings_menu():
    amount_input("Expense", "Savings", expense1_gui, True)

#Other Expense Menu

def otherexpense_menu():
    amount_input("Expense", "Other Expense", expense1_gui, True)
    
#Amount input screen

def amount_input(transaction_type, category, back_menu, comments=False):
    menuclear()

    heading(category.title())

    tk.Label(
        root,
        text="Enter the amount of the {}:".format(transaction_type.lower()),
        font=("Arial", 12)
    ).pack(pady=5)

    amount_box = tk.Entry(root, font=("Arial", 12))
    amount_box.pack(pady=5)
    amount_box.focus()

    comments_box = None
    if comments:
        tk.Label(
            root,
            text="Enter any comments for this transaction:",
            font=("Arial", 12)
        ).pack(pady=5)

        comments_box = tk.Entry(root, font=("Arial", 12))
        comments_box.pack(pady=5)

    # Saving the entered amount and comments to a CSV file
    def save():
        amount_text = amount_box.get()

        if amount_text.replace(".", "", 1).isdecimal():
            amount = float(amount_text)

            if amount > 0:
                savedata(amount, transaction_type, category)

                confirmation = (
                    f"£{amount:.2f} has been added to your "
                    f"{category.lower()} {transaction_type.lower()}."
                )

                if comments_box is not None:
                    comment = comments_box.get()
                    if comment:
                        confirmation += f"\nComment: {comment}"

                messagebox.showinfo("Success", confirmation)
                amount_box.delete(0, tk.END)
                back_menu()
                return

        messagebox.showerror(
            "Invalid Input",
            "Please enter a valid amount greater than 0."
        )

    button("Save", save)
    button("Back", back_menu)
    button("Main Menu", menu_1)

def budget_summary():
    menuclear()

    heading("Budget Summary")

    output = io.StringIO()

    with redirect_stdout(output):
        result = viewbudget()

    summary = output.getvalue()

    if not summary and result is not None:
        summary = str(result)

    summary_box = tk.Text(
        root,
        height=12,
        width=50,
        font=("Arial", 11)
    )

    summary_box.pack(pady=10)
    summary_box.insert(tk.END, summary)
    summary_box.config(state="disabled")

    button("Back", menu_1)



menu_1()
    
root.mainloop()