import tkinter as tk
from tkinter import *
import random as rand
import string as st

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
button_font = ("Impact", 18)

# Create a label for the header with the text 'PassGen' and customize the font
label = tk.Label(root, text = 'P a s s  G E N', font = custom_font, fg = '#008000', bg = 'black')
label.pack(pady = 20)  # Add padding to the label

# Create a text field to display the generated password
text_field = tk.Text(root, height = 1, width = 30)
text_field.place(x = 160, y = 180)

# Function to generate and display a random password
def generate_password(): # Check if the "Length (10-30)" toggle is on
    if password_length_var.get() == 1:
        password_length = rand.randint(10, 30)  # Generate a random length between 10 and 30
    else:
        password_length = 10 # Generate a random password of only length 10
    
    if memorable_var.get() == 1:  # Check if the "Memorable" toggle is on
        with open("common-7-letter-words.txt", "r") as file:
            words = file.read().splitlines()
        password = " ".join(rand.choice(words) for _ in range(2))
        password = password.replace(" ", "")
    else:
        characters = st.ascii_letters + '!@#$%^&*()_+-=[]]|;:,.<>?' + '0123456789'
        password = "".join(rand.choice(characters) for _ in range(password_length))
    text_field.delete(1.0, tk.END)  # Clear any existing text in the text field
    text_field.insert(tk.END, password)

# Create "Generate password" button

button = tk.Button(root, text = "Generate Password", command = generate_password, font=button_font, fg='#008000', bg='#222222')
button.pack()
button.place(x = 185, y = 120)

# Create "Memorable" toggle button
memorable_var = tk.IntVar()
memorable_checkbutton = tk.Checkbutton(root, text="Memorable", variable=memorable_var, font=button_font,
                                       fg='#008000', bg='black')
memorable_checkbutton.place(x = 80, y = 220)

# Create password "Length (10-30)" toggle box
password_length_var = tk.IntVar()
password_length_checkbutton = tk.Checkbutton(root, text="Length (10-30)", variable=password_length_var, font=button_font,
                                       fg='#008000', bg='black')
password_length_checkbutton.place(x = 220, y = 220)

# Start the GUI main event loop to display the window and handle events
root.mainloop()
