import customtkinter as ctk # the python custom development toolkit
import calendar # Calendar module to genrate real calendar dates

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk() # app is an object of the class CTk

app.geometry("900x650") # geometry method to define the size of the Calendar
app.title("Calendar") # Setting a title for the calendar

label = ctk.CTkLabel(app, text="Calendar Interface", font=("Calibri", 30)) # the Main title of the calendar interface
label.pack(pady=40) # to format this label

currentYear = 2026 # the year for the Calendar to show
currentMonth = 7 # the month for the Calendar  to show

label = ctk.CTkLabel(app, text ="July 2026", font=("Calibri", 20))
label.pack(pady=20)

button = ctk.CTkButton(app, text = "< Prev", font = ("Calibri", 20, "bold"))
button.pack(pady = 30)

button = ctk.CTkButton(app, text = "Next >", font = ("Calibri", 20, "bold"))
button.pack(pady = 30)


month = calendar.monthcalendar(currentYear, currentMonth) # using the Calendar Module to display the days of the month and year 

calendarFrame = ctk.CTkFrame(app)
calendarFrame.pack(pady=10)

for row in range(len(month)): # For loop to loop through, the number of days for each month.
    for column in range(7):
        day = month[row][column]
        if day == 0:
            button = ctk.CTkButton(calendarFrame, text="", width=55, height=45, fg_color="transparent")
        else:
            button = ctk.CTkButton(calendarFrame, text=str(day), width=55, height=45)
        button.grid(row=row, column=column, padx=5, pady=5)


def previousMonth(): # function definition for the previous Month using a global variable for the value stored in currentMonth
    global currentMonth

    currentMonth -= 1

    if currentMonth < 1:
        currentMonth = 12
        currentYear -=1

def nextMonth(): # function defintion for the next month using a global variable for the value stored in currentMonth 
    global currentMonth

    currentMonth += 1

    if currentMonth > 12:
        currentMonth = 1
        currentYear +=1



app.mainloop() #crucial to display the GUI

