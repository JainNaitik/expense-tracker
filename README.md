# Smart Expense Tracker

A modern, graphical expense tracking application written in Python.

## Features
- **User Authentication**: Create an account and securely log in. Each user's expenses are tracked independently.
- **Graphical Interface**: Built using `tkinter`, featuring a clean, responsive layout and (optional) modern styling via `ttkbootstrap`.
- **Expense Management**: Easily add, delete, and view expenses with filter and search functionalities.
- **Data Visualization**: Generate and save pie charts and line graphs of your expenses by category or month using `matplotlib`.
- **Data Portability**: Export your expenses to CSV, or import previous CSV records seamlessly.
- **CLI Fallback**: Includes a command-line interface fallback in case the GUI cannot be launched.

## Requirements
- Python 3.8+
- `matplotlib`
- `ttkbootstrap` (Optional, but highly recommended for the modern theme)

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/JainNaitik/expense-tracker.git
   cd expense-tracker
   ```

2. Install the required dependencies:
   ```bash
   pip install matplotlib ttkbootstrap
   ```

## Usage

Simply run the main python file to launch the application:
```bash
python expense_tracker.py
```

## Data Storage
Your data is securely stored locally in CSV format. 
- User credentials are saved in `users.csv`.
- Each user's expenses are saved in their respective `expenses_{username}.csv` file.
