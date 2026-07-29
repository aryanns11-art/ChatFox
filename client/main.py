import customtkinter as ctk
from login import LoginFrame

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()

app.title("ConnectX")
app.geometry("500x600")

login = LoginFrame(app)
login.pack(expand=True)

app.mainloop()