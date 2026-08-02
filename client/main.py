import sys
import os
import customtkinter as ctk
from tkinter import messagebox

sys.path.append(os.path.abspath(".."))

from login import LoginFrame
from register import RegisterFrame
from server.auth import register, login
from chat import ChatFrame

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()

app.title("ConnectX")
app.geometry("500x600")
#app.resizable(False, False)

login_frame = LoginFrame(app)
register_frame = RegisterFrame(app)
chat_frame = ChatFrame(app)

login_frame.pack(expand=True)

#--------------------------------------------------------------------

def show_register():
    login_frame.pack_forget()
    register_frame.pack(expand=True)


def show_login():
    register_frame.pack_forget()
    login_frame.pack(expand=True)

#--------------------------------------------------------------------

def register_user():

    username = register_frame.username_entry.get().strip()
    password = register_frame.password_entry.get()
    confirm = register_frame.confirm_entry.get()

    if not username or not password or not confirm:
        messagebox.showwarning(
            "Missing Fields",
            "Please fill all fields.")
        return

    if password != confirm:
        messagebox.showerror(
            "Password Error",
            "Passwords do not match.")
        return

    success = register(username, password)

    if success:

        messagebox.showinfo(
            "Success",
            "Account created successfully.")

        register_frame.username_entry.delete(0, "end")
        register_frame.password_entry.delete(0, "end")
        register_frame.confirm_entry.delete(0, "end")

        show_login()

    else:

        messagebox.showerror(
            "Registration Failed",
            "Username already exists.")

#--------------------------------------------------------------------

def login_user():

    username = login_frame.username_entry.get().strip()
    password = login_frame.password_entry.get()

    if not username or not password:

        messagebox.showwarning(
            "Missing Fields",
            "Please enter username and password.")
        return

    if login(username, password):
        messagebox.showinfo(
            "Login Successful",
            f"Welcome {username}!")

        login_frame.pack_forget()

        chat_frame.username = username
        chat_frame.username_label.configure(text=username)

        chat_frame.pack(fill='both',expand=True)

        chat_frame.connect_to_server(username)

    else:
        messagebox.showerror(
            "Login Failed",
            "Invalid username or password.")

    login_frame.username_entry.delete(0, "end")
    login_frame.password_entry.delete(0, "end")

#--------------------------------------------------------------------

def handle_enter(event=None):

    if login_frame.winfo_ismapped():
        login_user()

    elif register_frame.winfo_ismapped():
        register_user()

#--------------------------------------------------------------------

login_frame.register_button.configure(command=show_register)
register_frame.login_button.configure(command=show_login)

login_frame.login_button.configure(command=login_user)
register_frame.register_button.configure(command=register_user)

app.bind("<Return>", handle_enter)

app.mainloop()