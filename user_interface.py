
import tkinter as tk
from tkinter import scrolledtext
import subprocess
import sys
import os

root = tk.Tk()
root.title("Data Cleaning and Validation Tool")
root.geometry("750x700")
root.configure(bg="#F0F4F8")


# Run Python scripts
def run_script(script_name):

    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, "Processing...\n")
    root.update()

    try:
        result = subprocess.run(
            [sys.executable, script_name],
            capture_output=True,
            text=True
        )

        output_box.delete("1.0", tk.END)

        if result.returncode == 0:
            output_box.insert(tk.END, result.stdout)
        else:
            output_box.insert(tk.END, result.stderr)

    except Exception as error:
        output_box.insert(tk.END, str(error))


# Export report
def export_report():

    report_path = os.path.abspath(
        "sample_data/validation_report.csv"
    )

    if os.path.exists(report_path):

        try:
            os.startfile(report_path)

            output_box.delete("1.0", tk.END)
            output_box.insert(
                tk.END,
                "Validation report opened successfully!\n"
                + report_path
            )

        except Exception as error:
            output_box.delete("1.0", tk.END)
            output_box.insert(tk.END, str(error))

    else:
        output_box.delete("1.0", tk.END)
        output_box.insert(
            tk.END,
            "Report not found. Please validate data first."
        )


# Open Dashboard
def open_dashboard():

    try:
        subprocess.Popen(
            [sys.executable, "dashboard.py"]
        )

        output_box.delete("1.0", tk.END)
        output_box.insert(
            tk.END,
            "Dashboard opened successfully!"
        )

    except Exception as error:
        output_box.insert(tk.END, str(error))


# View Cleaned Data
def view_cleaned_data():

    try:
        subprocess.Popen(
            [sys.executable, "view_data.py"]
        )

        output_box.delete("1.0", tk.END)
        output_box.insert(
            tk.END,
            "Cleaned customer data window opened successfully!"
        )

    except Exception as error:
        output_box.insert(tk.END, str(error))


# Heading
tk.Label(
    root,
    text="DATA CLEANING AND VALIDATION TOOL",
    font=("Arial", 18, "bold"),
    bg="#F0F4F8",
    fg="#17365D"
).pack(pady=20)

tk.Label(
    root,
    text="Customer Data Quality Management System",
    font=("Arial", 11),
    bg="#F0F4F8",
    fg="#555555"
).pack(pady=5)


# Button frame
button_frame = tk.Frame(root, bg="#F0F4F8")
button_frame.pack(pady=20)


# Import Data
tk.Button(
    button_frame,
    text="Import Data",
    width=18,
    bg="#2874A6",
    fg="white",
    command=lambda: run_script("import_data.py")
).grid(row=0, column=0, padx=10, pady=10)


# Clean Data
tk.Button(
    button_frame,
    text="Clean Data",
    width=18,
    bg="#239B56",
    fg="white",
    command=lambda: run_script("data_cleaning.py")
).grid(row=0, column=1, padx=10, pady=10)


# Validate Data
tk.Button(
    button_frame,
    text="Validate Data",
    width=18,
    bg="#7D3C98",
    fg="white",
    command=lambda: run_script("data_validation.py")
).grid(row=1, column=0, padx=10, pady=10)


# Export Report
tk.Button(
    button_frame,
    text="Export Report",
    width=18,
    bg="#D68910",
    fg="white",
    command=export_report
).grid(row=1, column=1, padx=10, pady=10)


# Dashboard
tk.Button(
    button_frame,
    text="View Dashboard",
    width=18,
    bg="#117864",
    fg="white",
    command=open_dashboard
).grid(row=2, column=0, padx=10, pady=10)


# View Cleaned Data
tk.Button(
    button_frame,
    text="View Cleaned Data",
    width=18,
    bg="#5B2C6F",
    fg="white",
    command=view_cleaned_data
).grid(row=2, column=1, padx=10, pady=10)


# Output heading
tk.Label(
    root,
    text="PROCESS OUTPUT",
    font=("Arial", 12, "bold"),
    bg="#F0F4F8",
    fg="#17365D"
).pack(pady=5)


# Output box
output_box = scrolledtext.ScrolledText(
    root,
    width=85,
    height=17,
    font=("Consolas", 10)
)

output_box.pack(padx=20, pady=10)


# Exit button
tk.Button(
    root,
    text="Exit",
    width=15,
    bg="#C0392B",
    fg="white",
    command=root.destroy
).pack(pady=10)


root.mainloop()
