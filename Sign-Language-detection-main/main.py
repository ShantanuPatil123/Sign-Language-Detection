import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import subprocess

def disable_event():
    pass

def run_one():
    global process_one
    process_one = subprocess.Popen(['python', 'temp2.py'])

def run_two():
    global process_two
    process_two = subprocess.Popen(['python', 'second.py'])

# Create main window
root = tk.Tk()
root.title("Sign Speaks")

# Set window size and position
window_width = 800
window_height = 400
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
x_coordinate = (screen_width / 2) - (window_width / 2)
y_coordinate = (screen_height / 10)  
root.geometry("%dx%d+%d+%d" % (window_width, window_height, x_coordinate, y_coordinate))

root.resizable(False, False)

root.attributes('-toolwindow', True)
root.attributes('-topmost', True)
root.protocol("WM_DELETE_WINDOW", disable_event)

background_color = "#6495ED"  
root.configure(background=background_color)

# Load logo image
logo_path = "logo.png"
logo_image = Image.open(logo_path)
logo_image = logo_image.resize((200, 150))  

new_image = Image.new("RGBA", logo_image.size, background_color)
new_image.paste(logo_image, (0, 0), logo_image)
logo_tk_image = ImageTk.PhotoImage(new_image)
label_logo = ttk.Label(root, image=logo_tk_image)
label_logo.pack(side="top", pady=10)

# Load left and right button images
left_button_path = "second.png"
left_button_image = Image.open(left_button_path)
left_button_image = left_button_image.resize((300, 200))  
left_button_tk_image = ImageTk.PhotoImage(left_button_image)

right_button_path = "one.png"
right_button_image = Image.open(right_button_path)
right_button_image = right_button_image.resize((300, 200))  
right_button_tk_image = ImageTk.PhotoImage(right_button_image)

# Create left and right buttons
left_button = ttk.Button(root, image=left_button_tk_image, command=run_one)
left_button.pack(side="left", padx=10)
right_button = ttk.Button(root, image=right_button_tk_image, command=run_two)
right_button.pack(side="right", padx=10)

root.mainloop()
