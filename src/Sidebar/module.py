import customtkinter


class SidebarButton(customtkinter.CTkButton):
    def __init__(
        self, master, text, command, width=75, height=40, corner_radius=0, **kwargs
    ):
        super().__init__(
            master=master,
            text=text,
            command=command,
            width=width,
            height=height,
            corner_radius=corner_radius,
            **kwargs,
        )


class Sidebar(customtkinter.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)
        self.grid(row=0, column=0, sticky="nsew")
        self.configure(width=240)
        self.grid_propagate(False)
