import csv
from pathlib import Path
from datetime import date, datetime

BASE_DIR = Path(__file__).resolve().parent
CSV_FILE = BASE_DIR / "budgettracker.csv"
DEMO_CSV_FILE = BASE_DIR / "DEMO_CSV_FILE.csv"

demo_mode = False  
""" Global variable to track the selected mode (Normal or Demo)"""

#Saving data to CSV 

def savedata(amount, transaction_type ,category,):
    transaction_date = date.today().strftime("%d/%m/%Y")    

    with open(CSV_FILE, "a", newline="") as f:    
        writer = csv.writer(f)  
        writer.writerow([amount, transaction_type, category, transaction_date])  

"""list created with the amount of money inputted, type is sub category, category 2 is type of income/expense  and date"""


#This function is to display the budget summary. It calculates the total income, total expenses, and remaining funds based on the data in the CSV file. The results are printed to the console.

def budget_summary():
    incometotal = 0.0
    expensetotal = 0.0

    read = read_csv()

    for row in read:
            if len(row) < 2 or not row[0].strip():
                continue
            try:
                amount = float(row[0])
            except ValueError:
                continue

            transaction_type = row[1].strip().lower()

            if transaction_type == "income":
                incometotal += amount
            elif transaction_type == "expense":
                expensetotal += amount

            RF = incometotal - expensetotal

    print("       Budget Summary        ")  
        
    print("Total Income:     £" + str(f"{incometotal:.2f}"))
    print("Total Expenses:   £" + str(f"{expensetotal:.2f}"))
    print("")
    print("Remaining Funds:  £" + str(f"{RF:.2f}"))

#Function to sort the budget summary into income and expesenes seperately. The data is sorted by time in decending order.

def sort_summary():
    data = read_csv()
    data.sort(key=lambda x: datetime.strptime(x[3], "%d/%m/%Y"), reverse=True)
    #This is to read of relevant CSV and sort by date in decending order.

    print("\n            Income          ")
    for row in data:
        if row[1].lower() == "income":
            print(row[3], row[2], row[1], "£" + f"{float(row[0]):.2f}")

    sum_income = sum(float(row[0]) for row in data if row[1].lower() == "income")
    print("")
    print("Total Income: £" + f"{sum_income:.2f}")

    print("\n            Expenses           ")  
    for row in data:
        if row[1].lower() == "expense":
            print(row[3], row[2], row[1], "£" + f"{float(row[0]):.2f}")

    sum_expenses = sum(float(row[0]) for row in data if row[1].lower() == "expense")
    print("")
    print("Total Expenses: £" + f"{sum_expenses:.2f}")

#Normal mode/Demo mode switch. 

def select_mode():
    global demo_mode

    print("1 Normal Mode")
    print("2 Demo Mode")   

    mode_choice = input("Please Select a mode: ")
    if mode_choice == "1":
        demo_mode = False
    elif mode_choice == "2":
        demo_mode = True
    else:
        print("Please select a valid option. Enter 1 for Normal Mode or 2 for Demo Mode.")

"""This to change between demo mode and normal mode. In demo mode, the CSV file will be a prefilled CSV with sample data to test date and catergry sorting functionality.In Normal mode, data will only be present if entered on the tracker."""

#Reading CSV file to display data in the budget summary and sort summary functions.

def read_csv():
    data = []
    """Data is initialised as an empty list to store the data read from the CSV file."""


    if CSV_FILE.exists():
        with open(CSV_FILE, "r", newline="") as f:
            read = csv.reader(f)
            data = list(read)
    if demo_mode:
        
        with open(DEMO_CSV_FILE, "r", newline="") as f:
            read = csv.reader(f)
            data = list(read)

    return data

# Navigating through the first menu option. 

def first_menu():

        print("1 Add Income")
        print("2 Add Expense")
        print("3 View Budget Summary")
        print("4 View Budgets by Income and Expenses")
        print("5 Exit")


# Adding incomes by naviating through the second income menu option 

def income_1():
        print("Please first enter your income.")
        print("What type of income is this?")
        print("Please select an option from the menu below using the numbers 1 - 2. Press any other chracter to go back to the main menu")
        print("\n1 Income, \n2 Other")
       


        incomechoice = int(input(""))
        if incomechoice == 1:
            salary = float(input("Please enter the amount of your monthly salary: "))
            savedata(salary, "Income", "Salary")
            print(f"£{salary:.2f} has been added to your tracker. Please press a button to continue")

        elif incomechoice == 2:
            otherincome = float(input("Please enter the amount of your other income: "))
            savedata(otherincome, "Income", "Other Income")
            print(f"£{otherincome:.2f} has been added to your tracker. Please press a button to continue")
            
        else:
            print("Invalid option selected. Returning to main menu.")


def income_2():
        income_2 = int(input(""))
        
        if income_2 == 1:
            print("You have selected Add Income.")
            income_1()
        elif income_2 == 2:
            print("You have selected Add Expense.")
        elif income_2 == 3:
            print("You have selected View Budget Summary.")
        else:
            print("Invalid option selected. Please select a number between 1 - 3.")

# Introduction

def intro():

    print("Welcome to Budget Tracker!")
    select_mode()

    # Adding expenses by navigating through the second expense menu option

def expense1():

    print("1 House Utilities")
    print("2 Personal Expenses")
    print("3 Leisure")
    print("4 Savings")
    print("5 Other Expenses")

    expense_choice = input("")
    return expense_choice        


#Housing bill menu 

def housing_bills():

        print("What type of housing bill is this?")
        print("Please select an option from the menu below using the numbers between 1-6. ")
        print("\n1 Rent,\n2 Electricity,\n3 Gas, \n4 Council Tax, \n5 Water, \n6 Other ")

        housing_bills = int(input (""))

        if housing_bills == 1:
            print("You have selected Rent")
            rent = float(input("Please enter your Rent:"))
            savedata(rent, "Expense", "Rent")
            print(f"£{rent:.2f} has been added to your budget tracker." )

        elif housing_bills == 2:
            print ("You have selected Electricity.")
            electricity = float(input("Please enter the amount for your Electricity:"))
            savedata(electricity,"Expense","Electricity")
            print(f"£{electricity:.2f} has been added to your budget tracker.")

        elif housing_bills == 3:
            print ("You have selected Gas.")
            gas = float(input("Please enter the amount for your Gas:"))
            savedata(gas, "Expense", "Gas" )
            print(f"£{gas:.2f} has been added to your budget tracker.")

        elif housing_bills == 4:
            print ("You have selected Council Tax.")
            council_tax = float(input("Please enter the amount for your Council Tax:"))
            savedata(council_tax,"Expense", "Council Tax")
            print(f"£{council_tax:.2f} has been added to your budget tracker.")

        elif housing_bills == 5:
            print ("You have selected Water.")
            water = float(input("Please enter the amount for your Water:"))
            savedata(water, "Expense", "Water")
            print(f"£{water:.2f} has been added to your budget tracker.")

        elif housing_bills == 6:
            print ("You have selected Other.")
            otherh = float(input("Please enter the amount for your another type of Housing Bill:"))
            savedata(otherh, "Expense", "Other Housing Bill")
            print(f"£{otherh:.2f} has been added to your budget tracker.")

        else:
            print("Invalid option selected. Please select a number between 1 - 6")


    #Personal bill menu 

def personal_bills():

        print("What type of personal bill is this?")
        print("Please select an option from the menu below using the numbers")
        print("\n1 Phone, \n2 Fuel, \n3 Subscriptions, \n4 Food \n5 Other")

        personal_bills = int(input(""))

        if personal_bills == 1:
            print("You have selected phone.")
            phone = float(input("Please enter the amount of your phone bill: "))
            savedata(phone,"Expense", "Phone")
            print(f"£{phone:.2f} has been added to your budget tracker.")
        elif personal_bills == 2:
            print("You have selected fuel.")
            fuel = float(input("Please enter the amount of your fuel expenses: "))
            savedata(fuel, "Expense", "Fuel")
            print(f"£{fuel:.2f} has been added to your budget tracker.")
        elif personal_bills == 3:
            print("You have selected subscriptions.")
            subscriptions = float(input("Please enter the amount of your subscriptions: "))
            savedata(subscriptions, "Expense", "Subscrptions")
            print(f"£{subscriptions:.2f} has been added to your budget tracker.")
        elif personal_bills == 4:
            print("You have selected food.")
            food = float(input("Please enter the amount of your food expenses: "))
            savedata(food, "Expense", "Food")
            print(f"£{food:.2f} has been added to your budget tracker.")
        elif personal_bills == 5:
            print ("You have selected other.")
            otherp = float(input("Please enter the amount for your Other Personal Bills."))
            savedata(otherp, "Expense", "Other Personal Bills")
            print(f"£{otherp:.2f} has been added to your budget tracker.")
                
        else :

            print("Invalid option selected. Please select a number between 1 - 5")

    #Leisure bill menu 

def leisure_bills():

        print("What type of leisure bill is this?")
        print("Please select an option from the menu below using the numbers between 1-4")
        print("\n1 Eating/Drinking out, \n2 Clothes, \n3 Hobbies, \n4 Other")

        leisure_bills = int(input(""))

        if leisure_bills == 1:
            print("You have selected Entertaintment")
            entertaintment = float(input("Please enter the amount of your entertaintment expenses: "))
            savedata(entertaintment, "Expense", "Entertainment")
            print(f"£{entertaintment:.2f} has been added to your budget tracker.")
        elif leisure_bills == 2:
            print("You have selected Clothes")
            clothes = float(input("Please enter the amount of your clothes expenses: "))
            savedata(clothes, "Expense", "Clothes")
            print(f"£{clothes:.2f} has been added to your budget tracker.")
        elif leisure_bills == 3:
            print("You have selected Hobbies")
            hobbies = float(input("Please enter the amount of your hobbies expenses: "))
            savedata(hobbies,"Expense" , "Hobbies")
            print(f"£{hobbies:.2f} has been added to your budget tracker.")
        elif leisure_bills == 4:
            print("You have selected Other")
            otherl = float(input("Please enter the amount of any other expenses: "))
            savedata(otherl, "Expense", "Other Leisure" )
            print(f"£{otherl:.2f} has been added to your budget tracker.")
        else:
            print("Invalid option selected. Please select a number between 1 - 4")

#savingsmenu
          
def savings():
        print("You have selected savings.")
        savings = float(input("Please enter the amount of your savings: "))
        savedata(savings, "Expense" ,"savings")
        print(f"£{savings:.2f} has been put into Savings")

#other expense menu

def otherexpense():
        print ("You have selected other expenses.")
        others = float(input("Please enter what other expenses you have: "))
        savedata(others, "Expense", "Other Expense")
        print(f"£{others:.2f} has been put into Other Expenses")

        
        
#Navigation menu
if __name__ == "__main__":
    intro()

    while True:
        print("")
        first_menu()

        menu = input("")

        if menu == "1":
            income_1()
        elif menu == "2":
            expense_choice = expense1()
            
            if expense_choice == "1":
                housing_bills()
            elif expense_choice == "2":
                personal_bills() 
            elif expense_choice == "3":
                leisure_bills()  
            elif expense_choice == "4":
                savings()
            else:
                print("Returning to main menu")
                continue

        elif menu == "3":
            budget_summary()

        elif menu == "4":
            sort_summary()

        elif menu == "5":
            print("You have exited Budget Tracker!")
            break

#I have used Gen AI for the purposes of checking and my reviewing work in this assessment.