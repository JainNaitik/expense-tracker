"""
Smart Expense Tracker  # Docstring describing the application
File: expense_tracker.py  # File name
No names/credits included.  # No author credits
Dependencies: Python 3.8+, matplotlib  # Required dependencies
Run: python expense_tracker.py  # How to run the file
Data file: expenses.csv (created automatically)  # Data file info
"""
import csv  # CSV module for reading/writing CSV files
import os  # OS module for file path operations
import datetime  # For date and time handling
import tkinter as tk  # Tkinter for GUI
from tkinter import ttk, messagebox, filedialog  # Tkinter widgets and dialogs
import matplotlib  # matplotlib for plotting
matplotlib.use("TkAgg")  # Use TkAgg backend for matplotlib
from matplotlib import style  # Import style for matplotlib (not used)
import matplotlib.pyplot as plt  # pyplot for plotting
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg  # Embed matplotlib in Tkinter
from collections import defaultdict  # For default dictionary usage

DATAFILE = "expenses.csv"  # Default data file name
FIELDNAMES = ["id", "date", "category", "amount", "description"]  # CSV field names
USERS_FILE = "users.csv"

def ensure_datafile():
   if not os.path.exists(DATAFILE):  # Check if the data file exists
       with open(DATAFILE, "w", newline='') as f:  # Create the file if missing
           writer = csv.DictWriter(f, fieldnames=FIELDNAMES)  # DictWriter with fieldnames
           writer.writeheader()  # Write header row

def ensure_users_file():
    if not os.path.exists(USERS_FILE):
        with open(USERS_FILE, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["username", "password"])
            writer.writeheader()

def load_users():
    ensure_users_file()
    with open(USERS_FILE, newline="") as f:
        return list(csv.DictReader(f))

def save_user(username, password):
    users = load_users()
    users.append({"username": username, "password": password})
    with open(USERS_FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["username", "password"])
        writer.writeheader()
        writer.writerows(users)

def load_expenses():
   ensure_datafile()  # Make sure the data file exists
   rows = []  # List to store rows
   with open(DATAFILE, newline='') as f:  # Open the data file
       reader = csv.DictReader(f)  # Read as dictionary
       for r in reader:  # For each row
           try:
               r['amount'] = float(r['amount'])  # Convert amount to float
           except:
               r['amount'] = 0.0  # Default to 0.0 if conversion fails
           rows.append(r)  # Add row to list
   return rows  # Return list of expense rows

def save_expenses(rows):
   with open(DATAFILE, "w", newline='') as f:  # Open data file for writing
       writer = csv.DictWriter(f, fieldnames=FIELDNAMES)  # DictWriter for CSV
       writer.writeheader()  # Write header row
       for r in rows:  # For each row
           writer.writerow({
               "id": r["id"],  # Write id field
               "date": r["date"],  # Write date field
               "category": r["category"],  # Write category field
               "amount": r["amount"],  # Write amount field
               "description": r["description"]  # Write description field
           })

def next_id(rows):
   if not rows:  # If no rows, start at 1
       return "1"
   return str(max(int(r["id"]) for r in rows if r["id"].isdigit()) + 1)  # Get max id, increment

def add_expense_record(date_str, category, amount, description):
   rows = load_expenses()  # Load current expenses
   rid = next_id(rows)  # Get next available id
   rows.append({"id": rid, "date": date_str, "category": category, "amount": float(amount), "description": description})  # Add new expense
   save_expenses(rows)  # Save updated list
   return rid  # Return new id

def delete_expense_record(rid):
   rows = load_expenses()  # Load all expenses
   rows = [r for r in rows if r["id"] != str(rid)]  # Remove record by id
   save_expenses(rows)  # Save updated list

def get_monthly_summary():
   rows = load_expenses()  # Load all expenses
   summary = defaultdict(float)  # Dict for monthly totals
   for r in rows:
       try:
           dt = datetime.datetime.strptime(r["date"], "%Y-%m-%d")  # Parse date
       except:
           continue  # Skip if date invalid
       key = f"{dt.year}-{dt.month:02d}"  # Format year-month
       summary[key] += float(r["amount"])  # Add amount to month
   # sort by key
   return dict(sorted(summary.items()))  # Return sorted summary

def get_category_summary():
   rows = load_expenses()  # Load all expenses
   summary = defaultdict(float)  # Dict for category totals
   for r in rows:
       summary[r["category"]] += float(r["amount"])  # Add amount to category
   return dict(sorted(summary.items(), key=lambda x: x[1], reverse=True))  # Return sorted by amount desc

# -------------------- GUI --------------------
import tkinter.font as tkfont  # For font configuration in Tkinter

# Try using ttkbootstrap (modern, colorful themes). Fallback to custom ttk styling.
try:
    import importlib  # For dynamic import of ttkbootstrap
    tb = importlib.import_module("ttkbootstrap")  # Try to import ttkbootstrap for modern themes
    TB_AVAILABLE = True  # Flag if ttkbootstrap is available
    TB_THEME = "minty"   # Theme to use if available
except ModuleNotFoundError:
    tb = None  # ttkbootstrap not available
    TB_AVAILABLE = False  # Flag not available
    TB_THEME = None  # No theme

# ----------- Login Window -----------
class LoginWindow:
    def __init__(self, root, on_success):
        self.root = root
        self.on_success = on_success
        self.root.title("Welcome - Smart Expense Tracker")
        self.root.geometry("900x600")
        self.root.minsize(700, 450)
        self.root.rowconfigure(0, weight=1)
        self.root.columnconfigure(0, weight=1)

        # Main background frame
        main_frame = ttk.Frame(root, style="Main.TFrame" if not TB_AVAILABLE else "")
        main_frame.grid(row=0, column=0, sticky="nsew")
        main_frame.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)

        # Style configuration
        if not TB_AVAILABLE:
            try:
                s = ttk.Style()
                s.theme_use('clam')
                s.configure("Main.TFrame", background="#e0f2fe")
                s.configure("Card.TFrame", background="#ffffff")
                s.configure("Login.TLabel", background="#ffffff", foreground="#0f172a", font=("Segoe UI", 11))
                s.configure("Login.Title.TLabel", background="#ffffff", foreground="#0f172a", font=("Segoe UI", 26, "bold"))
                s.configure("Login.Subtitle.TLabel", background="#ffffff", foreground="#64748b", font=("Segoe UI", 11))
                s.configure("Login.TButton", foreground="#ffffff", background="#0ea5e9", padding=10, font=("Segoe UI", 11, "bold"))
                s.map("Login.TButton", background=[("active", "#0284c7")])
                s.configure("Link.TButton", foreground="#0ea5e9", background="#ffffff", font=("Segoe UI", 10, "underline"), borderwidth=0, padding=0)
                s.map("Link.TButton", foreground=[("active", "#0284c7")])
                card_style = "Card.TFrame"
            except Exception:
                card_style = ""
        else:
            card_style = ""

        # Center card
        card = ttk.Frame(main_frame, padding=(40, 50), style=card_style)
        card.grid(row=0, column=0)

        header = ttk.Label(
            card,
            text="Smart Expense Tracker",
            style="Login.Title.TLabel" if not TB_AVAILABLE else "primary.TLabel",
            font=("Segoe UI", 26, "bold") if TB_AVAILABLE else None,
            anchor="center"
        )
        header.grid(row=0, column=0, columnspan=2, pady=(0, 5))

        subtitle = ttk.Label(
            card,
            text="Sign in to manage your finances seamlessly",
            style="Login.Subtitle.TLabel" if not TB_AVAILABLE else "secondary.TLabel",
            font=("Segoe UI", 11) if TB_AVAILABLE else None,
            anchor="center"
        )
        subtitle.grid(row=1, column=0, columnspan=2, pady=(0, 35))

        # Username
        ttk.Label(card, text="Username", style="Login.TLabel" if not TB_AVAILABLE else "", font=("Segoe UI", 10, "bold") if TB_AVAILABLE else None).grid(row=2, column=0, sticky="w", pady=(0, 5), columnspan=2)
        self.username_var = tk.StringVar()
        user_entry = ttk.Entry(card, textvariable=self.username_var, width=35, font=("Segoe UI", 11))
        user_entry.grid(row=3, column=0, columnspan=2, pady=(0, 20), ipady=4)

        # Password
        ttk.Label(card, text="Password", style="Login.TLabel" if not TB_AVAILABLE else "", font=("Segoe UI", 10, "bold") if TB_AVAILABLE else None).grid(row=4, column=0, sticky="w", pady=(0, 5), columnspan=2)
        self.password_var = tk.StringVar()
        pass_entry = ttk.Entry(card, textvariable=self.password_var, show="*", width=35, font=("Segoe UI", 11))
        pass_entry.grid(row=5, column=0, columnspan=2, pady=(0, 30), ipady=4)

        # Login button
        ttk.Button(
            card, text="Login",
            command=self.login,
            style="Login.TButton" if not TB_AVAILABLE else "primary.TButton",
            width=33
        ).grid(row=6, column=0, columnspan=2, pady=(0, 20), ipady=3)

        # Links for register and forgot password
        links_frame = ttk.Frame(card, style=card_style)
        links_frame.grid(row=7, column=0, columnspan=2, sticky="ew")
        links_frame.columnconfigure(0, weight=1)
        links_frame.columnconfigure(1, weight=1)

        ttk.Button(
            links_frame, text="Create Account",
            command=self.create_account,
            style="Link.TButton" if not TB_AVAILABLE else "link.TButton",
            cursor="hand2"
        ).grid(row=0, column=0, sticky="w")

        ttk.Button(
            links_frame, text="Forgot Password?",
            command=self.forgot_password,
            style="Link.TButton" if not TB_AVAILABLE else "link.TButton",
            cursor="hand2"
        ).grid(row=0, column=1, sticky="e")
        
        # Status message
        self.status = tk.StringVar()
        ttk.Label(
            card,
            textvariable=self.status,
            style="Login.TLabel" if not TB_AVAILABLE else "danger.TLabel",
            foreground="#ef4444" if not TB_AVAILABLE else None,
            font=("Segoe UI", 10),
            anchor="center"
        ).grid(row=8, column=0, columnspan=2, pady=(20, 0))

    def login(self):
        username = self.username_var.get().strip()
        password = self.password_var.get().strip()
        users = load_users()

        for u in users:
            if u["username"] == username and u["password"] == password:
                global DATAFILE
                DATAFILE = f"expenses_{username}.csv"
                ensure_datafile()
                self.root.destroy()
                self.on_success()
                return

        self.status.set("Invalid username or password")

    def create_account(self):
        win = tk.Toplevel(self.root)
        win.title("Create Account")
        win.geometry("350x300")
        win.configure(background="#ffffff" if not TB_AVAILABLE else "")

        ttk.Label(win, text="Create New Account", font=("Segoe UI", 16, "bold"), background="#ffffff" if not TB_AVAILABLE else "").pack(pady=(20, 15))

        ttk.Label(win, text="New Username:", style="Login.TLabel" if not TB_AVAILABLE else "").pack(pady=(0, 5), anchor="w", padx=40)
        u_var = tk.StringVar()
        ttk.Entry(win, textvariable=u_var, width=30, font=("Segoe UI", 11)).pack(pady=(0, 10), ipady=3)

        ttk.Label(win, text="New Password:", style="Login.TLabel" if not TB_AVAILABLE else "").pack(pady=(0, 5), anchor="w", padx=40)
        p_var = tk.StringVar()
        ttk.Entry(win, textvariable=p_var, show="*", width=30, font=("Segoe UI", 11)).pack(pady=(0, 20), ipady=3)

        def save():
            username = u_var.get().strip()
            password = p_var.get().strip()
            if not username or not password:
                messagebox.showerror("Error", "All fields required")
                return
            users = load_users()
            if any(u["username"] == username for u in users):
                messagebox.showerror("Error", "Username already exists")
                return
            save_user(username, password)
            with open(f"expenses_{username}.csv", "w", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
                writer.writeheader()
            messagebox.showinfo("Success", "Account created successfully")
            win.destroy()

        ttk.Button(win, text="Create Account", command=save, style="Login.TButton" if not TB_AVAILABLE else "primary.TButton").pack(ipady=3)

    def forgot_password(self):
        win = tk.Toplevel(self.root)
        win.title("Reset Password")
        win.geometry("350x300")
        win.configure(background="#ffffff" if not TB_AVAILABLE else "")

        ttk.Label(win, text="Reset Password", font=("Segoe UI", 16, "bold"), background="#ffffff" if not TB_AVAILABLE else "").pack(pady=(20, 15))

        ttk.Label(win, text="Username:", style="Login.TLabel" if not TB_AVAILABLE else "").pack(pady=(0, 5), anchor="w", padx=40)
        u_var = tk.StringVar()
        ttk.Entry(win, textvariable=u_var, width=30, font=("Segoe UI", 11)).pack(pady=(0, 10), ipady=3)

        ttk.Label(win, text="New Password:", style="Login.TLabel" if not TB_AVAILABLE else "").pack(pady=(0, 5), anchor="w", padx=40)
        p_var = tk.StringVar()
        ttk.Entry(win, textvariable=p_var, show="*", width=30, font=("Segoe UI", 11)).pack(pady=(0, 20), ipady=3)

        def reset():
            username = u_var.get().strip()
            new_pass = p_var.get().strip()
            users = load_users()
            found = False
            for u in users:
                if u["username"] == username:
                    u["password"] = new_pass
                    found = True
            if not found:
                messagebox.showerror("Error", "User not found")
                return
            with open(USERS_FILE, "w", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=["username", "password"])
                writer.writeheader()
                writer.writerows(users)
            messagebox.showinfo("Success", "Password reset successfully")
            win.destroy()

        ttk.Button(win, text="Reset Password", command=reset, style="Login.TButton" if not TB_AVAILABLE else "primary.TButton").pack(ipady=3)

class ExpenseApp:
    def __init__(self, root):
        self.root = root  # Main Tkinter root window
        self.root.title("Smart Expense Tracker")  # Set window title

        # fonts
        try:
            self.base_font = tkfont.nametofont("TkDefaultFont")
        except Exception:
            self.base_font = tkfont.Font(family="Segoe UI", size=10)
        self.small_font = tkfont.Font(family=self.base_font.actual('family'), size=9)
        self.header_font = tkfont.Font(family=self.base_font.actual('family'), size=18, weight="bold")
        self.subtitle_font = tkfont.Font(family=self.base_font.actual('family'), size=10)

        # UI base styling
        if not TB_AVAILABLE:
            try:
                s = ttk.Style()
                s.theme_use('clam')
                s.configure("App.TFrame", background="#f8fafc")
                s.configure("App.TLabel", background="#f8fafc", foreground="#0f172a")
                s.configure("Header.TLabel", background="#f8fafc", foreground="#0f172a", font=self.header_font)
                s.configure("TLabelframe", background="#ffffff", foreground="#0f172a")
                s.configure("TLabelframe.Label", background="#ffffff", foreground="#0ea5e9", font=('Segoe UI', 11, 'bold'))
                s.configure("App.TButton", foreground="#ffffff", background="#0ea5e9", padding=6, font=('Segoe UI', 10, 'bold'))
                s.map("App.TButton", background=[("active", "#0284c7")])
                s.configure("Danger.TButton", foreground="#ffffff", background="#ef4444", padding=6, font=('Segoe UI', 10, 'bold'))
                s.map("Danger.TButton", background=[("active", "#dc2626")])
                s.configure("Treeview", fieldbackground="#ffffff", background="#ffffff", foreground="#1e293b", rowheight=25)
                s.configure("Treeview.Heading", font=('Segoe UI', 10, 'bold'), background="#f1f5f9", foreground="#0f172a")
            except Exception:
                pass

        # build UI and populate
        self.create_widgets()
        self.populate_table()

    def create_widgets(self):
        style_frame = "App.TFrame" if not TB_AVAILABLE else ""
        style_label = "App.TLabel" if not TB_AVAILABLE else ""
        
        frame = ttk.Frame(self.root, padding=20, style=style_frame)
        frame.grid(row=0, column=0, sticky="nsew")
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)
        frame.grid_rowconfigure(4, weight=1)
        frame.grid_columnconfigure(0, weight=1)

        # Header area
        header_frame = ttk.Frame(frame, padding=(0, 0, 0, 10), style=style_frame)
        header_frame.grid(row=0, column=0, sticky="ew")
        header_frame.columnconfigure(0, weight=1)
        
        title_frame = ttk.Frame(header_frame, style=style_frame)
        title_frame.grid(row=0, column=0, sticky="w")
        
        ttk.Label(title_frame, text="Smart Expense Tracker", font=self.header_font, style=style_label if not TB_AVAILABLE else "primary.TLabel").pack(anchor="w")
        ttk.Label(title_frame, text="Manage your finances seamlessly", font=self.subtitle_font, style=style_label if not TB_AVAILABLE else "secondary.TLabel").pack(anchor="w")
        
        summary_frame = ttk.Frame(header_frame, style=style_frame)
        summary_frame.grid(row=0, column=1, sticky="e", padx=(0, 30))
        
        ttk.Label(summary_frame, text="Current Month:", font=self.subtitle_font, style=style_label if not TB_AVAILABLE else "secondary.TLabel").pack(anchor="e")
        self.month_total_label = ttk.Label(summary_frame, text="₹0.00", font=self.header_font, style=style_label if not TB_AVAILABLE else "primary.TLabel")
        self.month_total_label.pack(anchor="e")

        ttk.Button(header_frame, text="Logout", command=self.logout, style="Danger.TButton" if not TB_AVAILABLE else "danger.outline.TButton").grid(row=0, column=2, sticky="e")

        ttk.Separator(frame, orient="horizontal").grid(row=1, column=0, sticky="ew", pady=(0, 15))

        # Toolbar
        toolbar = ttk.Frame(frame, style=style_frame)
        toolbar.grid(row=2, column=0, sticky="ew", pady=(0, 15))
        
        self.search_var = tk.StringVar()
        search_entry = ttk.Entry(toolbar, textvariable=self.search_var, width=35, font=("Segoe UI", 10))
        search_entry.pack(side="left", padx=(0, 10), ipady=3)
        ttk.Button(toolbar, text="Search", command=self.filter_table, style="App.TButton" if not TB_AVAILABLE else "info.TButton").pack(side="left", padx=(0, 5))
        ttk.Button(toolbar, text="Clear", command=lambda: [self.search_var.set(''), self.populate_table()], style="App.TButton" if not TB_AVAILABLE else "secondary.TButton").pack(side="left", padx=(0, 15))
        ttk.Button(toolbar, text="Refresh", command=self.populate_table, style="App.TButton" if not TB_AVAILABLE else "success.TButton").pack(side="left")

        # Input Frame
        input_frame = ttk.LabelFrame(frame, text="Add New Expense", padding=15)
        input_frame.grid(row=3, column=0, sticky="ew", pady=(0, 15))

        ttk.Label(input_frame, text="Date (YYYY-MM-DD):", font=("Segoe UI", 10)).grid(row=0, column=0, sticky="w", pady=(0, 5))
        self.date_var = tk.StringVar(value=datetime.date.today().isoformat())
        ttk.Entry(input_frame, textvariable=self.date_var, width=18, font=("Segoe UI", 10)).grid(row=0, column=1, sticky="w", padx=(10, 20), pady=(0, 5))

        ttk.Label(input_frame, text="Category:", font=("Segoe UI", 10)).grid(row=0, column=2, sticky="w", pady=(0, 5))
        self.cat_var = tk.StringVar(value="Misc")
        ttk.Entry(input_frame, textvariable=self.cat_var, width=18, font=("Segoe UI", 10)).grid(row=0, column=3, sticky="w", padx=(10, 20), pady=(0, 5))

        ttk.Label(input_frame, text="Amount:", font=("Segoe UI", 10)).grid(row=1, column=0, sticky="w", pady=(10, 0))
        self.amount_var = tk.StringVar()
        ttk.Entry(input_frame, textvariable=self.amount_var, width=18, font=("Segoe UI", 10)).grid(row=1, column=1, sticky="w", padx=(10, 20), pady=(10, 0))

        ttk.Label(input_frame, text="Description:", font=("Segoe UI", 10)).grid(row=1, column=2, sticky="w", pady=(10, 0))
        self.desc_var = tk.StringVar()
        ttk.Entry(input_frame, textvariable=self.desc_var, width=40, font=("Segoe UI", 10)).grid(row=1, column=3, sticky="w", padx=(10, 20), pady=(10, 0))

        action_frame = ttk.Frame(input_frame)
        action_frame.grid(row=2, column=0, columnspan=4, pady=(20, 0), sticky="w")
        ttk.Button(action_frame, text="Add Expense", command=self.add_expense, style="App.TButton" if not TB_AVAILABLE else "primary.TButton").pack(side="left", padx=(0, 10))
        ttk.Button(action_frame, text="Clear Fields", command=self.clear_fields, style="App.TButton" if not TB_AVAILABLE else "secondary.TButton").pack(side="left")

        # Table Frame
        table_frame = ttk.LabelFrame(frame, text="Expense Records", padding=2)
        table_frame.grid(row=4, column=0, sticky="nsew", pady=(0, 15))
        table_frame.grid_rowconfigure(0, weight=1)
        table_frame.grid_columnconfigure(0, weight=1)

        self.tree = ttk.Treeview(table_frame, columns=FIELDNAMES, show="headings", height=12)
        self.tree.grid(row=0, column=0, sticky="nsew")

        for col in FIELDNAMES:
            self.tree.heading(col, text=col.capitalize())
            if col == "id":
                self.tree.column(col, width=50, anchor="center")
            elif col == "date":
                self.tree.column(col, width=100, anchor="center")
            elif col == "amount":
                self.tree.column(col, width=100, anchor="e")
            elif col == "category":
                self.tree.column(col, width=150, anchor="w")
            else:
                self.tree.column(col, width=350, anchor="w")

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        scrollbar.grid(row=0, column=1, sticky="ns")
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.tag_configure('oddrow', background='#f8fafc')
        self.tree.tag_configure('evenrow', background='#ffffff')

        # Action Buttons Bottom
        btn_frame = ttk.Frame(frame, style=style_frame)
        btn_frame.grid(row=5, column=0, sticky="ew")
        ttk.Button(btn_frame, text="Delete Selected", command=self.delete_selected, style="Danger.TButton" if not TB_AVAILABLE else "danger.TButton").pack(side="left", padx=(0, 10))
        ttk.Button(btn_frame, text="Monthly Summary (Plot)", command=self.plot_monthly, style="App.TButton" if not TB_AVAILABLE else "info.TButton").pack(side="left", padx=(0, 10))
        ttk.Button(btn_frame, text="Category Pie Chart", command=self.plot_category, style="App.TButton" if not TB_AVAILABLE else "info.TButton").pack(side="left", padx=(0, 10))
        
        ttk.Button(btn_frame, text="Import CSV...", command=self.import_csv, style="App.TButton" if not TB_AVAILABLE else "secondary.TButton").pack(side="right")
        ttk.Button(btn_frame, text="Export CSV...", command=self.export_csv, style="App.TButton" if not TB_AVAILABLE else "secondary.TButton").pack(side="right", padx=(0, 10))

        self.status_var = tk.StringVar(value="Ready")
        status = ttk.Label(self.root, textvariable=self.status_var, relief="sunken", anchor="w", padding=4)
        status.grid(row=1, column=0, sticky="ew")
        self.root.grid_rowconfigure(1, weight=0)


    def logout(self):
        if not messagebox.askyesno("Logout", "Do you want to logout?"):
            return

        self.root.destroy()

        # reopen login window
        if TB_AVAILABLE:
            login_root = tb.Window(themename=TB_THEME)
        else:
            login_root = tk.Tk()

        login_root.geometry("900x600")
        login_root.minsize(700, 450)

        def start_main_app():
            if TB_AVAILABLE:
                main_root = tb.Window(themename=TB_THEME)
            else:
                main_root = tk.Tk()
            main_root.geometry("900x600")
            ExpenseApp(main_root)
            main_root.mainloop()

        LoginWindow(login_root, start_main_app)
        login_root.mainloop()

    def filter_table(self):
        term = self.search_var.get().strip().lower()  # Get search term and lowercase it
        if not term:
            self.populate_table()  # If no term, show all records
            return
        rows = load_expenses()  # Load all expenses
        filt = [r for r in rows if term in r.get("category", "").lower() or term in r.get("description", "").lower()]  # Filter by category or description
        for i in self.tree.get_children():
            self.tree.delete(i)  # Clear the tree table
        toggle = 0  # Row color toggle
        for r in filt:
            tag = 'oddrow' if toggle % 2 == 0 else 'evenrow'  # Alternate row color
            self.tree.insert("", "end", values=(r["id"], r["date"], r["category"], f'{float(r["amount"]):.2f}', r["description"]), tags=(tag,))
            toggle += 1
        self.status_var.set(f"Showing {len(filt)} / {len(rows)}")  # Update status bar

    def clear_fields(self):
        self.date_var.set(datetime.date.today().isoformat())  # Reset date to today
        self.cat_var.set("Misc")  # Reset category to Misc
        self.amount_var.set("")  # Clear amount field
        self.desc_var.set("")  # Clear description field

    def add_expense(self):
        date_str = self.date_var.get().strip()  # Get date from input
        cat = self.cat_var.get().strip() or "Misc"  # Get category, default to Misc
        amt = self.amount_var.get().strip()  # Get amount as string
        desc = self.desc_var.get().strip()  # Get description
        if not amt:
            messagebox.showwarning("Validation", "Please enter an amount")  # Warn if amount missing
            return
        try:
            a = float(amt)  # Convert amount to float
            datetime.datetime.strptime(date_str, "%Y-%m-%d")  # Validate date format
        except Exception as e:
            messagebox.showerror("Validation", f"Invalid input: {e}")  # Show error if invalid
            return
        rid = add_expense_record(date_str, cat, a, desc)  # Add record to CSV
        self.populate_table()  # Refresh table
        self.clear_fields()  # Clear input fields
        messagebox.showinfo("Success", f"Expense added with ID {rid}")  # Show success message

    def populate_table(self):
        for i in self.tree.get_children():
            self.tree.delete(i)  # Clear all rows from the table
        rows = load_expenses()  # Load all expense records
        toggle = 0  # Row color toggle
        for r in rows:
            tag = 'oddrow' if toggle % 2 == 0 else 'evenrow'  # Alternate row color
            self.tree.insert("", "end", values=(r["id"], r["date"], r["category"], f'{float(r["amount"]):.2f}', r["description"]), tags=(tag,))
            toggle += 1
        self.status_var.set(f"{len(rows)} records")  # Update status bar with number of records
        self.update_summary()

    def update_summary(self):
        summary = get_monthly_summary()
        now = datetime.datetime.now()
        current_month_key = f"{now.year}-{now.month:02d}"
        total = summary.get(current_month_key, 0.0)
        if hasattr(self, 'month_total_label'):
            self.month_total_label.configure(text=f"₹{total:,.2f}")

    def delete_selected(self):
        sel = self.tree.selection()  # Get selected row(s)
        if not sel:
            messagebox.showinfo("Delete", "Select a record to delete")  # Warn if none selected
            return
        vals = self.tree.item(sel[0])["values"]  # Get values from selected row
        rid = vals[0]  # Get record ID
        if messagebox.askyesno("Confirm", f"Delete record ID {rid}?"):  # Confirm deletion
            delete_expense_record(rid)  # Delete from CSV
            self.populate_table()  # Refresh table

    def plot_monthly(self):
        summary = get_monthly_summary()  # Get monthly summary data
        if not summary:
            messagebox.showinfo("Plot", "No data to plot.")  # Show info if no data
            return
        keys = list(summary.keys())  # List of months
        vals = list(summary.values())  # Corresponding totals
        fig, ax = plt.subplots(figsize=(6, 4))  # Create matplotlib figure
        ax.plot(keys, vals, marker="o")  # Plot line with markers
        ax.set_title("Monthly Expense Trend")  # Set plot title
        ax.set_xlabel("Month")  # X-axis label
        ax.set_ylabel("Amount")  # Y-axis label
        ax.grid(True)  # Show grid
        self.show_plot_in_window(fig, "Monthly Expense Trend")  # Show plot in window

    def plot_category(self):
        summary = get_category_summary()  # Get category summary data
        if not summary:
            messagebox.showinfo("Plot", "No data to plot.")  # Show info if no data
            return
        labels = list(summary.keys())  # Category names
        sizes = list(summary.values())  # Corresponding totals
        fig, ax = plt.subplots(figsize=(6, 4))  # Create matplotlib figure
        ax.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90)  # Pie chart
        ax.axis('equal')  # Equal aspect ratio for circle
        ax.set_title("Expenses by Category")  # Set plot title
        self.show_plot_in_window(fig, "Expenses by Category")  # Show plot in window

    def show_plot_in_window(self, fig, title):
        win = tk.Toplevel(self.root)  # Create new top-level window
        win.title(title)  # Set window title
        canvas = FigureCanvasTkAgg(fig, master=win)  # Embed matplotlib figure
        canvas.draw()  # Draw the canvas
        canvas.get_tk_widget().pack(fill="both", expand=True)  # Pack canvas widget
        toolbar_frame = ttk.Frame(win)  # Frame for toolbar/buttons
        toolbar_frame.pack()  # Pack toolbar frame
        ttk.Button(toolbar_frame, text="Save Plot", command=lambda: self.save_plot(fig)).pack(side="left")  # Save button

    def save_plot(self, fig):
        path = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG files", "*.png")])  # Ask for save location
        if path:
            fig.savefig(path)  # Save the figure to file
            messagebox.showinfo("Saved", f"Plot saved to {path}")  # Show confirmation

    def export_csv(self):
        path = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV files", "*.csv")])  # Ask user where to save CSV
        if path:
            rows = load_expenses()  # Load all expenses
            with open(path, "w", newline='') as f:  # Open selected file for writing
                writer = csv.DictWriter(f, fieldnames=FIELDNAMES)  # Create CSV writer
                writer.writeheader()  # Write header row
                for r in rows:
                    writer.writerow(r)  # Write each row
            messagebox.showinfo("Export", f"Exported to {path}")  # Show export confirmation

    def import_csv(self):
        path = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv")])  # Ask user to select CSV to import
        if not path:
            return  # No file selected, do nothing
        try:
            with open(path, newline='') as f:  # Open selected file
                reader = csv.DictReader(f)  # Read as dicts
                rows = []
                for r in reader:
                    if not r.get("date") or not r.get("amount"):
                        continue  # Skip rows missing date or amount
                    rows.append({"id": r.get("id", ""), "date": r["date"], "category": r.get("category", "Misc"),
                                 "amount": float(r["amount"]), "description": r.get("description", "")})  # Build row dict
                current = load_expenses()  # Load current expenses
                maxid = max([int(x["id"]) for x in current if x["id"].isdigit()]) if current else 0  # Find max ID
                for r in rows:
                    maxid += 1
                    r["id"] = str(maxid)  # Assign new sequential IDs
                save_expenses(current + rows)  # Save combined expenses
            self.populate_table()  # Refresh table
            messagebox.showinfo("Import", "Import completed")  # Show import confirmation
        except Exception as e:
            messagebox.showerror("Import Error", str(e))  # Show error if import fails

# -------------------- CLI fallback --------------------
def cli_menu():
   print("Smart Expense Tracker - CLI")  # Print CLI header
   ensure_datafile()  # Ensure data file exists
   while True:
       print("\nOptions:")  # Show menu options
       print("1. Add expense")
       print("2. View all")
       print("3. Delete expense")
       print("4. Monthly summary (print)")
       print("5. Category summary (print)")
       print("6. Plot monthly (save file)")
       print("7. Plot category (save file)")
       print("0. Exit")
       choice = input("Enter choice: ").strip()  # Get user menu choice
       if choice == "1":
           d = input("Date (YYYY-MM-DD) [today]: ").strip() or datetime.date.today().isoformat()  # Get date or default to today
           cat = input("Category [Misc]: ").strip() or "Misc"  # Get category or default
           amt = input("Amount: ").strip()  # Get amount
           desc = input("Description: ").strip()  # Get description
           add_expense_record(d, cat, float(amt), desc)  # Add expense record
           print("Added.")  # Confirm addition
       elif choice == "2":
           rows = load_expenses()  # Load all expenses
           for r in rows:
               print(r)  # Print each record
       elif choice == "3":
           rid = input("ID to delete: ").strip()  # Get ID to delete
           delete_expense_record(rid)  # Delete record
           print("Deleted if existed.")  # Confirm deletion
       elif choice == "4":
           s = get_monthly_summary()  # Get monthly summary
           for k,v in s.items():
               print(k, v)  # Print each summary entry
       elif choice == "5":
           s = get_category_summary()  # Get category summary
           for k,v in s.items():
               print(k, v)  # Print each summary entry
       elif choice == "6":
           s = get_monthly_summary()  # Get monthly summary
           if not s:
               print("No data.")  # No data to plot
           else:
               keys = list(s.keys()); vals = list(s.values())
               plt.figure()
               plt.plot(keys, vals, marker='o')  # Plot monthly trend
               plt.title("Monthly Expense Trend")
               plt.xlabel("Month"); plt.ylabel("Amount")
               f = "monthly_trend.png"
               plt.savefig(f)  # Save plot to file
               print("Saved", f)  # Confirm save
       elif choice == "7":
           s = get_category_summary()  # Get category summary
           if not s:
               print("No data.")  # No data to plot
           else:
               labels = list(s.keys())
               sizes = list(s.values())
               plt.figure()
               plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90)  # Pie chart
               plt.axis('equal')
               plt.title("Expenses by Category")
               f = "category_pie.png"
               plt.savefig(f)  # Save plot to file
               print("Saved", f)  # Confirm save
       elif choice == "0":
           print("Goodbye.")  # Exit message
           break  # Exit loop
       else:
           print("Invalid choice.")  # Invalid option
# -------------------- Main --------------------
if __name__ == "__main__":
    ensure_users_file()
    # Try to start GUI; if fails (no display), fallback to CLI
    try:
        def start_main_app():
            if TB_AVAILABLE:
                main_root = tb.Window(themename=TB_THEME)
            else:
                main_root = tk.Tk()
            main_root.geometry("900x600")
            app = ExpenseApp(main_root)
            main_root.mainloop()

        if TB_AVAILABLE:
            login_root = tb.Window(themename=TB_THEME)
        else:
            login_root = tk.Tk()

        login_root.geometry("1000x800")
        login_root.minsize(700, 450)
        LoginWindow(login_root, start_main_app)
        login_root.mainloop()
    except Exception as e:
        print("GUI could not start, falling back to CLI. Error:", e)  # Print error and fallback
        cli_menu()  # Start CLI menu