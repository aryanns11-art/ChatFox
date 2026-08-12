import customtkinter as ctk
import socket
import threading


class ChatFrame(ctk.CTkFrame):

    def __init__(self,master):
        super().__init__(master)

        self.client = None
        self.username = None
        self.selected_user = None

#-------------------------------------------------------------------------------------------------

        self.grid_columnconfigure(0,weight=10)
        self.grid_columnconfigure(1,weight=25)
        self.grid_columnconfigure(2,weight=65)

        self.grid_rowconfigure(0,weight=1)

        #--------------------------------Sidebar------------------------------------

        self.sidebar = ctk.CTkFrame(self,corner_radius=0)
        self.sidebar.grid(row=0,column=0,sticky='nsew')

        self.avatar = ctk.CTkLabel(self.sidebar,text="👤",font=("Arial", 40))
        self.avatar.pack(pady=(30, 10))

        self.username_label = ctk.CTkLabel(self.sidebar,text='Guest',font=("Arial", 16, "bold"))
        self.username_label.pack(pady=(0, 30))

        self.home_btn = ctk.CTkButton(self.sidebar,text='Home')
        self.home_btn.pack(padx=10,pady=10)

        self.chat_btn = ctk.CTkButton(self.sidebar,text='Chats')
        self.chat_btn.pack(padx=10,pady=10)

        self.group_btn = ctk.CTkButton(self.sidebar,text='Groups')
        self.group_btn.pack(padx=10,pady=10)

        self.settings_btn = ctk.CTkButton(self.sidebar,text='Settings')
        self.settings_btn.pack(padx=10,pady=10)

        self.logout_btn = ctk.CTkButton(self.sidebar,text='Logout')
        self.logout_btn.pack(padx=10,pady=(200,20))


        #-------------------------------ChatList-------------------------------
                
        self.chat_list = ctk.CTkFrame(self,corner_radius=0)
        self.chat_list.grid(row=0,column=1,sticky='nsew')

        self.chat_list_label = ctk.CTkLabel(self.chat_list, text="Chats",font=("Arial", 24, "bold"))
        self.chat_list_label.pack(anchor='w',padx = 20 , pady=(25,15))

        self.search_entry = ctk.CTkEntry(self.chat_list,placeholder_text="Search Chats...")
        self.search_entry.pack(padx=20,pady=(0,20),fill='x')

        self.users_frame = ctk.CTkScrollableFrame(self.chat_list)
        self.users_frame.pack(fill="both", expand=True, padx=10, pady=5)

        #-------------------------Chatarea-------------------------
        
        self.chat_area = ctk.CTkFrame(self,corner_radius=0)
        self.chat_area.grid(row=0,column=2,sticky='nsew')

        self.chat_area.grid_rowconfigure(1, weight=1)
        self.chat_area.grid_columnconfigure(0, weight=1)
        
        self.chat_header = ctk.CTkFrame(self.chat_area, height=70, corner_radius=0)
        self.chat_header.grid(row=0, column=0, sticky="ew")
        self.chat_header.grid_propagate(False)
        
        self.chat_user = ctk.CTkLabel(self.chat_header, text="Select a chat", font=("Arial", 20, "bold"))
        self.chat_user.pack(side="left", padx=20)
        
        self.chat_status = ctk.CTkLabel(self.chat_header, text="", font=("Arial", 13))
        self.chat_status.pack(side="right", padx=20)
        
        self.messages = ctk.CTkTextbox(self.chat_area, state="disabled")
        self.messages.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)
        

        self.message_frame = ctk.CTkFrame(self.chat_area, height=70, corner_radius=0)
        self.message_frame.grid(row=2, column=0, sticky="ew", padx=10, pady=(0, 10))
        
        self.message_frame.grid_columnconfigure(0, weight=1)
        
        self.message_entry = ctk.CTkEntry(self.message_frame, placeholder_text="Type a message...")
        self.message_entry.grid(row=0, column=0, sticky="ew", padx=(10, 5), pady=15)
        
        self.send_button = ctk.CTkButton(self.message_frame, text="Send", width=90, command=self.send_message)
        self.send_button.grid(row=0, column=1, padx=(5, 10), pady=15)

        self.message_entry.bind("<Return>", lambda event: self.send_message())

#---------------------------------------------------------------------------------------------------------

    def update_user_list(self, users):
    
        for widget in self.users_frame.winfo_children():
            widget.destroy()
    
        for username in users:

            if username == self.username:
                continue
        
            user_button = ctk.CTkButton(self.users_frame, text=f"●  {username}", anchor="w", height=50, command=lambda name=username: self.select_user(name))
            user_button.pack(fill="x", pady=5)
            
#---------------------------------------------------------------------------------------------------------

    def select_user(self, username):
        
        self.selected_user = username
    
        self.chat_user.configure(text=f"👤 {username}")
        self.chat_status.configure(text="● Online")
    
        self.messages.configure(state="normal")
        self.messages.delete("1.0", "end")
        self.messages.configure(state="disabled")

#---------------------------------------------------------------------------------------------------------

    def connect_to_server(self, username): # Connects GUI to the socket server
        self.username = username

        HOST = "127.0.0.1"
        PORT = 5555

        self.client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.client.connect((HOST, PORT))

        message = self.client.recv(1024).decode().strip()

        if message == "USERNAME":
            self.client.sendall(f"{username}\n".encode())

        threading.Thread(target=self.receive_messages, daemon=True).start()

#-------------------------------------------------------------------------------------

    def send_message(self):  # Sends user's message to server

        message = self.message_entry.get().strip()

        if not message:
            return

        if not self.selected_user:
            self.display_message("Select a user first.")
            return

        if self.client:

            try:
                self.client.sendall(f"/msg {self.selected_user} {message}".encode())

            except Exception as error:

                print(f"Send error: {error}")
                self.display_message("Unable to send message.")

        self.message_entry.delete(0, "end")

#-------------------------------------------------------------------------------------

    def receive_messages(self):   # Continuously waits for messages coming from the server.

        buffer = ""

        while True:

            try:

                data = self.client.recv(1024).decode()

                if not data:
                    break

                buffer += data

                while "\n" in buffer:

                    message, buffer = buffer.split("\n", 1)

                    if not message:
                        continue

                    if message.startswith("USERLIST:"):

                        users = message.replace("USERLIST:", "", 1).split(", ")

                        self.after(0, self.update_user_list, users)

                    else:

                        self.after(0, self.display_message, message)

            except Exception as error:

                print(f"Receive error: {error}")
                break

#---------------------------------------------------------------------------------------------

    def display_message(self, message):  # Displays received message in chat box

        self.messages.configure(state="normal")
        self.messages.insert("end",message + "\n\n")
        self.messages.configure(state="disabled")
        self.messages.see("end")

#---------------------------------------------------------------------------------------------------

if __name__ == "__main__":

    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("green")

    app = ctk.CTk()

    app.title("ConnectX")
    app.geometry("1200x700")

    chat = ChatFrame(app)
    chat.pack(fill="both", expand=True)

    app.mainloop()