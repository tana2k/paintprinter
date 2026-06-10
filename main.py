import pyautogui
import keyboard
import image

ORIGIN_KEY = "ctrl"
ADD_COLOR_KEY = "shift"
FINISH_KEY = "right shift"
PIXEL_UNIT_SPACING = 5

# Time between each operation
pyautogui.PAUSE = 0.01

# Get position of colors and canvas origin
def getColorPositions():
    positions = {}
    print("choose origin")
    keyboard.wait(ORIGIN_KEY)
    positions["o"] = pyautogui.position()

    print("add color")
    while (True):
        key = keyboard.read_key()

        if key == ADD_COLOR_KEY:
            # Add positions to dictionary, whose keys are their colors
            positions[pyautogui.pixel(*pyautogui.position())] = pyautogui.position()
            print("added", pyautogui.position(), pyautogui.pixel(*pyautogui.position()))

        # Finish by pressing right shift
        if key == FINISH_KEY:
            return positions


def draw(pos, step, img):
    origin = pos["o"]
    color = 0
    for i in range(len(img)):
        for j in range(len(img[i])):
            
            # Press esc to leave
            if keyboard.is_pressed('esc'):
                return
            
            desiredColor = (img[i][j][2], img[i][j][1], img[i][j][0]) # img[i][j] is in B,G,R
            newColor = image.findColor(desiredColor, pos)
            if color == 0 or color != newColor:
                print(color, newColor, desiredColor)
                color = newColor
                pyautogui.moveTo(pos[newColor])
                pyautogui.leftClick()
            pyautogui.moveTo(origin.x + step*j, origin.y + step*i)
            pyautogui.leftClick()

def main():
    pos = getColorPositions()
    img = image.readImage("paint.png")

    # wait for keys to be unpressed to avoid possible problems
    while (True):
        if not keyboard._pressed_events:
            draw(pos, PIXEL_UNIT_SPACING, img)
            break

main()