import customtkinter
import github
from PIL import Image

from Pages.RepositoryPage import repo_page
from Sidebar.module import Sidebar, SidebarButton


class Buttons(Sidebar):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self.label = customtkinter.CTkLabel(
            master=self, text="DashBoard", font=("Google Sans Bold", 16)
        )
        self.label.pack(pady=10, padx=20)

        # <Repositories> Button with @development.png as icon
        self.repo_icon = customtkinter.CTkImage(
            Image.open("Icons/development.png"), size=(20, 20)
        )
        self.repo_button = SidebarButton(
            self,
            "Repositories",
            lambda: self.master.show_page(repo_page),
            image=self.repo_icon,
            compound="left",
            fg_color="#2b2b2b",
            hover_color="#242424",
            border_width=1,
            font=("Google Sans Medium", 15),
        )
        self.repo_button.pack(pady=1, fill="x")

        self.pull_icon = customtkinter.CTkImage(
            Image.open("Icons/pull-request.png"), size=(20, 20)
        )
        self.pullreqs_button = SidebarButton(
            self,
            "Pulls",
            self.on_home_click,
            image=self.pull_icon,
            compound="left",
            fg_color="#2b2b2b",
            hover_color="#242424",
            border_width=1,
            font=("Google Sans Medium", 15),
        )
        self.pullreqs_button.pack(pady=1, fill="x")

    def on_home_click(self):
        print("Yoo~")


class App(customtkinter.CTk):
    def __init__(self):
        super().__init__()

        self.geometry("900x700")

        self.grid_columnconfigure(0, minsize=200)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.sidebar = Buttons(self, width=200, corner_radius=0)
        self.content = customtkinter.CTkFrame(self, fg_color="#242424")
        self.content.grid(row=0, column=1, sticky="nsew")
        self.content.grid_rowconfigure(0, weight=1)
        self.content.grid_columnconfigure(0, weight=1)

    def show_page(self, page):
        for widget in self.content.winfo_children():
            widget.destroy()
        page(self.content).pack(fill="both", expand=True)

    def show_home(self):
        self.show_page(
            lambda master: customtkinter.CTkLabel(
                master, text="Home", font=("Google Sans Bold", 24)
            )
        )


app = App()
app.mainloop()
