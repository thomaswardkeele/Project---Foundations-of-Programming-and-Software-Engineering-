# Budget Tracker

## Project Overview

The Budget Tracker is a Python-based application designed to support users in managing their personal finances. It allows users to record income and expenditure, categorise transactions and view a summary of their financial position.

This project was developed as part of the Foundations of Programming and Software Engineering module (CSC-44102) at Keele University.

The application has been developed in two versions:

- Command Line Interface (CLI)
- Graphical User Interface (GUI)

Both versions provide the same core functionality but offer different methods of user interaction.

## Key Features

- Recording income and expenditure.
- Categorising financial transactions.
- Automatically recording transaction dates.
- Saving and retrieving data using a CSV file.
- Calculating total income and expenditure.
- Calculating remaining funds.
- Calculating expenditure by category.
- Sorting transactions by date.
- Input validation and error handling.
- Menu-based navigation.
- Demonstration mode containing pre-populated financial data.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Tkinter | Development of the graphical user interface |
| CSV | Persistent data storage |
| Datetime | Recording and sorting transaction dates |
| Pathlib | Managing file paths |
| StringIO | Capturing text output for the GUI |
| Contextlib | Redirecting command line output to the GUI |
| Git | Version control |
| GitHub | Repository hosting and development management |

## System Requirements

To run the Budget Tracker, users require:

- Python 3.
- A computer capable of running Python.
- Tkinter installed for the graphical version.
- A terminal or Python-compatible development environment.

The application uses Python standard library modules. Tkinter is included with most standard Python installations, although some operating systems may require it to be installed separately.

## Installation

1. Download or clone this GitHub repository.
2. Extract the files if downloaded as a ZIP folder.
3. Ensure Python 3 is installed.
4. Open a terminal within the project folder.
5. Follow the instructions below to run the preferred version of the application.

## Running the Command Line Interface (CLI)

To run the command line version, enter the following command into the terminal:

"python "budget_tracker.py"`

The command line version allows users to navigate through numbered menu options by entering the corresponding number.

The main menu provides the following options:

1. Add Income
2. Add Expense
3. View Budget Summary
4. Exit

Users can navigate through additional menus to categorise their transactions and enter financial amounts.

## Running the Graphical User Interface (GUI)

To run the graphical version, enter the following command into the terminal:

"python "GUI_BT.py"`

The graphical version was developed using Tkinter and allows users to interact with the application through buttons, input fields and graphical menus.

The GUI reuses the budget summary functionality from the command line version to maintain consistency between the calculations performed by both versions.

- CLI: `python budget_tracker.py`
- GUI: `python GUI_BT.py`

Income can be recorded under the following categories:

- Salary
- Other Income

Expenditure can be recorded under the following categories:

- Housing
- Personal
- Leisure
- Savings
- Other Expenses

Additional subcategories allow users to record transactions in greater detail.

## Data Storage

The application uses a CSV file named `budgettracker.csv` to store financial transactions.

Each transaction contains four fields:

| Field | Description |
|---|---|
| Amount | The numerical value of the transaction |
| Type | Whether the transaction is income or expenditure |
| Category | The category assigned to the transaction |
| Date | The date the transaction was recorded |

Data is stored persistently, allowing users to close the application and retrieve previously recorded transactions when the application is reopened.

## Demonstration Mode

A demonstration mode has been included for assessment purposes. This allows users to explore the functionality of the application using pre-populated example data.

The demo modes primary purpose is to demonistrate the date organisation functionality that is in the "View budgets by Income and Expenses" category as this would not be present in the normal version when testing for one day

## Testing

Testing was undertaken to assess the functionality of both the command line and graphical versions.

Testing focused on:

- Menu navigation.
- Valid and invalid numerical inputs.
- Input validation.
- Data storage and retrieval.
- Financial calculations.
- Transaction categorisation.
- Sorting transactions by date.
- Consistency between the CLI and GUI versions.

## Future Development

Potential improvements to the application include:

- Editing and deleting existing transactions.
- Filtering transactions by date.
- Monthly and annual budget summaries.
- Graphical representations of expenditure.
- Setting spending limits and savings targets.
- Customisable transaction categories.

## Other Files in the Repository

Please ignore the following files, as they do not form part of the final project:

- `Budget Tracker text based.py`
- `Budget Tracker.py`
- `base code for GUI.py`

These files were used during the development and testing stages of the application and have been retained as part of the project's development history.

To run the final versions of the application, please use the following commands:


## GenAI Acknowledgement

I acknowledge the use of ChatGPT (GPT-6.2, OpenAI, https://chatgpt.com/) to assist in generating and structuring this README file, in accordance with the Full GenAI Co-creation permitted for Assessment 2 of the CSC-44102 module.
