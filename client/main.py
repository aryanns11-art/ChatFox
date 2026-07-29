import customtkinter as ctk
from login import LoginFrame
from register import RegisterFrame

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()

app.title("ConnectX")
app.geometry("500x600")
app.resizable(False, False)

login = LoginFrame(app)
register = RegisterFrame(app)

login.pack(expand=True)



def show_register():
    login.pack_forget()
    register.pack(expand=True)


def show_login():
    register.pack_forget()
    login.pack(expand=True)


login.register_button.configure(command=show_register)
register.login_button.configure(command=show_login)

app.mainloop()