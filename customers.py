import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3


def open_customers():

    window = tk.Toplevel()
    window.title("Customer Management")
    window.geometry("900x650")
    window.configure(bg="#F2F5F9")

    # Database Connection
    def connect_db():
        return sqlite3.connect("gas_diary.db")

    # Heading
    heading = tk.Label(
        window,
        text="CUSTOMER MANAGEMENT",
        font=("Arial", 20, "bold"),
        bg="#193B59",
        fg="white",
        pady=15
    )
    heading.pack(fill="x")

    # Customer Form
    form = tk.Frame(window, bg="#F2F5F9")
    form.pack(pady=15)

    tk.Label(form, text="Customer Name:",
             bg="#F2F5F9").grid(row=0, column=0, padx=10, pady=8)

    name_entry = tk.Entry(form, width=35)
    name_entry.grid(row=0, column=1, padx=10)

    tk.Label(form, text="Mobile Number:",
             bg="#F2F5F9").grid(row=1, column=0, padx=10, pady=8)

    phone_entry = tk.Entry(form, width=35)
    phone_entry.grid(row=1, column=1, padx=10)

    tk.Label(form, text="Address:",
             bg="#F2F5F9").grid(row=2, column=0, padx=10, pady=8)

    address_entry = tk.Entry(form, width=35)
    address_entry.grid(row=2, column=1, padx=10)

    # Search Section
    search_frame = tk.Frame(window, bg="#F2F5F9")
    search_frame.pack(pady=10)

    tk.Label(
        search_frame,
        text="Search Customer:",
        bg="#F2F5F9",
        font=("Arial", 11, "bold")
    ).pack(side="left", padx=5)

    search_entry = tk.Entry(search_frame, width=30)
    search_entry.pack(side="left", padx=5)

    # Customer Table
    table_frame = tk.Frame(window)
    table_frame.pack(fill="both", expand=True, padx=20, pady=10)

    columns = ("ID", "Name", "Phone", "Address")

    table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings"
    )

    for col in columns:
        table.heading(col, text=col)

    table.column("ID", width=50)
    table.column("Name", width=180)
    table.column("Phone", width=150)
    table.column("Address", width=250)

    table.pack(fill="both", expand=True)

    # Clear Form
    def clear_form():
        name_entry.delete(0, tk.END)
        phone_entry.delete(0, tk.END)
        address_entry.delete(0, tk.END)

    # Load Customers
    def load_customers(search=""):

        for item in table.get_children():
            table.delete(item)

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM customers
            WHERE name LIKE ? OR phone LIKE ?
            ORDER BY id DESC
        """, (f"%{search}%", f"%{search}%"))

        records = cursor.fetchall()
        conn.close()

        for record in records:
            table.insert("", "end", values=record)

    # Add Customer
    def add_customer():

        name = name_entry.get().strip()
        phone = phone_entry.get().strip()
        address = address_entry.get().strip()

        if not name or not phone:
            messagebox.showwarning(
                "Warning",
                "Please enter customer name and phone number."
            )
            return

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO customers (name, phone, address)
            VALUES (?, ?, ?)
        """, (name, phone, address))

        conn.commit()
        conn.close()

        messagebox.showinfo("Success", "Customer added successfully!")

        clear_form()
        load_customers(search_entry.get().strip())

    # Select Customer
    def select_customer(event):

        selected = table.selection()

        if not selected:
            return

        values = table.item(selected[0], "values")

        clear_form()

        name_entry.insert(0, values[1])
        phone_entry.insert(0, values[2])
        address_entry.insert(0, values[3])

    table.bind("<<TreeviewSelect>>", select_customer)

    # Edit Customer
    def edit_customer():

        selected = table.selection()

        if not selected:
            messagebox.showwarning(
                "Warning",
                "Please select a customer first."
            )
            return

        customer_id = table.item(selected[0], "values")[0]

        name = name_entry.get().strip()
        phone = phone_entry.get().strip()
        address = address_entry.get().strip()

        if not name or not phone:
            messagebox.showwarning(
                "Warning",
                "Name and phone number are required."
            )
            return

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE customers
            SET name = ?, phone = ?, address = ?
            WHERE id = ?
        """, (name, phone, address, customer_id))

        conn.commit()
        conn.close()

        messagebox.showinfo("Success", "Customer updated successfully!")

        clear_form()
        load_customers(search_entry.get().strip())

    # Delete Customer
    def delete_customer():

        selected = table.selection()

        if not selected:
            messagebox.showwarning(
                "Warning",
                "Please select a customer first."
            )
            return

        customer_id = table.item(selected[0], "values")[0]

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this customer?"
        )

        if not confirm:
            return

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM customers WHERE id = ?",
            (customer_id,)
        )

        conn.commit()
        conn.close()

        clear_form()
        load_customers(search_entry.get().strip())

        messagebox.showinfo("Success", "Customer deleted successfully!")

    # Search Button
    def search_customer():
        load_customers(search_entry.get().strip())

    # Buttons
    button_frame = tk.Frame(window, bg="#F2F5F9")
    button_frame.pack(pady=12)

    tk.Button(
        button_frame,
        text="Add Customer",
        command=add_customer,
        bg="#193B59",
        fg="white",
        width=15
    ).pack(side="left", padx=5)

    tk.Button(
        button_frame,
        text="Edit Customer",
        command=edit_customer,
        bg="#247A55",
        fg="white",
        width=15
    ).pack(side="left", padx=5)

    tk.Button(
        button_frame,
        text="Delete Customer",
        command=delete_customer,
        bg="#B33A3A",
        fg="white",
        width=15
    ).pack(side="left", padx=5)

    tk.Button(
        search_frame,
        text="Search",
        command=search_customer,
        bg="#193B59",
        fg="white"
    ).pack(side="left", padx=5)

    tk.Button(
        search_frame,
        text="Show All",
        command=lambda: [
            search_entry.delete(0, tk.END),
            load_customers()
        ]
    ).pack(side="left", padx=5)

    load_customers()