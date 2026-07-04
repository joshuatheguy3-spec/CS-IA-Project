import customtkinter as ctk
import calendar
# Create the main window
app = ctk.CTk()
# Set the title
app.title("IB Study Planner")
# Set the window size
app.geometry("1000x700")
# Add a welcome label
title = ctk.CTkLabel(
    app,
    text="Welcome back to the IB Study Planner",
    font=("Arial", 24, "bold")
)
# Display the label
title.pack(pady=20)



label = ctk.CTkLabel(app,text = "Weekly Reminders", justify="center", font=("Arial", 20,"bold"))
label.pack(pady =20)
label_left =ctk.CTkLabel(app, text="Assignments", justify="left", font =("Arial",20,"bold"))
label_left.pack(pady=20, padx=20, anchor="w")
label_right =ctk.CTkLabel(app, text = "Daily Streak", justify ="right", font=("Arial",20,"bold"))
label_right.pack(pady =500, padx = 20, anchor="w")




# Keep the window open
app.mainloop()