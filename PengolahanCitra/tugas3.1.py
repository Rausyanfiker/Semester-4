import tkinter as tk
import numpy as np
import cv2 as cv
from tkinter import filedialog

def select_image():
    global path
    path = filedialog.askopenfilename()
    global img
    img = cv.imread(path)
    cv.waitKey(0)
    brightness_adjustment(slider.get())

def brightness_adjustment(val):
    brightness_value = int(val)
    brightened = cv.add(img, brightness_value)
    vis = np.concatenate((img, brightened), axis=1)
    cv.imshow("Original and Brightened Images", vis)
    cv.waitKey(0)

gui = tk.Tk()
gui.title("Image Brightness Adjustment")
gui.geometry("250x120")

select_button = tk.Button(gui, text="Select Image", command=select_image)
select_button.pack()

slider = tk.Scale(gui, from_=-255, to=255, orient="horizontal")
slider.pack()

gui.mainloop()
