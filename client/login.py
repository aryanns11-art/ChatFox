import customtkinter as ctk

ctk.set_appearance_mode('dark')
ctk.set_default_color_theme('blue')

app = ctk.CTk()

app.title("ConnectX")
app.geometry('500x600')

#----------------------------------Frame----------------------------------------

login_frame = ctk.CTkFrame(app,width=420,height=500,corner_radius=15)
login_frame.pack(expand=True)
login_frame.pack_propagate(False)

#----------------------------------Components----------------------------------------

title = ctk.CTkLabel(login_frame,text="ConnectX",font=("New Times Roman",32,'bold'))
title.pack(pady=(40,5))

subtitle = ctk.CTkLabel(login_frame,text='Welcome Back!',font=("Arial",18,'italic'))
subtitle.pack(pady=(0,30))

username_label = ctk.CTkLabel(login_frame,text='Username')
username_label.pack(anchor='w',padx=50)

username_entry = ctk.CTkEntry(login_frame,width=380,height=40,placeholder_text='Enter username')
username_entry.pack(pady=(5,20))

password_label = ctk.CTkLabel(login_frame,text='Password',font=("Arial",14))
password_label.pack(anchor='w',padx=50)

password_entry = ctk.CTkEntry(login_frame,width=380,height=40,show='*',placeholder_text='Enter Password')
password_entry.pack(pady=(5,20))

login_button = ctk.CTkButton(login_frame,text="Login",width=380,height=40)
login_button.pack()

register_label = ctk.CTkLabel(login_frame,text="Don't have an account?")
register_label.pack(pady=(35, 5))

register_button = ctk.CTkButton(login_frame,text="Register",width=150)
register_button.pack()

app.mainloop()