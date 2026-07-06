import customtkinter


class repo_page(customtkinter.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")

        customtkinter.CTkLabel(self, text="================= ( Repositories ) =================", font=("Google Sans Bold", 24)).pack(pady=20)

        
