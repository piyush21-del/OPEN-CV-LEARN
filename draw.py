
import cv2 as cv
import numpy as np

blank = np.zeros((500, 500, 3), dtype='uint8')

# draw a circle
cv.circle(blank, (250, 250), 100, (0, 0, 255), thickness=2)

cv.imshow('Circle', blank)
cv.waitKey(0)
cv.destroyAllWindows()

#writng a text on black screen
cv.putText(blank,'Hello',(225,225),cv.FONT_HERSHEY_TRIPLEX,1.0,(0,255,0),2)
cv.imshow('Text',blank)
cv.waitKey(0)

