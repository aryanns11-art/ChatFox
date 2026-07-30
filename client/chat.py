import customtkinter as ctk


class ChatFrame(ctk.CTkFrame):

    def __init__(self,master):
        super().__init__(master)

        self.grid_columnconfigure(0,weight=10)
        self.grid_columnconfigure(1,weight=25)
        self.grid_columnconfigure(2,weight=65)

        self.grid_rowconfigure(0,weight=1)

        #--------------Sidebar--------------------

        self.sidebar = ctk.CTkFrame(self,corner_radius=0)
        self.sidebar.grid(row=0,column=0,sticky='nsew')

        self.sidebar_label = ctk.CTkLabel(self.sidebar,text='SideBar')
        self.sidebar_label.pack(pady=10)

        #--------------ChatList--------------------
                
        self.chat_list = ctk.CTkFrame(self,corner_radius=0)
        self.chat_list.grid(row=0,column=1,sticky='nsew')

        self.chat_list_label = ctk.CTkLabel(self.chat_list, text="Chat List")
        self.chat_list_label.pack(pady=10)

        #--------------Chatarea--------------------
        
        self.chat_area = ctk.CTkFrame(self,corner_radius=0)
        self.chat_area.grid(row=0,column=2,sticky='nsew')

        self.chat_area_label = ctk.CTkLabel(self.chat_area,text='ChatArea')
        self.chat_area_label.pack(pady=10)
        

if __name__ == "__main__":

    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("green")

    app = ctk.CTk()

    app.title("ConnectX")
    app.geometry("1200x700")

    chat = ChatFrame(app)
    chat.pack(fill="both", expand=True)

    app.mainloop()