import tkinter as tk
from tkinter import filedialog
import cv2 as cv
import numpy as np

def rotate_image():
    file_path = filedialog.askopenfilename()
    if file_path:
        angle = int(angle_var.get())
        image = cv.imread(file_path)
        (h, w) = image.shape[:2]
        center = (w // 2, h // 2)
        M = cv.getRotationMatrix2D(center, angle, 1.0)
        rotated_image = cv.warpAffine(image, M, (w, h))
        concatenated_image = np.concatenate((image, rotated_image), axis=1)
        cv.imshow("Original and Rotated Image", concatenated_image)
        cv.waitKey(0)
        cv.destroyAllWindows()

gui = tk.Tk()
gui.title("Image Rotator")
gui.geometry("250x120")

angle_var = tk.StringVar(value="90")
angle_options = tk.OptionMenu(gui, angle_var, "90", "180", "270")
angle_options.pack()

button = tk.Button(gui, text="Select Image", command=rotate_image)
button.pack()

gui.mainloop()
