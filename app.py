import numpy as np
import cv2
import cvzone
from cvzone.HandTrackingModule import HandDetector
from time import sleep
from pynput.keyboard import Controller

cap = cv2.VideoCapture(0)
cap.set(3, 1280)
cap.set(4, 720)

detector = HandDetector(detectionCon=0.8)

keys = [
    ["Q", "W", "E", "R", "T", "Y", "U", "I", "O", "P"],
    ["A", "S", "D", "F", "G", "H", "J", "K", "L", ";"],
    ["Z", "X", "C", "V", "B", "N", "M", ",", ".", "/"]
]

final_text = ""
keyboard = Controller()


class Button:
    def __init__(self, pos, text, size=[85, 85]):
        self.pos = pos
        self.size = size
        self.text = text


def drawALL(img, buttonList):

    for button in buttonList:

        x, y = button.pos
        w, h = button.size

        # Button background
        cv2.rectangle(
            img,
            (x, y),
            (x + w, y + h),
            (35, 35, 45),
            cv2.FILLED
        )

        # Button border
        cv2.rectangle(
            img,
            (x, y),
            (x + w, y + h),
            (255, 0, 255),
            2
        )

        # Button text
        text_size = cv2.getTextSize(
            button.text,
            cv2.FONT_HERSHEY_SIMPLEX,
            0.9,
            2
        )[0]

        text_x = x + (w - text_size[0]) // 2
        text_y = y + (h + text_size[1]) // 2

        cv2.putText(
            img,
            button.text,
            (text_x, text_y),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.9,
            (255, 255, 255),
            2
        )

    return img


buttonList = []

for i in range(len(keys)):
    for j, key in enumerate(keys[i]):

        buttonList.append(
            Button(
                [100 * j + 50, 100 * i + 50],
                key
            )
        )


while True:

    success, img = cap.read()

    if not success:
        break

    # Flip camera for natural interaction
    img = cv2.flip(img, 1)

    # Hand detection
    hands, img = detector.findHands(img)

    lmlist = hands[0]["lmList"] if hands else []
    bboxInfo = hands[0]["bbox"] if hands else []

    # Background overlay
    overlay = img.copy()

    cv2.rectangle(
        overlay,
        (25, 20),
        (1030, 680),
        (15, 15, 25),
        cv2.FILLED
    )

    img = cv2.addWeighted(
        overlay,
        0.35,
        img,
        0.65,
        0
    )

    # Title
    cv2.putText(
        img,
        "AI VIRTUAL KEYBOARD",
        (50, 65),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.1,
        (255, 255, 255),
        2
    )

    cv2.putText(
        img,
        "Pinch your fingers to type",
        (50, 92),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.55,
        (200, 200, 200),
        1
    )

    # Draw keyboard
    img = drawALL(img, buttonList)

    if lmlist:

        for button in buttonList:

            x, y = button.pos
            w, h = button.size

            # Index finger position
            index_x = lmlist[8][0]
            index_y = lmlist[8][1]

            # Check whether finger is inside button
            if (
                x < index_x < x + w
                and
                y < index_y < y + h
            ):

                # Highlight button
                cv2.rectangle(
                    img,
                    (x, y),
                    (x + w, y + h),
                    (175, 0, 175),
                    cv2.FILLED
                )

                cv2.rectangle(
                    img,
                    (x, y),
                    (x + w, y + h),
                    (255, 255, 255),
                    2
                )

                # Draw button text again
                text_size = cv2.getTextSize(
                    button.text,
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.9,
                    2
                )[0]

                text_x = x + (w - text_size[0]) // 2
                text_y = y + (h + text_size[1]) // 2

                cv2.putText(
                    img,
                    button.text,
                    (text_x, text_y),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.9,
                    (255, 255, 255),
                    2
                )

                # Distance between index and middle finger
                l, _, _ = detector.findDistance(
                    lmlist[8][:2],
                    lmlist[12][:2],
                    img
                )

                # Pinch detected
                if l < 30:

                    keyboard.press(button.text)

                    # Click effect
                    cv2.rectangle(
                        img,
                        (x, y),
                        (x + w, y + h),
                        (255, 0, 255),
                        cv2.FILLED
                    )

                    cv2.putText(
                        img,
                        button.text,
                        (text_x, text_y),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.9,
                        (255, 255, 255),
                        2
                    )

                    final_text += button.text

                    sleep(0.15)

    # Text box
    cv2.rectangle(
        img,
        (50, 470),
        (1000, 570),
        (25, 25, 35),
        cv2.FILLED
    )

    cv2.rectangle(
        img,
        (50, 470),
        (1000, 570),
        (255, 0, 255),
        2
    )

    # Text box label
    cv2.putText(
        img,
        "TYPED TEXT",
        (65, 500),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        (180, 180, 180),
        1
    )

    # Typed text
    cv2.putText(
        img,
        final_text,
        (65, 550),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 255),
        2
    )

    # Instructions
    cv2.putText(
        img,
        "INDEX FINGER  ->  SELECT KEY",
        (50, 620),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.55,
        (200, 200, 200),
        1
    )

    cv2.putText(
        img,
        "PINCH INDEX + MIDDLE  ->  TYPE",
        (50, 650),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.55,
        (200, 200, 200),
        1
    )

    cv2.imshow("AI Virtual Keyboard", img)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break


cap.release()
cv2.destroyAllWindows()