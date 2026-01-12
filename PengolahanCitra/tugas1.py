#Achmad Rausyan Fiker_09021382126157

import cv2 as cv
image = cv.imread('lord.jpg')
cv.imshow('gambar', image)

height = image.shape[0]
width = image.shape[1]
print(width, " x ", height)

grayscale = cv.cvtColor(image, cv.COLOR_BGR2GRAY)
cv.imshow('Gambar Hasil', grayscale)
flip = cv.flip(image, 1)

cv.waitKey(0)
cv.destroyAllWindows(0)