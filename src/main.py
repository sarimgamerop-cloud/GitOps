import customtkinter
import github

# defining a window:
app = customtkinter.CTk()

# defining window properties
app.title("GitOps")
app.geometry("800x500")

button1 = customtkinter.CTkButton(app, text="idk why im created")
button1.grid(row=0, column=0)


# -- a defined loop to keep the window running --
app.mainloop()