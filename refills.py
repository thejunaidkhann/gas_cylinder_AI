import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import date


def open_refills():

    window = tk.Toplevel()
    window.title("Refill Management")
    window.geometry("950x650")
    window.configure(bg="#F2F5F9")

    selected_id = None

    def connect_db():
        return sqlite3.connect("gas_diary.db")

    # Heading
    heading = tk.Label(
        window,
        text="REFILL MANAGEMENT",
        font=("Arial", 20, "bold"),
        bg="#193B59",
        fg="white",
        pady=15
    )
    heading.pack(fill="x")

    # Form
    form = tk.Frame(window, bg="#F2F5F9")
    form.pack(pady=15)

    tk.Label(form, text="Customer Name:",
             bg="#F2F5F9").grid(row=0, column=0, padx=10, pady=8)

    customer_entry = tk.Entry(form, width=25)
    customer_entry.grid(row=0, column=1, padx=10, pady=8)

    tk.Label(form, text="Cylinder Size:",
             bg="#F2F5F9").grid(row=1, column=0, padx=10, pady=8)

    size_entry = tk.Entry(form, width=25)
    size_entry.grid(row=1, column=1, padx=10, pady=8)

    tk.Label(form, text="Refill Quantity:",
             bg="#F2F5F9").grid(row=2, column=0, padx=10, pady=8)

    quantity_entry = tk.Entry(form, width=25)
    quantity_entry.grid(row=2, column=1, padx=10, pady=8)

    tk.Label(form, text="Refill Date:",
             bg="#F2F5F9").grid(row=3, column=0, padx=10, pady=8)

    date_entry = tk.Entry(form, width=25)
    date_entry.grid(row=3, column=1, padx=10, pady=8)
    date_entry.insert(0, date.today().isoformat())

    tk.Label(form, text="Total Amount:",
             bg="#F2F5F9").grid(row=4, column=0, padx=10, pady=8)

    amount_entry = tk.Entry(form, width=25)
    amount_entry.grid(row=4, column=1, padx=10, pady=8)

    # Search
    tk.Label(form, text="Search Customer:",
             bg="#F2F5F9").grid(row=5, column=0, padx=10, pady=8)

    search_entry = tk.Entry(form, width=25)
    search_entry.grid(row=5, column=1, padx=10, pady=8)

    # Table
    columns = (
        "ID", "Customer", "Cylinder Size",
        "Quantity", "Date", "Amount"
    )

    tree = ttk.Treeview(
        window,
        columns=columns,
        show="headings",
        height=10
    )

    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=140, anchor="center")

    tree.pack(fill="both", expand=True, padx=20, pady=10)

    # Load Records
    def load_refills(search=""):

        for item in tree.get_children():
            tree.delete(item)

        connection = connect_db()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT * FROM refills
            WHERE customer_name LIKE ?
            ORDER BY id DESC
        """, ("%" + search + "%",))

        for row in cursor.fetchall():
            tree.insert("", "end", values=row)

        connection.close()

    # Clear Fields
    def clear_fields():

        nonlocal selected_id
        selected_id = None

        for entry in (
            customer_entry, size_entry,
            quantity_entry, amount_entry
        ):
            entry.delete(0, tk.END)

        date_entry.delete(0, tk.END)
        date_entry.insert(0, date.today().isoformat())

        tree.selection_remove(tree.selection())

    # Add Refill
    def add_refill():

        customer = customer_entry.get().strip()
        size = size_entry.get().strip()
        quantity = quantity_entry.get().strip()
        refill_date = date_entry.get().strip()
        amount = amount_entry.get().strip()

        if not all([customer, size, quantity, refill_date, amount]):
            messagebox.showwarning(
                "Warning", "Please fill all fields!"
            )
            return

        try:
            quantity = int(quantity)
            amount = float(amount)

            if quantity <= 0 or amount < 0:
                raise ValueError

            date.fromisoformat(refill_date)

        except ValueError:
            messagebox.showerror(
                "Error",
                "Enter valid quantity, amount and date (YYYY-MM-DD)!"
            )
            return

        connection = connect_db()
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO refills
            (customer_name, cylinder_size, quantity,
             refill_date, total_amount)
            VALUES (?, ?, ?, ?, ?)
        """, (customer, size, quantity, refill_date, amount))

        connection.commit()
        connection.close()

        messagebox.showinfo("Success", "Refill added successfully!")

        clear_fields()
        load_refills()

    # Select Record
    def select_refill(event):

        nonlocal selected_id

        selected = tree.selection()

        if not selected:
            return

        values = tree.item(selected[0], "values")
        selected_id = values[0]

        entries = [
            customer_entry, size_entry,
            quantity_entry, date_entry, amount_entry
        ]

        for entry, value in zip(entries, values[1:]):
            entry.delete(0, tk.END)
            entry.insert(0, value)

    tree.bind("<<TreeviewSelect>>", select_refill)

    # Delete Refill
    def delete_refill():

        if selected_id is None:
            messagebox.showwarning(
                "Warning", "Please select a refill record!"
            )
            return

        if not messagebox.askyesno(
            "Confirm", "Delete selected refill record?"
        ):
            return

        connection = connect_db()
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM refills WHERE id=?",
            (selected_id,)
        )

        connection.commit()
        connection.close()

        messagebox.showinfo("Success", "Refill deleted successfully!")

        clear_fields()
        load_refills()

    # Search
    def search_refills():
        load_refills(search_entry.get().strip())

    # Buttons
    buttons = tk.Frame(window, bg="#F2F5F9")
    buttons.pack(pady=10)

    tk.Button(
        buttons, text="Add Refill",
        command=add_refill,
        bg="#193B59", fg="white", width=15
    ).grid(row=0, column=0, padx=5)

    tk.Button(
        buttons, text="Delete Refill",
        command=delete_refill,
        bg="#B83232", fg="white", width=15
    ).grid(row=0, column=1, padx=5)

    tk.Button(
        buttons, text="Search",
        command=search_refills,
        bg="#555555", fg="white", width=15
    ).grid(row=0, column=2, padx=5)

    tk.Button(
        buttons, text="Show All",
        command=lambda: load_refills(),
        bg="#555555", fg="white", width=15
    ).grid(row=0, column=3, padx=5)

    tk.Button(
        buttons, text="Clear",
        command=clear_fields,
        bg="#777777", fg="white", width=15
    ).grid(row=0, column=4, padx=5)

    load_refills()