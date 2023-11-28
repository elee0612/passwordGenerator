import tkinter as tk
import random as rand
import string as st
from tkinter import PhotoImage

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
label = tk.Label(root, text='P a s s  G E N', font=custom_font, fg='#008000', bg='black')
label.pack(pady=20)

# Create a text field to display the generated password
text_field = tk.Text(root, height=1, width=30,font=("Arial", 16))
text_field.place(x=140, y=170)
text_field.configure(state="disabled")

# Function to generate and display a random password
def generate_password():
    if memorable_var.get() == 1 and length_var.get() == 1:  # If both "Memorable" and "Length" are selected
        desired_length = length_slider.get()
        with open("common-7-letter-words.txt", "r") as file:
            words = file.read().splitlines()
        password = ""
        while len(password) < desired_length:
            word = rand.choice(words)
            if len(password) + len(word) <= desired_length:
                password += word
            else:
                excess = len(password) + len(word) - desired_length
                password += word[:-excess]
        if special_characters_var.get() == 1 and numbers_var.get() == 1:
            # Remove the last four characters, add three numbers, and append a special character
            password = password[:-4] + ''.join(rand.choice(st.digits) for _ in range(3)) + rand.choice('!@##$%^&*()_+{}')
        elif special_characters_var.get() == 1:
            # Append a special character to the end
            password = password[:-1] + rand.choice('!@##$%^&*()_+{}')
        elif numbers_var.get() == 1:
            # Add three numbers to the end
            password += ''.join(rand.choice(st.digits) for _ in range(3))
    elif memorable_var.get() == 1:  # If only "Memorable" is selected
        with open("common-7-letter-words.txt", "r") as file:
            words = file.read().splitlines()
        password = " ".join(rand.choice(words) for _ in range(2))
        password = password.replace(" ", "")
        
        if special_characters_var.get() == 1 and numbers_var.get() == 1:
            # Remove the last four characters, add three numbers, and append a special character
            password = password[:-4] + ''.join(rand.choice(st.digits) for _ in range(3)) + rand.choice('!@##$%^&*()_+{}')
        elif special_characters_var.get() == 1:
            # Append a special character to the end
            password += rand.choice('!@##$%^&*()_+{}')
        elif numbers_var.get() == 1:
            # Add three numbers to the end
            password += ''.join(rand.choice(st.digits) for _ in range(3))
    else:  # If "Memorable" is not selected
        password_length = length_slider.get() if length_var.get() else rand.randint(10, 30)
        password = ''
        if numbers_var.get() == 1 and special_characters_var.get() == 1:
            characters = st.ascii_letters + '0123456789!@##$%^&*()_+{}'
        elif numbers_var.get() == 1:
            characters = st.ascii_letters + '0123456789'
        elif special_characters_var.get() == 1:
            characters = st.ascii_letters + '!@##$%^&*()_+{}'
        else:
            characters = st.ascii_letters
        while len(password) < password_length:
            password += rand.choice(characters)

    text_field.configure(state="normal")
    text_field.delete(1.0, tk.END)  # Clear any existing text in the text field
    text_field.insert(tk.END, password)
    text_field.configure(state="disabled")

# Create "Generate password" button
button = tk.Button(root, text="Generate Password", font=button_font, fg='#008000', bg='black', command=generate_password)
button.place(x=190, y=120)

# Create "Memorable" toggle button
memorable_var = tk.IntVar()
memorable_checkbutton = tk.Checkbutton(root, text="Memorable", variable=memorable_var, font=button_font, fg='#008000', bg='black')
memorable_checkbutton.place(x=100 , y=220)

# Create "Length" checkbox
length_var = tk.IntVar()
length_checkbox = tk.Checkbutton(root, text="Length", variable=length_var, font=button_font, fg='#008000', bg='black')
length_checkbox.place(x=100, y=260)

# Create "Special Characters" toggle button
special_characters_var = tk.IntVar()
special_characters_checkbutton = tk.Checkbutton(root, text="Special Characters", variable=special_characters_var, font=button_font, fg='#008000', bg='black')
special_characters_checkbutton.place(x=300, y=220)

# Create "Numbers" toggle button
numbers_var = tk.IntVar()
numbers_checkbutton = tk.Checkbutton(root, text="Numbers", variable=numbers_var, font=button_font, fg='#008000', bg='black')
numbers_checkbutton.place(x=300, y=260)

# Create the slider, hide it initially
length_slider = tk.Scale(root, from_=10, to=30, orient='horizontal')
length_slider.place(x=275, y=270)
length_slider.place_forget()  # Initially hide the slider

# Toggle slider visibility when "Length" checkbox is checked/unchecked
def toggle_slider_visibility():
    if length_var.get() == 1:
        length_slider.place(x=185, y=255)  # Show the slider
    else:
        length_slider.place_forget()  # Hide the slider

length_checkbox.config(command=toggle_slider_visibility)

# Function to copy the text from the text field to the right of it
def copy_text():
    password = text_field.get("1.0", tk.END).strip()
    root.clipboard_clear()
    root.clipboard_append(password)
    root.update()


copy_icon = PhotoImage(file='Images/copy_icon.png')
resized_icon = copy_icon.subsample(20, 21)
copy_button = tk.Button(root, image=resized_icon, bd=0, bg='#008000', command=copy_text)
copy_button.place(x=425, y=168)


# Start the GUI main event loop to display the window and handle events
root.mainloop()









