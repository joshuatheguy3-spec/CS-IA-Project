
import time

minutes = int(input("Enter minutes: "))  # prompts the user to input the number of minutes for the timer

seconds = minutes * 60 
minutes= seconds // 60  # calculates the number of minutes from the total seconds
while seconds > 0:  # loop continues until the timer reaches zero
    mins, secs = divmod(seconds, 60)  # divides the total seconds into minutes and seconds
    timer = '{:02d}:{:02d}'.format(mins, secs)  # formats the timer to display in MM:SS format
    print(timer, end="\r")  # prints the timer and overwrites the previous output
    time.sleep(1)  # waits for one second before continuing the loop
    seconds -= 1  # decrements the total seconds by one
