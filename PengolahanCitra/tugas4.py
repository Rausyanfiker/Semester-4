import tkinter as tk
from tkinter import filedialog
from tkinter import messagebox
import numpy as np
import cv2 as cv

class EdgeDetector:
    def __init__(self, master):
        self.master = master
        self.detect_button = tk.Button(self.master, text="Detect Edges", command=self.detect_edges)
        self.detect_button.pack()
        
    def detect_edges(self):
        file_path = filedialog.askopenfilename(filetypes=[("Image files", "*.jpg;*.png;*.jpeg")])
        if file_path == "":
            messagebox.showerror("Error", "No Image Selected")
            return
        image = cv.imread(file_path, cv.IMREAD_GRAYSCALE)  
        sobelX = cv.Sobel(image, cv.CV_64F, 1, 0, ksize=5)
        sobelY = cv.Sobel(image, cv.CV_64F, 0, 1, ksize=5)
        vis = np.concatenate((sobelX, sobelY), axis=1)
        cv.imshow("Original Images", image)
        cv.imshow("Sobel Edge Images X And Y", vis)
        cv.waitKey(0)
        cv.destroyAllWindows()

class DeblurImage:
    def __init__(self, master):
        self.master = master
        self.deblur_button = tk.Button(self.master, text="Deblur", command=self.deblur_image)
        self.deblur_button.pack()
        
    def deblur_image(self):
        file_path = filedialog.askopenfilename(filetypes=[("Image files", "*.jpg;*.png;*.jpeg")])
        if file_path == "":
            messagebox.showerror("Error", "No Image Selected")
            return
        image = cv.imread(file_path, cv.IMREAD_GRAYSCALE)
        deblurred = cv.medianBlur(image, 3)
        vis = np.concatenate((image, deblurred), axis=1)
        cv.imshow("Original and Deblurred Images", vis)
        cv.waitKey(0)
        cv.destroyAllWindows()

class SharpenImage:
    def __init__(self, master):
        self.master = master
        self.sharpen_button = tk.Button(self.master, text="Sharpen", command=self.sharpen_image)
        self.sharpen_button.pack()
        
    def sharpen_image(self):
        file_path = filedialog.askopenfilename(filetypes=[("Image files", "*.jpg;*.png;*.jpeg")])
        if file_path == "":
            messagebox.showerror("Error", "No Image Selected")
            return       
        image = cv.imread(file_path, cv.IMREAD_GRAYSCALE)
        sharpened = cv.filter2D(image, -1, np.array([[-1,-1,-1],[-1,9,-1],[-1,-1,-1]]))
        vis = np.concatenate((image, sharpened), axis=1)
        cv.imshow("Original and Sharpened Images", vis)
        cv.waitKey(0)
        cv.destroyAllWindows()

gui = tk.Tk()
gui.geometry("250x120")
SharpenImage(gui)
DeblurImage(gui)
EdgeDetector(gui)
gui.mainloop()