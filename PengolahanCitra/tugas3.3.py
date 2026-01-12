import tkinter as tk
from tkinter import filedialog
import cv2 as cv
import numpy as np

def flip_image():
    file_path = filedialog.askopenfilename()
    if file_path:
        image = cv.imread(file_path)
        flipped_image = cv.flip(image, 1)
        concatenated_image = np.concatenate((image, flipped_image), axis=1)
        cv.imshow("Original and Flipped Image", concatenated_image)
        cv.waitKey(0)
        cv.destroyAllWindows()

gui = tk.Tk()
gui.title("Image Flipper")
gui.geometry("250x120")

button = tk.Button(gui, text="Select Image", command=flip_image)
button.pack()

gui.mainloop()
