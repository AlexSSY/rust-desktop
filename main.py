import customtkinter


def button_function():
    print("button pressed")

# Set the appearance mode (e.g., "System", "Light", "Dark")
customtkinter.set_appearance_mode("System") 
# Set the default color theme (e.g., "blue", "green", "dark-blue")
customtkinter.set_default_color_theme("blue")

app = customtkinter.CTk()
app.geometry("400x240")
app.title("CustomTkinter Example")

username = customtkinter.CTkTextbox(master=app, activate_scrollbars=False)
username.place()

button = customtkinter.CTkButton(master=app, text="Log In", command=button_function)
button.place(relx=0.5, rely=0.5, anchor=customtkinter.CENTER)

if __name__ == "__main__":
    app.mainloop()
