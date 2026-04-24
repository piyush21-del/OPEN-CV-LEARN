import cv2 as cv

img = cv.imread('PICTURE/Cat.jpg')

# resize
small = cv.resize(img, (300, 200))
cv.imshow('Small', small)

# grayscale
gray = cv.cvtColor(small, cv.COLOR_BGR2GRAY)
cv.imshow('Gray', gray)

# blur
blur = cv.GaussianBlur(small, (3,3), cv.BORDER_DEFAULT)
cv.imshow('Blur', blur)

# Canny edge detection (same image)
canny = cv.Canny(small, 125, 175)
cv.imshow('Canny Edges', canny)

cv.waitKey(0)
cv.destroyAllWindows()
