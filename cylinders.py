import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3


def open_cylinders():

    window = tk.Toplevel()
    window.title("Cylinder Management")
    window.geometry("850x600")
    window.configure(bg="#F2F5F9")

    selected_id = None

    # Database Connection
    def connect_db():
        return sqlite3.connect("gas_diary.db")

    # Heading
    heading = tk.Label(
        window,
        text="CYLINDER MANAGEMENT",
        font=("Arial", 20, "bold"),
        bg="#193B59",
        fg="white",
        pady=15
    )
    heading.pack(fill="x")

    # Form Frame
    form_frame = tk.Frame(window, bg="#F2F5F9")
    form_frame.pack(pady=15)

    # Cylinder Size
    tk.Label(
        form_frame,
        text="Cylinder Size:",
        font=("Arial", 11, "bold"),
        bg="#F2F5F9"
    ).grid(row=0, column=0, padx=10, pady=8)

    size_entry = tk.Entry(form_frame, width=25, font=("Arial", 11))
    size_entry.grid(row=0, column=1, padx=10, pady=8)

    # Quantity
    tk.Label(
        form_frame,
        text="Quantity:",
        font=("Arial", 11, "bold"),
        bg="#F2F5F9"
    ).grid(row=1, column=0, padx=10, pady=8)

    quantity_entry = tk.Entry(form_frame, width=25, font=("Arial", 11))
    quantity_entry.grid(row=1, column=1, padx=10, pady=8)

    # Price
    tk.Label(
        form_frame,
        text="Price:",
        font=("Arial", 11, "bold"),
        bg="#F2F5F9"
    ).grid(row=2, column=0, padx=10, pady=8)

    price_entry = tk.Entry(form_frame, width=25, font=("Arial", 11))
    price_entry.grid(row=2, column=1, padx=10, pady=8)

    # Search
    tk.Label(
        form_frame,
        text="Search Size:",
        font=("Arial", 11, "bold"),
        bg="#F2F5F9"
    ).grid(row=3, column=0, padx=10, pady=8)

    search_entry = tk.Entry(form_frame, width=25, font=("Arial", 11))
    search_entry.grid(row=3, column=1, padx=10, pady=8)

    # Table
    table_frame = tk.Frame(window)
    table_frame.pack(fill="both", expand=True, padx=20, pady=10)

    columns = ("ID", "Size", "Quantity", "Price")

    tree = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings",
        height=10
    )

    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=150, anchor="center")

    tree.pack(fill="both", expand=True)

    # Load Cylinders
    def load_cylinders(search=""):

        for item in tree.get_children():
            tree.delete(item)

        connection = connect_db()
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT * FROM cylinders
            WHERE size LIKE ?
            ORDER BY id DESC
            """,
            ("%" + search + "%",)
        )

        rows = cursor.fetchall()

        for row in rows:
            tree.insert("", "end", values=row)

        connection.close()

    # Clear Fields
    def clear_fields():

        nonlocal selected_id
        selected_id = None

        size_entry.delete(0, tk.END)
        quantity_entry.delete(0, tk.END)
        price_entry.delete(0, tk.END)

        tree.selection_remove(tree.selection())

    # Add Cylinder
    def add_cylinder():

        size = size_entry.get().strip()
        quantity = quantity_entry.get().strip()
        price = price_entry.get().strip()

        if not size or not quantity or not price:
            messagebox.showwarning(
                "Warning",
                "Please fill all fields!"
            )
            return

        try:
            quantity = int(quantity)
            price = float(price)

            if quantity < 0 or price < 0:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Error",
                "Enter a valid quantity and price!"
            )
            return

        connection = connect_db()
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO cylinders (size, quantity, price)
            VALUES (?, ?, ?)
            """,
            (size, quantity, price)
        )

        connection.commit()
        connection.close()

        messagebox.showinfo(
            "Success",
            "Cylinder added successfully!"
        )

        clear_fields()
        load_cylinders()

    # Select Table Row
    def select_cylinder(event):

        nonlocal selected_id

        selected = tree.selection()

        if not selected:
            return

        values = tree.item(selected[0], "values")

        selected_id = values[0]

        size_entry.delete(0, tk.END)
        size_entry.insert(0, values[1])

        quantity_entry.delete(0, tk.END)
        quantity_entry.insert(0, values[2])

        price_entry.delete(0, tk.END)
        price_entry.insert(0, values[3])

    tree.bind("<<TreeviewSelect>>", select_cylinder)

    # Update Cylinder
    def update_cylinder():

        if selected_id is None:
            messagebox.showwarning(
                "Warning",
                "Please select a cylinder first!"
            )
            return

        size = size_entry.get().strip()
        quantity = quantity_entry.get().strip()
        price = price_entry.get().strip()

        if not size or not quantity or not price:
            messagebox.showwarning(
                "Warning",
                "Please fill all fields!"
            )
            return

        try:
            quantity = int(quantity)
            price = float(price)

            if quantity < 0 or price < 0:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Error",
                "Enter a valid quantity and price!"
            )
            return

        connection = connect_db()
        cursor = connection.cursor()

        cursor.execute(
            """
            UPDATE cylinders
            SET size=?, quantity=?, price=?
            WHERE id=?
            """,
            (size, quantity, price, selected_id)
        )

        connection.commit()
        connection.close()

        messagebox.showinfo(
            "Success",
            "Cylinder updated successfully!"
        )

        clear_fields()
        load_cylinders()

    # Delete Cylinder
    def delete_cylinder():

        if selected_id is None:
            messagebox.showwarning(
                "Warning",
                "Please select a cylinder first!"
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this cylinder?"
        )

        if not confirm:
            return

        connection = connect_db()
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM cylinders WHERE id=?",
            (selected_id,)
        )

        connection.commit()
        connection.close()

        messagebox.showinfo(
            "Success",
            "Cylinder deleted successfully!"
        )

        clear_fields()
        load_cylinders()

    # Search Cylinders
    def search_cylinders():

        search = search_entry.get().strip()
        load_cylinders(search)

    # Buttons
    button_frame = tk.Frame(window, bg="#F2F5F9")
    button_frame.pack(pady=10)

    tk.Button(
        button_frame,
        text="Add Cylinder",
        command=add_cylinder,
        bg="#193B59",
        fg="white",
        width=15
    ).grid(row=0, column=0, padx=5)

    tk.Button(
        button_frame,
        text="Update Cylinder",
        command=update_cylinder,
        bg="#287A52",
        fg="white",
        width=15
    ).grid(row=0, column=1, padx=5)

    tk.Button(
        button_frame,
        text="Delete Cylinder",
        command=delete_cylinder,
        bg="#B83232",
        fg="white",
        width=15
    ).grid(row=0, column=2, padx=5)

    tk.Button(
        button_frame,
        text="Search",
        command=search_cylinders,
        bg="#555555",
        fg="white",
        width=15
    ).grid(row=0, column=3, padx=5)

    tk.Button(
        button_frame,
        text="Show All",
        command=lambda: load_cylinders(),
        bg="#555555",
        fg="white",
        width=15
    ).grid(row=0, column=4, padx=5)

    tk.Button(
        button_frame,
        text="Clear",
        command=clear_fields,
        bg="#777777",
        fg="white",
        width=15
    ).grid(row=1, column=2, padx=5, pady=8)

    # Load Data Initially
    load_cylinders()