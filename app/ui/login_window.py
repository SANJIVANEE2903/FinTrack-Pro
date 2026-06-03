import customtkinter as ctk
from tkinter import messagebox

from app.services.auth_service import AuthService
from app.services.session_service import SessionService


class LoginWindow:

    def __init__(self, root, on_success):

        self.root = root
        self.on_success = on_success

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.root.title("FinTrack Pro - Login")
        self.root.geometry("400x350")

        ctk.CTkLabel(
            root,
            text="FINTRACK PRO",
            font=("Arial", 24)
        ).pack(pady=20)

        self.username = ctk.CTkEntry(root, placeholder_text="Username")
        self.username.pack(pady=10)

        self.password = ctk.CTkEntry(root, placeholder_text="Password", show="*")
        self.password.pack(pady=10)

        ctk.CTkButton(root, text="Login", command=self.login).pack(pady=10)

    def login(self):

        user = AuthService.login_user(
            self.username.get(),
            self.password.get()
        )

        if user:

            SessionService.login(user["id"], user["username"])

            messagebox.showinfo("Success", "Login Successful")

            self.root.destroy()
            self.on_success()

        else:
            messagebox.showerror("Error", "Invalid Credentials")