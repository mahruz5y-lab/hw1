import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

def calculate_age():
    try:
        day = int(day_entry.get())
        month = int(month_entry.get())
        year = int(year_entry.get())
        
        birth_date = datetime(year, month, day)
        today = datetime.today()
        
        age = today.year - birth_date.year
        
        if (today.month, today.day) < (birth_date.month, birth_date.day):
            age -= 1
        
        month_diff = today.month - birth_date.month
        day_diff = today.day - birth_date.day
        
        if month_diff < 0:
            month_diff += 12
            if day_diff < 0:
                month_diff -= 1
        
        if day_diff < 0:
            last_month = today.month - 1 if today.month > 1 else 12
            if last_month in [1, 3, 5, 7, 8, 10, 12]:
                day_diff += 31
            elif last_month == 2:
                if today.year % 4 == 0 and (today.year % 100 != 0 or today.year % 400 == 0):
                    day_diff += 29
                else:
                    day_diff += 28
            else:
                day_diff += 30
        
        result_label.config(text=f"Your age is: {age} years\n"
                               f"Or {age * 12 + month_diff} months\n"
                               f"Or approximately {age * 365 + month_diff * 30 + day_diff} days")
        clear_button.config(state=tk.NORMAL)
        
    except ValueError as e:
        messagebox.showerror("Invalid Input", "Please enter valid date values")
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {str(e)}")

def clear_fields():
    day_entry.delete(0, tk.END)
    month_entry.delete(0, tk.END)
    year_entry.delete(0, tk.END)
    result_label.config(text="")
    clear_button.config(state=tk.DISABLED)

root = tk.Tk()
root.title("Age Calculator")
root.geometry("400x300")
root.resizable(False, False)

main_frame = ttk.Frame(root, padding="20")
main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

title_label = ttk.Label(main_frame, text="Enter Your Birth Date", font=("Arial", 14, "bold"))
title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))

day_label = ttk.Label(main_frame, text="Day:")
day_label.grid(row=1, column=0, padx=5, pady=5, sticky=tk.W)
day_entry = ttk.Entry(main_frame, width=10)
day_entry.grid(row=1, column=1, padx=5, pady=5)

month_label = ttk.Label(main_frame, text="Month:")
month_label.grid(row=2, column=0, padx=5, pady=5, sticky=tk.W)
month_entry = ttk.Entry(main_frame, width=10)
month_entry.grid(row=2, column=1, padx=5, pady=5)

year_label = ttk.Label(main_frame, text="Year:")
year_label.grid(row=3, column=0, padx=5, pady=5, sticky=tk.W)
year_entry = ttk.Entry(main_frame, width=10)
year_entry.grid(row=3, column=1, padx=5, pady=5)

calc_button = ttk.Button(main_frame, text="Calculate Age", command=calculate_age)
calc_button.grid(row=4, column=0, columnspan=2, pady=20)

clear_button = ttk.Button(main_frame, text="Clear", command=clear_fields, state=tk.DISABLED)
clear_button.grid(row=4, column=2, padx=10, pady=20)

result_label = ttk.Label(main_frame, text="", font=("Arial", 10), justify=tk.LEFT)
result_label.grid(row=5, column=0, columnspan=3, pady=10)

current_date_label = ttk.Label(main_frame, text=f"Today's Date: {datetime.today().strftime('%Y-%m-%d')}")
current_date_label.grid(row=6, column=0, columnspan=3, pady=10)

for child in main_frame.winfo_children():
    child.grid_configure(padx=5, pady=5)

root.mainloop()