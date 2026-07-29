import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()

app.title("ConnectX - Register")
app.geometry("500x600")
app.resizable(False, False)

# ----------------Frame----------------

register_frame = ctk.CTkFrame(app,width=420,height=500,corner_radius=15)
register_frame.pack(expand=True)
register_frame.pack_propagate(False)

# ----------------Components----------------

title = ctk.CTkLabel(register_frame,text="ConnectX",font=("Arial", 30, "bold"))
title.pack(pady=(40, 5))

subtitle = ctk.CTkLabel(register_frame,text="Create Account",font=("Arial",18,'italic'))
subtitle.pack(pady=(0, 30))

username_label = ctk.CTkLabel(register_frame,text="Username")
username_label.pack(anchor="w", padx=30)

username_entry = ctk.CTkEntry(register_frame,width=340,height=40,placeholder_text="Choose a username")
username_entry.pack(pady=(5, 20))

password_label = ctk.CTkLabel(register_frame,text="Password")
password_label.pack(anchor="w", padx=30)

password_entry = ctk.CTkEntry(register_frame,width=340,height=40,show="*",placeholder_text="Choose a password")
password_entry.pack(pady=(5, 20))

confirm_label = ctk.CTkLabel(register_frame,text="Confirm Password")
confirm_label.pack(anchor="w", padx=30)

confirm_entry = ctk.CTkEntry(register_frame,width=340,height=40,show="*",placeholder_text="Confirm your password")
confirm_entry.pack(pady=(5, 30))

register_button = ctk.CTkButton(register_frame,text="Create Account",width=340,height=40)
register_button.pack()

login_label = ctk.CTkLabel(register_frame,text="Already have an account?")
login_label.pack(pady=(30, 5))

login_button = ctk.CTkButton(register_frame,text="Back to Login",width=170)
login_button.pack()

app.mainloop()