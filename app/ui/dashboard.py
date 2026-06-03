import customtkinter as ctk
from tkinter import messagebox

from app.services.session_service import SessionService
from app.services.transaction_service import TransactionService
from app.services.analytics_service import AnalyticsService
from app.services.export_service import ExportService


class Dashboard:

    def __init__(self):

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.root = ctk.CTk()
        self.root.title("FinTrack Pro - Enterprise Dashboard")
        self.root.geometry("900x650")

        self.user_id = SessionService.get_user_id()
        self.username = SessionService.get_username()

        # HEADER
        ctk.CTkLabel(
            self.root,
            text=f"FINTRACK PRO | {self.username}",
            font=("Arial", 22)
        ).pack(pady=10)

        # KPI FRAME
        self.kpi_frame = ctk.CTkFrame(self.root)
        self.kpi_frame.pack(pady=10, fill="x")

        self.load_kpis()

        # SEARCH BAR
        self.search = ctk.CTkEntry(self.root, placeholder_text="Search by category...")
        self.search.pack(pady=5)

        ctk.CTkButton(self.root, text="Search", command=self.load_table).pack(pady=5)

        # TABLE FRAME
        self.table_frame = ctk.CTkScrollableFrame(self.root, width=850, height=250)
        self.table_frame.pack(pady=10)

        # ACTIONS
        ctk.CTkButton(self.root, text="Add Income", command=lambda: self.add("income")).pack(pady=3)
        ctk.CTkButton(self.root, text="Add Expense", command=lambda: self.add("expense")).pack(pady=3)
        ctk.CTkButton(self.root, text="Export CSV", command=self.export).pack(pady=3)
        ctk.CTkButton(self.root, text="Financial Score", command=self.score).pack(pady=3)
        ctk.CTkButton(self.root, text="Logout", command=self.logout).pack(pady=3)

        self.load_table()

    # ---------------- KPI ----------------

    def load_kpis(self):

        data = AnalyticsService.get_monthly_summary(self.user_id)

        ctk.CTkLabel(self.kpi_frame, text=f"Income: ₹{data['income']}").pack(side="left", padx=20)
        ctk.CTkLabel(self.kpi_frame, text=f"Expense: ₹{data['expense']}").pack(side="left", padx=20)
        ctk.CTkLabel(self.kpi_frame, text=f"Savings: ₹{data['savings']}").pack(side="left", padx=20)

    # ---------------- TABLE ----------------

    def load_table(self):

        for widget in self.table_frame.winfo_children():
            widget.destroy()

        search = self.search.get()

        data = TransactionService.get_transactions(self.user_id, search)

        headers = ["Type", "Amount", "Category", "Description", "Date"]

        for h in headers:
            ctk.CTkLabel(self.table_frame, text=h, font=("Arial", 12, "bold")).pack()

        for row in data:

            text = f"{row['type']} | ₹{row['amount']} | {row['category']} | {row['description']} | {row['date']}"

            ctk.CTkLabel(self.table_frame, text=text).pack(anchor="w")

    # ---------------- ADD ----------------

    def add(self, t_type):

        win = ctk.CTkToplevel(self.root)
        win.geometry("300x250")

        amt = ctk.CTkEntry(win, placeholder_text="Amount")
        amt.pack()

        cat = ctk.CTkEntry(win, placeholder_text="Category")
        cat.pack()

        desc = ctk.CTkEntry(win, placeholder_text="Description")
        desc.pack()

        def save():

            try:
                amount = float(amt.get())
            except:
                messagebox.showerror("Error", "Invalid amount")
                return

            TransactionService.add_transaction(
                self.user_id,
                t_type,
                amount,
                cat.get(),
                desc.get()
            )

            messagebox.showinfo("Success", "Added")
            win.destroy()
            self.load_table()
            self.load_kpis()

        ctk.CTkButton(win, text="Save", command=save).pack()

    # ---------------- EXPORT ----------------

    def export(self):

        file = ExportService.export_csv(self.user_id)

        messagebox.showinfo("Exported", f"Saved as {file}")

    # ---------------- SCORE ----------------

    def score(self):

        data = AnalyticsService.financial_score(self.user_id)

        messagebox.showinfo(
            "Financial Score",
            f"Score: {data['score']}\nSavings Rate: {data['savings_rate']}%"
        )

    # ---------------- LOGOUT ----------------

    def logout(self):

        SessionService.logout()
        self.root.destroy()

        import tkinter as tk
        from app.ui.login_window import LoginWindow

        root = tk.Tk()
        LoginWindow(root, lambda: None)
        root.mainloop()

    def run(self):
        self.root.mainloop()