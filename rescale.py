import cv2 as cv

img = cv.imread('PICTURE/Cat.jpg')

small = cv.resize(img, (300, 200))

# 👇 ye lines add karo
print("Original:", img.shape)
print("Resized:", small.shape)

cv.imshow('Cat', small)
cv.waitKey(0)
cv.destroyAllWindows()

