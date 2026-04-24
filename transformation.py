import cv2 as cv
import numpy as np

img = cv.imread('PICTURE/Cat.jpg')

# 1️⃣ Resize FIRST (make image small)
img_small = cv.resize(img, (300, 300))
cv.imshow('Original Small', img_small)

# 2️⃣ Translation function
def translate(img, x, y):
    transMat = np.float32([[1, 0, x], [0, 1, y]])
    dimensions = (img.shape[1], img.shape[0])
    return cv.warpAffine(img, transMat, dimensions)

translated = translate(img_small, 100, 100)  # right + down
cv.imshow('Translated', translated)

# 3️⃣ Rotation function
def rotate(img, angle, rotPoint=None):
    (height, width) = img.shape[:2]

    if rotPoint is None:
        rotPoint = (width // 2, height // 2)

    rotMat = cv.getRotationMatrix2D(rotPoint, angle, 1.0)
    dimensions = (width, height)
    return cv.warpAffine(img, rotMat, dimensions)

rotated = rotate(img_small, 45)
cv.imshow('Rotated', rotated)
# flip
flip=cv.flip(img,0)
cv.imshow('Flip',flip)
cv.waitKey(0)
cv.destroyAllWindows()





