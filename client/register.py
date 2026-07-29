import customtkinter as ctk

class RegisterFrame(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master,width=420,height=500,corner_radius=15)

        self.pack_propagate(False)

        # ----------------Components----------------

        title = ctk.CTkLabel(self,text="ConnectX",font=("Arial", 30, "bold"))
        title.pack(pady=(40, 5))

        subtitle = ctk.CTkLabel(self,text="Create Account",font=("Arial",18,'italic'))
        subtitle.pack(pady=(0, 30))

        username_label = ctk.CTkLabel(self,text="Username")
        username_label.pack(anchor="w", padx=30)

        self.username_entry = ctk.CTkEntry(self,width=340,height=40,placeholder_text="Choose a username")
        self.username_entry.pack(pady=(5, 20))

        password_label = ctk.CTkLabel(self,text="Password")
        password_label.pack(anchor="w", padx=30)

        self.password_entry = ctk.CTkEntry(self,width=340,height=40,show="*",placeholder_text="Choose a password")
        self.password_entry.pack(pady=(5, 20))

        confirm_label = ctk.CTkLabel(self,text="Confirm Password")
        confirm_label.pack(anchor="w", padx=30)

        self.confirm_entry = ctk.CTkEntry(self,width=340,height=40,show="*",placeholder_text="Confirm your password")
        self.confirm_entry.pack(pady=(5, 30))

        self.register_button = ctk.CTkButton(self,text="Create Account",width=340,height=40)
        self.register_button.pack()

        login_label = ctk.CTkLabel(self,text="Already have an account?")
        login_label.pack(pady=(30, 5))

        self.login_button = ctk.CTkButton(self,text="Back to Login",width=170)
        self.login_button.pack()