# PASSWORD GENERATOR
# authors: Khalid Kofiro, Eric Lee, Sergio Alvarez Tapia
# created: September 2023
# last updated: November 2023

import tkinter as tk
import random as rand
import string as st
from tkinter import PhotoImage

# Create the main window
root = tk.Tk()
root.title('PASS GEN')
width = 600
height = 550
root.geometry(f"{width}x{height}")
root.configure(bg='black')

# Define fonts
custom_font = ("Super Brigade Chrome", 45)

button_font = ("Impact", 18)


# Create and place the 'PassGen' label
label = tk.Label(root, text='P a s s  G E N', font=custom_font, fg='#008000', bg='black')
label.place(x=20, y=20)

# Create a text field to display the generated password
text_field = tk.Text(root, height=1, width=30)
text_field.place(x=185, y=170)

# New variable to store personalized text
personalized_text = ""

# Function to generate and display a random password
def generate_password():
    global personalized_text
    if memorable_var.get() == 1 and length_var.get() == 1:
        # Calculate the desired length by checking the desired text length
        desired_length = length_slider.get() - len(personalized_text)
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
            # Add numbers and a special character to the end of the password
            password = password[:-4] + ''.join(rand.choice(st.digits) for _ in range(3)) + rand.choice('!@##$%^&*()_+{}')
        elif special_characters_var.get() == 1:
            # Add a special character to the end of the password
            password = password[:-1] + rand.choice('!@##$%^&*()_+{}')
        elif numbers_var.get() == 1:
            # Add three numbers to the end of the password
            password += ''.join(rand.choice(st.digits) for _ in range(3))
    elif memorable_var.get() == 1:
        # Generate a memorable password using common 7-letter words
        with open("common-7-letter-words.txt", "r") as file:
            words = file.read().splitlines()
            
        password = " ".join(rand.choice(words) for _ in range(2))
        password = password.replace(" ", "")
        if special_characters_var.get() == 1 and numbers_var.get() == 1:
            # Add numbers and a special character to the end of the password
            password = password[:-4] + ''.join(rand.choice(st.digits) for _ in range(3)) + rand.choice('!@##$%^&*()_+{}')
        elif special_characters_var.get() == 1:
            # Add a special character to the end of the password
            password += rand.choice('!@##$%^&*()_+{}')
        elif numbers_var.get() == 1:
            # Add three numbers to the end of the password
            password += ''.join(rand.choice(st.digits) for _ in range(3))
    else:
        # Generate a random password based on selected options
        password_length = length_slider.get() - len(personalized_text) if length_var.get() else rand.randint(10, 30)
        password = ''
        if numbers_var.get() == 1 and special_characters_var.get() == 1:
            # Include numbers and special characters in the password
            characters = st.ascii_letters + '0123456789!@##$%^&*()_+{}'
        elif numbers_var.get() == 1:
            # Include only letters and numbers in the password
            characters = st.ascii_letters + '0123456789'
        elif special_characters_var.get() == 1:
            # Include only letters and special characters in the password
            characters = st.ascii_letters + '!@##$%^&*()_+{}'
        else:
            # Include only letters in the password
            characters = st.ascii_letters
        while len(password) < password_length:
            password += rand.choice(characters)

    # Add personalized text to the beginning of the password
    password = personalized_text + password

    # Display the generated password
    text_field.delete(1.0, tk.END)
    text_field.insert(tk.END, password)

# Create and place the "Personalize" button
personalize_button = tk.Button(root, text="Personalize", font=button_font, fg='#008000', bg='black')
personalize_button.place(x=185, y=420)

# Create and place the text box for personalized text
personalize_text_box = tk.Entry(root)
personalize_text_box.place(x=300, y=425)
personalize_text_box.insert(0, "Type something")
personalize_text_box.place_forget()  # Initial text

# Toggle text box visibility when "Personalize" button is pressed
def toggle_text_box_visibility():
    global personalized_text
    if personalize_button["text"] == "Personalize":
        # Start personalizing by showing the text box
        personalize_button["text"] = "Stop Personalizing"
        personalize_text_box.place(x=280, y=475)
    else:
        # Stop personalizing by hiding the text box
        personalize_button["text"] = "Personalize"
        personalize_text_box.place_forget()
        personalized_text = personalize_text_box.get()

personalize_button.config(command=toggle_text_box_visibility)

# Create and place the "Generate Password" button
button = tk.Button(root, text="Generate Password", font=button_font, fg='#008000', bg='black', command=generate_password)
button.place(x=185, y=115)

# Create and place the "Memorable" toggle button
memorable_var = tk.IntVar()
memorable_checkbutton = tk.Checkbutton(root, text="Memorable", variable=memorable_var, font=button_font, fg='#008000', bg='black')
memorable_checkbutton.place(x=185, y=220)

# Create and place the "Length" checkbox
length_var = tk.IntVar()
length_checkbox = tk.Checkbutton(root, text="Length", variable=length_var, font=button_font, fg='#008000', bg='black')
length_checkbox.place(x=185, y=270)

# Create and place the "Special Characters" toggle button
special_characters_var = tk.IntVar()
special_characters_checkbutton = tk.Checkbutton(root, text="Special Characters", variable=special_characters_var, font=button_font, fg='#008000', bg='black')
special_characters_checkbutton.place(x=185, y=320)

# Create and place the "Numbers" toggle button
numbers_var = tk.IntVar()
numbers_checkbutton = tk.Checkbutton(root, text="Numbers", variable=numbers_var, font=button_font, fg='#008000',bg= 'black')
numbers_checkbutton.place(x=185, y=370)

# Create the length slider and initially hide it
length_slider = tk.Scale(root, from_=10, to=30, orient='horizontal')
length_slider.place(x=275, y=270)
length_slider.place_forget()

# Toggle slider visibility when "Length" checkbox is checked/unchecked
def toggle_slider_visibility():
    if length_var.get() == 1:
        # Show the slider when "Length" is checked
        length_slider.place(x=300, y=265)
        
        # If personalization is selected, adjust the length based on personalized text
        if personalize_button["text"] == "Stop Personalizing":
            adjust_length_with_personalization()
    else:
        # Hide the slider when "Length" is unchecked
        length_slider.place_forget()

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
copy_button.place(x=440, y=168)

# Start the GUI main event loop to display the window and handle events
root.mainloop()


'''
test
# Dictionary to store user credentials (for demonstration purposes, not suitable for a real-world scenario)
user_credentials = {}

# Function to save the generated password to the portfolio
def save_to_portfolio():
    password = text_field.get("1.0", tk.END).strip()
    if password:
        portfolio_text.insert(tk.END, password + "\n")

# Create a function to switch between generator and portfolio screens
def switch_to_generator():
    generator_frame.pack()
    portfolio_frame.pack_forget()

def switch_to_portfolio():
    portfolio_frame.pack()
    generator_frame.pack_forget()

# Create frames for the generator and portfolio screens
generator_frame = tk.Frame(root, bg='black')
portfolio_frame = tk.Frame(root, bg='black')

# Create "Save to Portfolio" button
save_button = tk.Button(generator_frame, text="Save to Portfolio", font=button_font, fg='#000000', bg='white', command=save_to_portfolio)
save_button.place(x=185, y=420)


# Portfolio screen widgets
portfolio_text = tk.Text(portfolio_frame, height=10, width=30)
portfolio_text.pack(pady=20)

# Create "Copy Password" button for the portfolio
def copy_password():
    selected_text = portfolio_text.get(tk.SEL_FIRST, tk.SEL_LAST)
    root.clipboard_clear()
    root.clipboard_append(selected_text)
    root.update()

copy_button = tk.Button(portfolio_frame, text="Copy Password", font=button_font, fg='#000000', bg='white', command=copy_password)
copy_button.pack()

# Create a button to switch to the generator screen from the portfolio
back_button = tk.Button(portfolio_frame, text="Back to Generator", font=button_font, fg='#000000', bg='white', command=switch_to_generator)
back_button.pack()

# Function to handle user registration
def register():
    username = username_entry.get()
    password = password_entry.get()

    if username and password:
        if username not in user_credentials:
            user_credentials[username] = password
            switch_to_generator()
        else:
            error_label.config(text="Username already exists")

# Function to handle user login
def login():
    username = username_entry.get()
    password = password_entry.get()

    if username and password:
        if username in user_credentials and user_credentials[username] == password:
            switch_to_generator()
        else:
            error_label.config(text="Invalid username or password")

# Login screen widgets
login_label = tk.Label(root, text='Login', font=custom_font, fg='#008000', bg='black')
login_label.place(x=250, y=150)

login_button = tk.Button(root, text="Login", font=button_font, fg='#000000', bg='white', command=login)
login_button.place(x=230, y=220)

# Registration screen widgets
register_label = tk.Label(root, text='Register', font=custom_font, fg='#008000', bg='black')
register_label.place(x=430, y=150)

register_button = tk.Button(root, text="Register", font=button_font, fg='#000000', bg='white', command=register)
register_button.place(x=410, y=220)

# Entry widgets for username and password
username_entry = tk.Entry(root, font=button_font)
username_entry.place(x=230, y=280)

password_entry = tk.Entry(root, show="*", font=button_font)
password_entry.place(x=230, y=320)

# Error label to display registration/login errors
error_label = tk.Label(root, text="", font=("Arial", 12), fg='red', bg='black')
error_label.place(x=200, y=370)



end test
'''









