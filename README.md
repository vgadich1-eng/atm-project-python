import tkinter as tk
from tkinter import messagebox, simpledialog


class ATMSimulator:
    def __init__(self, root):
        self.root = root
        self.root.title("ATM Simulator")
        self.root.geometry("450x600")
        self.root.resizable(False, False)
        self.root.configure(bg="#101827")

        self.pin = "1234"
        self.balance = 10000
        self.history = []

        self.login_screen()

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def create_button(self, text, command, color="#2563eb"):
        button = tk.Button(
            self.root,
            text=text,
            command=command,
            font=("Arial", 14, "bold"),
            bg=color,
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            width=22,
            height=2,
            relief="flat",
            cursor="hand2"
        )
        button.pack(pady=8)

    def heading(self, text):
        tk.Label(
            self.root,
            text=text,
            font=("Arial", 26, "bold"),
            bg="#101827",
            fg="#38bdf8"
        ).pack(pady=30)

    # Login Screen
    def login_screen(self):
        self.clear_screen()
        self.heading("ATM SIMULATOR")

        tk.Label(
            self.root,
            text="Enter your 4-digit PIN",
            font=("Arial", 15),
            bg="#101827",
            fg="white"
        ).pack(pady=15)

        self.pin_entry = tk.Entry(
            self.root,
            show="*",
            font=("Arial", 20),
            justify="center",
            width=12
        )
        self.pin_entry.pack(pady=15)
        self.pin_entry.focus()

        self.create_button("Login", self.login)
        self.create_button("Exit", self.root.destroy, "#dc2626")

        self.root.bind("<Return>", lambda event: self.login())

    def login(self):
        entered_pin = self.pin_entry.get()

        if entered_pin == self.pin:
            self.root.unbind("<Return>")
            messagebox.showinfo("Success", "Login Successful!")
            self.main_menu()
        else:
            messagebox.showerror("Error", "Incorrect PIN!")
            self.pin_entry.delete(0, tk.END)

    # Main Menu
    def main_menu(self):
        self.clear_screen()
        self.heading("Main Menu")

        self.create_button("Check Balance", self.check_balance)
        self.create_button("Withdraw Money", self.withdraw)
        self.create_button("Deposit Money", self.deposit)
        self.create_button("Transaction History", self.show_history)
        self.create_button("Change PIN", self.change_pin)
        self.create_button("Logout", self.login_screen, "#dc2626")

    # Check Balance
    def check_balance(self):
        messagebox.showinfo(
            "Account Balance",
            f"Available Balance: ₹{self.balance:.2f}"
        )

    # Withdraw Money
    def withdraw(self):
        amount = simpledialog.askinteger(
            "Withdraw",
            "Enter withdrawal amount:",
            minvalue=1,
            parent=self.root
        )

        if amount is None:
            return

        if amount > self.balance:
            messagebox.showerror(
                "Error", "Insufficient Balance!"
            )
        else:
            self.balance -= amount
            self.history.append(f"Withdrawal: -₹{amount}")

            messagebox.showinfo(
                "Success",
                f"Withdrawal Successful!\n"
                f"Amount: ₹{amount}\n"
                f"Remaining Balance: ₹{self.balance}"
            )

    # Deposit Money
    def deposit(self):
        amount = simpledialog.askinteger(
            "Deposit",
            "Enter deposit amount:",
            minvalue=1,
            parent=self.root
        )

        if amount is None:
            return

        self.balance += amount
        self.history.append(f"Deposit: +₹{amount}")

        messagebox.showinfo(
            "Success",
            f"Deposit Successful!\n"
            f"Updated Balance: ₹{self.balance}"
        )

    # Transaction History
    def show_history(self):
        if not self.history:
            messagebox.showinfo(
                "History", "No transactions available."
            )
        else:
            messagebox.showinfo(
                "Transaction History",
                "\n".join(self.history)
            )

    # Change PIN
    def change_pin(self):
        old_pin = simpledialog.askstring(
            "Change PIN",
            "Enter current PIN:",
            show="*",
            parent=self.root
        )

        if old_pin is None:
            return

        if old_pin != self.pin:
            messagebox.showerror("Error", "Incorrect PIN!")
            return

        new_pin = simpledialog.askstring(
            "New PIN",
            "Enter new 4-digit PIN:",
            show="*",
            parent=self.root
        )

        if new_pin is None:
            return

        if len(new_pin) == 4 and new_pin.isdigit():
            self.pin = new_pin
            messagebox.showinfo(
                "Success", "PIN Changed Successfully!"
            )
        else:
            messagebox.showerror(
                "Error", "PIN must contain exactly 4 digits."
            )


# Main Program
if __name__ == "__main__":
    root = tk.Tk()
    atm = ATMSimulator(root)
    root.mainloop()
    
