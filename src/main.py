import customtkinter
import github

class SidebarButton(customtkinter.CTkButton):
    def __init__(self, master, text, command, **kwargs):
        super().__init__(master=master, text=text, command=command, width=75, height=40)


class Sidebar(customtkinter.CTkFrame):
    def __init__(self,master, **kwargs):
        super().__init__(master, **kwargs)
        self.grid(row= 0, column= 0, sticky= 'nsw')
        self.label = customtkinter.CTkLabel(master=self, text="DashBoard")
        self.label.pack(pady= 10, padx=20)
    #define buttons here
        self.home_button = SidebarButton(self, 'home', self.on_home_click)
        self.home_button.pack(pady=10,padx=20)
    def on_home_click(self):
        print("hola")



class App(customtkinter.CTk):
    def __init__(self):
        super().__init__()
        self.geometry('800x800')
        self.title= 'Gitops'
        self.update()
        self.sidebar = Sidebar(master= self, width= 400, corner_radius=0)
        self.label = customtkinter.CTkLabel(master= self, text="hello world!")
app = App()
app.mainloop()

