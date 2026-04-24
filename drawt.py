import cv2 as cv
import numpy as np

blank = np.zeros((500, 500, 3), dtype='uint8')

# rectangle (background)
cv.rectangle(blank, (50, 50), (450, 450), (0, 255, 0), thickness=2)

# circle inside rectangle (center me)
cv.circle(blank, (250, 250), 100, (0, 0, 255), thickness=3)

cv.imshow('Design', blank)
cv.waitKey(0)
cv.destroyAllWindows()
