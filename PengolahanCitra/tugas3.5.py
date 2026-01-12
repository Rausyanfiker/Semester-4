import tkinter as tk
from tkinter import filedialog
import cv2 as cv
import numpy as np

def scale_image():
    file_path = filedialog.askopenfilename()
    if file_path:
        try:
            height = int(height_entry.get())
            width = int(width_entry.get())
            if height < 1 or width < 1:
                raise ValueError("Height and width must be greater than 0")
            image = cv.imread(file_path)
            scaled_image = cv.resize(image, (width, height))
            concatenated_image = np.concatenate((image, scaled_image), axis=1)
            cv.imshow("Original and Scaled Image", concatenated_image)
            cv.waitKey(0)
            cv.destroyAllWindows()
        except ValueError as e:
            tk.messagebox.showerror("Error", str(e))

gui = tk.Tk()
gui.title("Image Scaler")
gui.geometry("250x120")

height_entry = tk.Entry(gui)
height_entry.insert(0, "100")  
height_entry.pack()

width_entry = tk.Entry(gui)
width_entry.insert(0, "100")  
width_entry.pack()

button = tk.Button(gui, text="Select Image", command=scale_image)
button.pack()

gui.mainloop()
