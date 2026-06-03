import tkinter as tk

from app.database.seed import initialize_database
from app.ui.login_window import LoginWindow
from app.ui.dashboard import Dashboard


def start_dashboard():
    app = Dashboard()
    app.run()


def main():

    initialize_database()

    root = tk.Tk()

    LoginWindow(root, start_dashboard)

    root.mainloop()


if __name__ == "__main__":
    main()