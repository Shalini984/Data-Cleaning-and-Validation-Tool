
import tkinter as tk
from tkinter import ttk, messagebox
from database import connect_db


def load_cleaned_data():

    try:
        connection = connect_db()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT Customer_ID, Customer_Name, Email, Phone, City
            FROM cleaned_customers
            ORDER BY Customer_ID
        """)

        records = cursor.fetchall()

        cursor.close()
        connection.close()

        # Clear old records
        for item in table.get_children():
            table.delete(item)

        # Display database records
        for record in records:
            table.insert("", tk.END, values=record)

        status_label.config(
            text=f"Total Cleaned Records: {len(records)}"
        )

    except Exception as error:
        messagebox.showerror("Database Error", str(error))


# Main window
root = tk.Tk()
root.title("Cleaned Customer Data")
root.geometry("850x500")
root.configure(bg="#F0F4F8")


# Heading
tk.Label(
    root,
    text="CLEANED CUSTOMER DATA",
    font=("Arial", 20, "bold"),
    bg="#F0F4F8",
    fg="#17365D"
).pack(pady=20)


# Table frame
table_frame = tk.Frame(root)
table_frame.pack(padx=20, pady=15, fill="both", expand=True)


# Table columns
columns = (
    "Customer_ID",
    "Customer_Name",
    "Email",
    "Phone",
    "City"
)

table = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings"
)

# Column headings
table.heading("Customer_ID", text="Customer ID")
table.heading("Customer_Name", text="Customer Name")
table.heading("Email", text="Email")
table.heading("Phone", text="Phone")
table.heading("City", text="City")


# Column widths
table.column("Customer_ID", width=100, anchor="center")
table.column("Customer_Name", width=160)
table.column("Email", width=200)
table.column("Phone", width=130, anchor="center")
table.column("City", width=130)


# Scrollbar
scrollbar = ttk.Scrollbar(
    table_frame,
    orient="vertical",
    command=table.yview
)

table.configure(yscrollcommand=scrollbar.set)

table.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")


# Refresh button
tk.Button(
    root,
    text="Refresh Data",
    font=("Arial", 11, "bold"),
    width=18,
    bg="#2874A6",
    fg="white",
    command=load_cleaned_data
).pack(pady=10)


# Status
status_label = tk.Label(
    root,
    text="",
    font=("Arial", 10),
    bg="#F0F4F8",
    fg="#239B56"
)

status_label.pack(pady=10)


# Load data when opening
load_cleaned_data()

root.mainloop()
