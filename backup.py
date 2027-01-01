import tkinter as tk
from tkinter import filedialog, messagebox
import sqlite3
import os
import shutil


def open_backup():

    window = tk.Toplevel()
    window.title("Database Backup & Restore")
    window.geometry("650x450")
    window.configure(bg="#F2F5F9")

    heading = tk.Label(
        window,
        text="BACKUP & RESTORE SYSTEM",
        font=("Arial", 20, "bold"),
        bg="#F2F5F9",
        fg="#1E3A5F"
    )
    heading.pack(pady=35)

    info = tk.Label(
        window,
        text="Keep your application data safe",
        font=("Arial", 12),
        bg="#F2F5F9",
        fg="#555555"
    )
    info.pack(pady=10)

    def backup_database():

        database_file = "gas_diary.db"

        if not os.path.exists(database_file):
            messagebox.showerror(
                "Error",
                "Database file not found!"
            )
            return

        backup_file = filedialog.asksaveasfilename(
            defaultextension=".db",
            filetypes=[("Database Files", "*.db")],
            title="Save Database Backup"
        )

        if backup_file:

            try:
                source = sqlite3.connect(database_file)
                destination = sqlite3.connect(backup_file)

                with destination:
                    source.backup(destination)

                destination.close()
                source.close()

                messagebox.showinfo(
                    "Success",
                    "Database backup created successfully!"
                )

            except Exception as error:
                messagebox.showerror("Backup Error", str(error))

    def restore_database():

        backup_file = filedialog.askopenfilename(
            filetypes=[("Database Files", "*.db")],
            title="Select Backup File"
        )

        if not backup_file:
            return

        confirm = messagebox.askyesno(
            "Confirm Restore",
            "Restoring will replace your current database.\n"
            "Make sure you have a backup of current data.\n\n"
            "Do you want to continue?"
        )

        if not confirm:
            return

        try:
            test_connection = sqlite3.connect(backup_file)
            result = test_connection.execute(
                "PRAGMA integrity_check"
            ).fetchone()
            test_connection.close()

            if not result or result[0] != "ok":
                raise ValueError("Backup database is not valid.")

            current_file = "gas_diary.db"

            if os.path.exists(current_file):
                shutil.copy2(
                    current_file,
                    current_file + ".before_restore"
                )

            source = sqlite3.connect(backup_file)
            destination = sqlite3.connect(current_file)

            with destination:
                source.backup(destination)

            source.close()
            destination.close()

            messagebox.showinfo(
                "Success",
                "Database restored successfully!\n"
                "Please restart the application."
            )

        except Exception as error:
            messagebox.showerror("Restore Error", str(error))

    backup_button = tk.Button(
        window,
        text="Create Database Backup",
        command=backup_database,
        font=("Arial", 13, "bold"),
        width=28,
        height=2,
        bg="#2563EB",
        fg="white",
        cursor="hand2"
    )
    backup_button.pack(pady=20)

    restore_button = tk.Button(
        window,
        text="Restore Database Backup",
        command=restore_database,
        font=("Arial", 13, "bold"),
        width=28,
        height=2,
        bg="#16A34A",
        fg="white",
        cursor="hand2"
    )
    restore_button.pack(pady=20)

    close_button = tk.Button(
        window,
        text="Close",
        command=window.destroy,
        font=("Arial", 12, "bold"),
        width=15,
        height=1,
        bg="#DC2626",
        fg="white",
        cursor="hand2"
    )
    close_button.pack(pady=15)