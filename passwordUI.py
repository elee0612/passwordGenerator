import tkinter as tk
from tkinter import *

# Authors: Khalid, Sergio, Eric
# Password Generator Main UI Class

# If you're having import issues/trouble opening up the GUI go to terminal and type 'pip3 install tk'
# then try again, if it still doesn't work search up how to import/access tkinter on your pc

# Created the main window and set its title to 'PassGen'
root = tk.Tk()
root.title('PASS GEN')

# Set the dimensions (width/height) of the GUI window
width = 550
height = 350
root.geometry(f"{width}x{height}")

# Set the background color to black
root.configure(bg='black')

# Define a custom font
custom_font = ("Super Brigade Chrome", 45)

# Defined a button font
button_font = ("Arial", 15)

# Create a label for the header with the text 'PassGen' and customize the font
label = tk.Label(root, text='P a s s  G E N', font=custom_font, fg='#008000', bg='black')
label.pack(pady=20)  # Add padding to the label

# Create "Generate password" button
button = Button(root, text = "Generate password")

# Customizes button font and box
button = tk.Label(root, text = 'Generate password', font=button_font, fg='#000000', bg='white')
button.pack()

button.place(x = 185, y = 300)

# Create a text field to display the generated password
text_field = tk.Text(root, height=1, width=30)
text_field.place(x = 150, y = 250)

# Start the GUI main event loop to display the window and handle events
root.mainloop()
