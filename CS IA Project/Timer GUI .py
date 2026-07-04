import customtkinter as ctk # the built-in development kit for customisation

import time # time module for the timer


app = ctk.CTk()
ctk.set_appearance_mode("dark")# the entire appearance to be in dark mode or black
ctk.set_default_color_theme("blue")# buttons to be in Blue

minutes = 30 # the time that is on the GUI in minutes
seconds = 0# the time that is on the GUI in seconds




def start_timer(): # the function definition for the timer to start
    timerLabel.configure(text="00:00")
    app.after(100, update_timer) # for the timer to update every 1000 miliseconds which is 1 second
    print("Timer started!")  # Placeholder for timer functionality

def update_timer(): # the function definition to update the timer
    global minutes, seconds

    # Update the label
    timerLabel.configure(text=f"{minutes:02}:{seconds:02}") # format it in a digital way

    #  Decrease the timer here by decreasing every 1 second
    if seconds ==0:
        if minutes>0:
            minutes -=1
            seconds = 59
        else: 
            return
    else:
        seconds -=1


    # Run this function again in 1 second
    app.after(1000, update_timer)#1000, milliseconds =1 second
    

def stop_timer(): # function definition to stop the timer
    timerLabel.configure(text="00:00")
    app.after(start_timer==0, stop_timer)
    print("Timer stopped!")  # To see if the button has worked



app.geometry("1500x900")
app.title("Timer interface")

titleFrame =ctk.CTkFrame(app)
titleFrame.grid(row =0, column=1, columnspan =2)

leftFrame = ctk.CTkFrame(app)
leftFrame.grid(row=3, column=0, padx=20, pady=20, sticky ="nsew")

middleFrame = ctk.CTkFrame(app)
middleFrame.grid(row=4, column=2, padx=10, pady=10, sticky ="nsew")

bottomrightFrame = ctk.CTkFrame(app)
bottomrightFrame.grid(row=6, column=4, columnspan=2, pady=10, sticky ="nsew")

bottomleftFrame =ctk.CTkFrame(app)
bottomleftFrame.grid(row=6, column = 0, columnspan=1, pady=10, sticky ="nsew")

label = ctk.CTkLabel(titleFrame, text = "Timer Interface: Please choose the Amount of Time you want to Study Today", font = ("Calibri", 40)) # the app title
label.grid(row = 1, column=0, columnspan=2, pady=30)# the app title


startButton = ctk.CTkButton(leftFrame, text = "Start Study Session", command = start_timer, font = ("Calibri", 30))# function call to execute the timer to start it
startButton.pack(pady=30) #start Button to start the timer


stopButton = ctk.CTkButton(leftFrame, text = "Stop Study Session", command = stop_timer, font = ("Calibri", 30)) # function call to execute the timer and stop it
stopButton.pack(pady=30) # Stop Button to stop the timer

homeButton = ctk.CTkButton(bottomrightFrame, text ="Go to Home Screen", font = ("Calibri", 30)) # the home screen button to lead to the main dashboard
homeButton.pack(pady=30) 

assignmentButton = ctk.CTkButton(bottomrightFrame, text = "Go to assignment/Tasks", font = ("Calibri",30)) # the button to lead to tasks interface
assignmentButton.pack(pady = 30)



timerOptions = ["30:00 min", "60:00 min","90:00 min"]

timerComboBox = ctk.CTkComboBox(middleFrame,values=timerOptions)
timerLabel = ctk.CTkLabel(middleFrame, text="30:00", font =("Calibri", 250))
timerLabel.pack(expand=True)
timerComboBox.set("30:00 min")     # Default option
timerComboBox.pack(pady=10)



subjects = ["Chemistry HL", "Math AA SL", "English HL", "Computer Science SL", "Economics HL","Spanish SL"]
for i in range(len(subjects)):
    button =ctk.CTkButton(bottomleftFrame, text =subjects[i], width =140)
    button.pack(pady=10)


app.mainloop() # crucial to display the window