import customtkinter as ctk

class LoginFrame(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master, width=420, height=500, corner_radius=15)

        self.pack_propagate(False)

        title = ctk.CTkLabel(self, text="ConnectX", font=("New Times Roman", 32, "bold"))
        title.pack(pady=(40, 5))

        subtitle = ctk.CTkLabel(self, text="Welcome Back!", font=("Arial", 18, "italic"))
        subtitle.pack(pady=(0, 30))

        username_lab = ctk.CTkLabel(self, text="Username")
        username_lab.pack(anchor="w", padx=50)

        self.username_entry = ctk.CTkEntry(self, width=380, height=40, placeholder_text="Enter username")
        self.username_entry.pack(pady=(5, 20))

        password_lab = ctk.CTkLabel(self, text="Password", font=("Arial", 14))
        password_lab.pack(anchor="w", padx=50)

        self.password_entry = ctk.CTkEntry(self, width=380, height=40, show="*", placeholder_text="Enter Password")
        self.password_entry.pack(pady=(5, 20))

        self.login_button = ctk.CTkButton(self, text="Login", width=380, height=40)
        self.login_button.pack()

        register_label = ctk.CTkLabel(self, text="Don't have an account?")
        register_label.pack(pady=(35, 5))

        self.register_button = ctk.CTkButton(self, text="Register", width=150)
        self.register_button.pack()