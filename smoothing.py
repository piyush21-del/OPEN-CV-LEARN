import cv2 as cv

img = cv.imread('PICTURE/Cat.jpg')

# Resize image (half size)
resized = cv.resize(img, None, fx=0.3, fy=0.3)

cv.imshow('Boston', resized)

# Median Blur
average = cv.medianBlur(resized, 3)
cv.imshow('MEDIAN BLUR', average)

# Bilateral Filter
bilateral = cv.bilateralFilter(resized, 5, 15, 15)
cv.imshow('Bilateral', bilateral)

cv.waitKey(0)
cv.destroyAllWindows()

