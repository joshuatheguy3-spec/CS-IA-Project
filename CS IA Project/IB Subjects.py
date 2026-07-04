import customtkinter as ctk

app=ctk.CTk()
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")
app.geometry = ("650x700")
app.title = ("IB Subjects")

label = ctk.CTkLabel(app, text ="IB Subjects Interface: Please Choose the IB Subjects you would Like to Study:", font =("Calibri", 30, "bold") )
label.pack(pady=40)

IBSubjectsFrame = ctk.CTkFrame(app)
label = ctk.CTkLabel(app, text = "Group 1: Lang and Lit", font =("Calibri", 20, "bold"))
label.pack(pady=20)

button = ctk.CTkButton(app, text = "Language A: Literature", font = ("Calibri", 10))
button.pack(pady=10)
button = ctk.CTkButton(app, text = "Language A: Literature and Language", font =("Calibri", 10))
button.pack(pady=10)
button = ctk.CTkButton(app, text = "Literature and Performance", font =("Calibri",10))
button.pack(pady=10)

IBSubjectsFrame.pack(pady=10)



app.mainloop()


