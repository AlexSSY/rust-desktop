import customtkinter
import requests


app = customtkinter.CTk()
app.geometry("400x200")

# Configure column 0 to expand when the window is resized
app.grid_columnconfigure(0, weight=1)
app.grid_columnconfigure(1, weight=1)

label1 = customtkinter.CTkLabel(app, text="Username:")
label1.grid(row=0, column=0, padx=10, pady=10)

username = customtkinter.CTkEntry(app)
username.grid(row=1, column=0, padx=10, pady=10)

label2 = customtkinter.CTkLabel(app, text="Password:")
label2.grid(row=0, column=1, padx=10, pady=10)

password = customtkinter.CTkEntry(app)
password.grid(row=1, column=1, padx=10, pady=10)

def log_in():
    global username
    global password
    credentials = {"username": username.get(), "password": password.get()}

    response = requests.post("http://127.0.0.1:8000/login", json=credentials)
    print(response.status_code)
    print(response.content)

button = customtkinter.CTkButton(app, text="Log In", command=log_in)
button.grid(row=2, column=0, columnspan=2, padx=10, pady=10)

if __name__ == "__main__":
    app.mainloop()
