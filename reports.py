import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import date


def open_reports():

    window = tk.Toplevel()
    window.title("Daily Reports")
    window.geometry("1100x700")
    window.configure(bg="#F2F5F9")

    today = date.today().isoformat()

    # Database Connection
    def connect_db():
        return sqlite3.connect("gas_diary.db")

    # Heading
    heading = tk.Label(
        window,
        text="DAILY REPORTS & SUMMARY",
        font=("Arial", 21, "bold"),
        bg="#193B59",
        fg="white",
        pady=18
    )
    heading.pack(fill="x")

    # Summary Frame
    summary_frame = tk.Frame(
        window,
        bg="#F2F5F9"
    )
    summary_frame.pack(pady=20)

    # Summary Labels
    total_customers_label = tk.Label(
        summary_frame,
        text="Total Customers: 0",
        font=("Arial", 12, "bold"),
        bg="white",
        fg="#193B59",
        width=25,
        pady=15
    )
    total_customers_label.grid(
        row=0, column=0, padx=8, pady=8
    )

    total_cylinders_label = tk.Label(
        summary_frame,
        text="Total Cylinders: 0",
        font=("Arial", 12, "bold"),
        bg="white",
        fg="#193B59",
        width=25,
        pady=15
    )
    total_cylinders_label.grid(
        row=0, column=1, padx=8, pady=8
    )

    total_refills_label = tk.Label(
        summary_frame,
        text="Total Refills: 0",
        font=("Arial", 12, "bold"),
        bg="white",
        fg="#193B59",
        width=25,
        pady=15
    )
    total_refills_label.grid(
        row=1, column=0, padx=8, pady=8
    )

    total_payments_label = tk.Label(
        summary_frame,
        text="Total Payments: PKR 0",
        font=("Arial", 12, "bold"),
        bg="white",
        fg="#193B59",
        width=25,
        pady=15
    )
    total_payments_label.grid(
        row=1, column=1, padx=8, pady=8
    )

    today_refills_label = tk.Label(
        summary_frame,
        text="Today's Refills: 0",
        font=("Arial", 12, "bold"),
        bg="white",
        fg="#287A52",
        width=25,
        pady=15
    )
    today_refills_label.grid(
        row=2, column=0, padx=8, pady=8
    )

    today_payments_label = tk.Label(
        summary_frame,
        text="Today's Collection: PKR 0",
        font=("Arial", 12, "bold"),
        bg="white",
        fg="#287A52",
        width=25,
        pady=15
    )
    today_payments_label.grid(
        row=2, column=1, padx=8, pady=8
    )

    # Records Heading
    records_heading = tk.Label(
        window,
        text="COMPLETE PAYMENT RECORDS",
        font=("Arial", 15, "bold"),
        bg="#F2F5F9",
        fg="#193B59"
    )
    records_heading.pack(pady=10)

    # Table Frame
    table_frame = tk.Frame(window)
    table_frame.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=10
    )

    columns = (
        "ID",
        "Customer",
        "Amount",
        "Date",
        "Method"
    )

    tree = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings",
        height=12
    )

    for col in columns:
        tree.heading(col, text=col)
        tree.column(
            col,
            width=180,
            anchor="center"
        )

    scrollbar = ttk.Scrollbar(
        table_frame,
        orient="vertical",
        command=tree.yview
    )

    tree.configure(
        yscrollcommand=scrollbar.set
    )

    tree.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    # Load Dashboard Summary
    def load_summary():

        connection = connect_db()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT COUNT(*) FROM customers"
        )
        total_customers = cursor.fetchone()[0]

        cursor.execute(
            "SELECT COUNT(*) FROM cylinders"
        )
        total_cylinders = cursor.fetchone()[0]

        cursor.execute(
            "SELECT COUNT(*) FROM refills"
        )
        total_refills = cursor.fetchone()[0]

        cursor.execute(
            "SELECT COALESCE(SUM(amount), 0) FROM payments"
        )
        total_payments = cursor.fetchone()[0]

        cursor.execute(
            "SELECT COUNT(*) FROM refills WHERE refill_date=?",
            (today,)
        )
        today_refills = cursor.fetchone()[0]

        cursor.execute(
            "SELECT COALESCE(SUM(amount), 0) FROM payments WHERE payment_date=?",
            (today,)
        )
        today_payments = cursor.fetchone()[0]

        connection.close()

        total_customers_label.config(
            text=f"Total Customers: {total_customers}"
        )

        total_cylinders_label.config(
            text=f"Total Cylinders: {total_cylinders}"
        )

        total_refills_label.config(
            text=f"Total Refills: {total_refills}"
        )

        total_payments_label.config(
            text=f"Total Payments: PKR {total_payments:,.2f}"
        )

        today_refills_label.config(
            text=f"Today's Refills: {today_refills}"
        )

        today_payments_label.config(
            text=f"Today's Collection: PKR {today_payments:,.2f}"
        )

    # Load Payment Records
    def load_records():

        for item in tree.get_children():
            tree.delete(item)

        connection = connect_db()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT id, customer_name, amount,
                   payment_date, payment_method
            FROM payments
            ORDER BY id DESC
        """)

        records = cursor.fetchall()

        for record in records:
            tree.insert(
                "",
                "end",
                values=record
            )

        connection.close()

    # Refresh All Reports
    def refresh_reports():

        load_summary()
        load_records()

        messagebox.showinfo(
            "Success",
            "Reports refreshed successfully!"
        )

    # Refresh Button
    tk.Button(
        window,
        text="Refresh Reports",
        command=refresh_reports,
        font=("Arial", 11, "bold"),
        bg="#193B59",
        fg="white",
        width=20,
        pady=10
    ).pack(pady=15)

    # Footer
    footer = tk.Label(
        window,
        text=f"Report Date: {today}",
        font=("Arial", 9),
        bg="#F2F5F9",
        fg="gray"
    )
    footer.pack(pady=5)

    # Initial Load
    load_summary()
    load_records()