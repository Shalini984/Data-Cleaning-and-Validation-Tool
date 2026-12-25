
import tkinter as tk
from tkinter import messagebox
from database import connect_db

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


def get_dashboard_data():

    connection = connect_db()
    cursor = connection.cursor()

    try:
        cursor.execute("SELECT COUNT(*) FROM cleaned_customers")
        total_customers = cursor.fetchone()[0]

        cursor.execute("""
            SELECT COUNT(*) FROM cleaned_customers
            WHERE Customer_Name != 'Unknown'
            AND Email NOT IN ('Unknown', 'Invalid')
            AND Email LIKE '%@%.%'
            AND Phone NOT IN ('Unknown', '')
            AND CHAR_LENGTH(Phone) = 10
            AND Phone NOT REGEXP '[^0-9]'
            AND City != 'Unknown'
        """)
        valid_records = cursor.fetchone()[0]

        invalid_records = total_customers - valid_records

        cursor.execute("""
            SELECT COUNT(*) FROM cleaning_logs
            WHERE Issue_Type = 'Duplicate Customer ID'
        """)
        duplicate_records = cursor.fetchone()[0]

        # Get cleaning issue counts
        cursor.execute("""
            SELECT Issue_Type, COUNT(*)
            FROM cleaning_logs
            GROUP BY Issue_Type
            ORDER BY COUNT(*) DESC
        """)

        cleaning_issues = cursor.fetchall()

        return (
            total_customers,
            valid_records,
            invalid_records,
            duplicate_records,
            cleaning_issues
        )

    finally:
        cursor.close()
        connection.close()


def refresh_dashboard():

    try:
        data = get_dashboard_data()

        total_label.config(text=str(data[0]))
        valid_label.config(text=str(data[1]))
        invalid_label.config(text=str(data[2]))
        duplicate_label.config(text=str(data[3]))

        # First chart: Validation status
        ax1.clear()

        if data[1] + data[2] > 0:
            ax1.pie(
                [data[1], data[2]],
                labels=["Valid", "Invalid"],
                autopct="%1.1f%%",
                startangle=90
            )
        else:
            ax1.text(0.5, 0.5, "No records available",
                     ha="center", va="center")

        ax1.set_title("Data Validation Status")

        canvas1.draw()

        # Second chart: Cleaning issues
        ax2.clear()

        if data[4]:
            issue_names = [item[0] for item in data[4]]
            issue_counts = [item[1] for item in data[4]]

            ax2.bar(issue_names, issue_counts)

            ax2.set_title("Data Cleaning Issues Analysis")
            ax2.set_ylabel("Number of Issues")
            ax2.tick_params(axis="x", labelrotation=25)
        else:
            ax2.text(0.5, 0.5, "No cleaning issues found",
                     ha="center", va="center")
            ax2.set_title("Data Cleaning Issues Analysis")

        figure2.tight_layout()
        canvas2.draw()

        status_label.config(
            text="Dashboard updated successfully!"
        )

    except Exception as error:
        messagebox.showerror("Database Error", str(error))


# Main window
root = tk.Tk()
root.title("Data Cleaning Dashboard")
root.geometry("900x1050")
root.configure(bg="#F0F4F8")


# Heading
tk.Label(
    root,
    text="DATA CLEANING DASHBOARD",
    font=("Arial", 20, "bold"),
    bg="#F0F4F8",
    fg="#17365D"
).pack(pady=20)

tk.Label(
    root,
    text="Customer Data Quality Overview",
    font=("Arial", 11),
    bg="#F0F4F8",
    fg="#555555"
).pack()


# KPI cards
card_frame = tk.Frame(root, bg="#F0F4F8")
card_frame.pack(pady=15)


def create_card(parent, title, color, column):

    card = tk.Frame(
        parent,
        bg="white",
        width=300,
        height=100,
        highlightbackground=color,
        highlightthickness=2
    )

    card.grid(
        row=column // 2,
        column=column % 2,
        padx=15,
        pady=10
    )

    card.grid_propagate(False)

    tk.Label(
        card,
        text=title,
        font=("Arial", 11, "bold"),
        bg="white",
        fg="#555555"
    ).pack(pady=(12, 5))

    value_label = tk.Label(
        card,
        text="0",
        font=("Arial", 24, "bold"),
        bg="white",
        fg=color
    )

    value_label.pack()

    return value_label


total_label = create_card(
    card_frame, "TOTAL CUSTOMERS", "#2874A6", 0
)

valid_label = create_card(
    card_frame, "VALID RECORDS", "#239B56", 1
)

invalid_label = create_card(
    card_frame, "INVALID RECORDS", "#C0392B", 2
)

duplicate_label = create_card(
    card_frame, "DUPLICATES REMOVED", "#D68910", 3
)


# First chart: Pie chart
figure1 = Figure(figsize=(5, 3), dpi=100)
ax1 = figure1.add_subplot(111)

chart_frame1 = tk.Frame(root, bg="#F0F4F8")
chart_frame1.pack(pady=5)

canvas1 = FigureCanvasTkAgg(
    figure1,
    master=chart_frame1
)

canvas1.get_tk_widget().pack()


# Second chart: Bar chart
figure2 = Figure(figsize=(8, 3.5), dpi=100)
ax2 = figure2.add_subplot(111)

chart_frame2 = tk.Frame(root, bg="#F0F4F8")
chart_frame2.pack(pady=5)

canvas2 = FigureCanvasTkAgg(
    figure2,
    master=chart_frame2
)

canvas2.get_tk_widget().pack()


# Refresh button
tk.Button(
    root,
    text="Refresh Dashboard",
    font=("Arial", 11, "bold"),
    width=22,
    bg="#17365D",
    fg="white",
    command=refresh_dashboard
).pack(pady=10)


# Status
status_label = tk.Label(
    root,
    text="",
    font=("Arial", 9),
    bg="#F0F4F8",
    fg="#239B56"
)

status_label.pack(pady=5)


# Load dashboard
refresh_dashboard()

root.mainloop()
