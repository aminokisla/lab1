import tkinter as tk
from tkinter import messagebox
import sqlite3

class BankManagementApp:
    def __init__(self, root):
        #инициализация главного окна приложения
        self.root = root
        self.root.title("Bank Management System")  #установка заголовка окна

        #подключение к базе данных SQLite
        self.conn = sqlite3.connect("bank_management.db")
        self.cursor = self.conn.cursor()
        self.create_table()

        #переменные для хранения данных из полей ввода
        self.account_number = tk.StringVar()  #номер счета
        self.name = tk.StringVar()  #имя владельца счета
        self.balance = tk.StringVar()  #баланс счета

        #создание элементов пользовательского интерфейса

        #поле для ввода номера счета
        tk.Label(root, text="Account Number").grid(row=0, column=0, padx=10, pady=10)
        tk.Entry(root, textvariable=self.account_number).grid(row=0, column=1, padx=10, pady=10)

        #поле для ввода имени владельца
        tk.Label(root, text="Name").grid(row=1, column=0, padx=10, pady=10)
        tk.Entry(root, textvariable=self.name).grid(row=1, column=1, padx=10, pady=10)

        #поле для ввода баланса
        tk.Label(root, text="Balance").grid(row=2, column=0, padx=10, pady=10)
        tk.Entry(root, textvariable=self.balance).grid(row=2, column=1, padx=10, pady=10)

        #кнопки управления
        tk.Button(root, text="Add Account", command=self.add_account).grid(row=3, column=0, padx=10, pady=10)
        tk.Button(root, text="View Accounts", command=self.view_accounts).grid(row=3, column=1, padx=10, pady=10)
        tk.Button(root, text="Delete Account", command=self.delete_account).grid(row=3, column=2, padx=10, pady=10)

        #listbox для отображения списка счетов
        self.accounts_listbox = tk.Listbox(root)
        self.accounts_listbox.grid(row=4, column=0, columnspan=3, padx=10, pady=10, sticky="nsew")

    def create_table(self):
        self.cursor.execute(
            '''CREATE TABLE IF NOT EXISTS accounts
               (account_number TEXT PRIMARY KEY,  #номер счета (первичный ключ)
                name TEXT,                        #имя владельца
                balance REAL)'''                  #баланс счета
        )
        self.conn.commit()  #сохранение изменений в БД

    def add_account(self):
        #получение данных из полей ввода
        account_number = self.account_number.get()
        name = self.name.get()
        balance = self.balance.get()

        #проверка, что все поля заполнены
        if account_number and name and balance:
            try:
                #выполнение SQL-запроса для вставки данных
                self.cursor.execute(
                    "INSERT INTO accounts (account_number, name, balance) VALUES (?, ?, ?)",
                    (account_number, name, balance)
                )
                self.conn.commit()
                messagebox.showinfo("Success", "Account added successfully")
                self.clear_entries()  #очистка полей ввода
            except sqlite3.IntegrityError:
                #обработка ошибки дублирования номера счета
                messagebox.showerror("Error", "Account number already exists")
        else:
            #ошибка, если не все поля заполнены
            messagebox.showerror("Error", "Please fill all fields")

    def view_accounts(self):
        self.accounts_listbox.delete(0, tk.END)  #очистка текущего списка
        self.cursor.execute("SELECT * FROM accounts")  #запрос всех записей из таблицы
        accounts = self.cursor.fetchall()  #получение всех результатов
        for account in accounts:
            #добавление каждой записи в listbox
            self.accounts_listbox.insert(tk.END, account)

    def delete_account(self):
        selected_account = self.accounts_listbox.get(tk.ACTIVE)  #получение выбранного элемента
        if selected_account:
            #удаление счета по номеру
            self.cursor.execute("DELETE FROM accounts WHERE account_number = ?", (selected_account[0],))
            self.conn.commit()
            messagebox.showinfo("Success", "Account deleted successfully")
            self.view_accounts()

    def clear_entries(self):
        self.account_number.set("")
        self.name.set("")
        self.balance.set("")

if __name__ == "__main__":
    root = tk.Tk()  #создание главного окна
    app = BankManagementApp(root)  #создание экземпляра приложения
    root.mainloop()  #запуск главного цикла обработки событий