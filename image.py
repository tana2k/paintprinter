import numpy
import cv2

# Calculate a "distance" between colors. Using euclidean distance here
def colorDist(c1, c2): # c2 is bgr
    x1, y1, z1 = int(c1[0]), int(c1[1]),  int(c1[2])
    x2, y2, z2 = int(c2[0]), int(c2[1]),  int(c2[2])
    # Given the purposes of finding the smallest distance, we'll just return the distance squared
    return (x1 - x2)**2 + (y1 - y2)**2 +(z1 - z2)**2


def findColor(desiredColor, colPos):
    min = numpy.inf
    for c in colPos:
        if c == "o": continue
        d = colorDist(c, desiredColor)
        if d < min:
            min = d
            closest = c
    return closest

def readImage(path):
    return cv2.imread(path)