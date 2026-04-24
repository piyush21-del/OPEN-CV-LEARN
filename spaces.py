import cv2 as cv
import matplotlib.pyplot as plt
img=cv.imread('PICTURE/Cat.jpg')
cv.imshow('Boston',img)
plt.imshow(img)
plt.show()





cv.waitKey(0)
cv.destroyAllWindows()

