import tkinter as tk
import cv2 as cv 
from tkinter import filedialog
import numpy as np

def select_image():
    global path
    path = filedialog.askopenfilename()
    global img
    img = cv.imread(path)
    threshold_image(slider.get())

def threshold_image(val):
    threshold_value = int(val)
    _, thresholded = cv.threshold(img, threshold_value, 255, cv.THRESH_BINARY)
    vis = np.concatenate((img, thresholded), axis=1)
    cv.imshow("Original and Thresholded Images", vis)
    cv.waitKey(0)

gui = tk.Tk()
gui.title("Image Thresholding")
gui.geometry("250x120")

select_button = tk.Button(gui, text="Select Image", command=select_image)
select_button.pack()

slider = tk.Scale(gui, from_=0, to=255, orient="horizontal")
slider.pack()

gui.mainloop()
