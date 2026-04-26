import tkinter as tk
from PIL import Image, ImageTk
import os

def show_images():
    # Get the word entered by the user
    word = entry_word.get().upper()
    
    # Clear any previous images from the frame
    clear_frame()
    
    # Iterate through each character in the word
    for char in word:
        if char == " ":  # If the character is a space, add some space in the frame
            space_label = tk.Label(frame, width=10)  # Adjust width as needed
            space_label.pack(side="left")
        else:
            # Check if there is an image corresponding to the character
            image_path = os.path.join("Alpha_data", f"{char}.jpg")
            if os.path.isfile(image_path):
                # Load and display the image
                image = Image.open(image_path)
                image = image.resize((100, 100))  # Adjust size as needed
                photo = ImageTk.PhotoImage(image)
                label = tk.Label(frame, image=photo)
                label.image = photo  # Keep a reference to prevent garbage collection
                label.pack(side="left")

def clear_frame():
    # Clear all widgets (images) from the frame
    for widget in frame.winfo_children():
        widget.pack_forget()

# Create main window
root = tk.Tk()
root.title("Show Alphabet Images")

# Create a frame for displaying images
frame = tk.Frame(root)
frame.pack(pady=10)

# Create label and entry for entering word
label_word = tk.Label(root, text="Enter a word:")
label_word.pack()
entry_word = tk.Entry(root)
entry_word.pack()

# Create button to show images
button_show = tk.Button(root, text="Show Images", command=show_images)
button_show.pack(pady=10)

root.mainloop()
