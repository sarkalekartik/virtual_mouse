import cv2
import mediapipe as mp
import pyautogui
import numpy as np
import time
import math

# Initialize
mpHands = mp.solutions.hands
hands = mpHands.Hands(max_num_hands=1)
mpDraw = mp.solutions.drawing_utils
wScr, hScr = pyautogui.size()
pTime = 0

cap = cv2.VideoCapture(0)
cap.set(3, 640)
cap.set(4, 480)

# Smoothing
plocX, plocY = 0, 0
clocX, clocY = 0, 0
smoothening = 6

dragging = False

def fingers_up(lmList):
    tips = [8, 12, 16, 20]  # Index, Middle, Ring, Pinky
    fingers = []
    if lmList[4][0] < lmList[3][0]:
        fingers.append(1)  # Thumb
    else:
        fingers.append(0)
    for tip in tips:
        fingers.append(1 if lmList[tip][1] < lmList[tip - 2][1] else 0)
    return fingers

def distance(p1, p2):
    return math.hypot(p2[0]-p1[0], p2[1]-p1[1])

while True:
    success, img = cap.read()
    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(imgRGB)
    lmList = []

    if results.multi_hand_landmarks:
        for handLms in results.multi_hand_landmarks:
            for id, lm in enumerate(handLms.landmark):
                h, w = img.shape[:2]
                cx, cy = int(lm.x * w), int(lm.y * h)
                lmList.append((cx, cy))
            mpDraw.draw_landmarks(img, handLms, mpHands.HAND_CONNECTIONS)

        if lmList:
            x1, y1 = lmList[8]   # Index finger tip
            x2, y2 = lmList[12]  # Middle finger tip
            fingers = fingers_up(lmList)

            # Move Mode - Only Index
            if fingers[1] == 1 and fingers[2] == 0:
                x3 = np.interp(x1, (100, 540), (0, wScr))
                y3 = np.interp(y1, (100, 380), (0, hScr))
                clocX = plocX + (x3 - plocX) / smoothening
                clocY = plocY + (y3 - plocY) / smoothening
                pyautogui.moveTo(wScr - clocX, clocY)
                plocX, plocY = clocX, clocY

            # Left Click - Index + Middle
            if fingers[1] == 1 and fingers[2] == 1:
                if distance(lmList[8], lmList[12]) < 40:
                    pyautogui.click()
                    time.sleep(0.3)

            # Right Click - Index + Middle + Ring
            if fingers[1] == 1 and fingers[2] == 1 and fingers[3] == 1:
                if distance(lmList[8], lmList[16]) < 50:
                    pyautogui.rightClick()
                    time.sleep(0.3)

            # Scroll - Index + Thumb
            if fingers[0] == 1 and fingers[1] == 1 and fingers[2] == 0:
                scroll_val = lmList[8][1] - lmList[4][1]
                if abs(scroll_val) > 20:
                    pyautogui.scroll(-int(scroll_val / 5))
                    time.sleep(0.2)

            # Drag Mode - Fist
            if sum(fingers[1:]) == 0 and fingers[0] == 0:
                if not dragging:
                    pyautogui.mouseDown()
                    dragging = True
            else:
                if dragging:
                    pyautogui.mouseUp()
                    dragging = False

    # FPS
    cTime = time.time()
    fps = 1 / (cTime - pTime)
    pTime = cTime
    cv2.putText(img, f'FPS: {int(fps)}', (20, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv2.imshow("Virtual Mouse", img)
    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
