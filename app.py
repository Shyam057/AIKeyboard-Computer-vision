import cv2
from cvzone.HandTrackingModule import HandDetector
cap=cv2.VideoCapture(0)
cap.set(3,1280)
cap.set(4,720)


detector=HandDetector(detectionCon=0.8)

class Button():
    def __init__(self,pos,text,size=[85,85]):
        self.pos=pos
        self.size=size
        self.text=text

    def draw(self,img):
        x,y=self.pos
        w,h=self.size
        cv2.rectangle(img,self.pos, (x+w,y+h), (255,0,255),2)
        cv2.putText(img,self.text,(x+20,y+65),cv2.FONT_HERSHEY_PLAIN,4,(255,255,255),4)
        return img

mybutton=Button([100,100],'Q')
mybutton1=Button([200,100],'W')
mybutton2=Button([300,100],'E')
mybutton3=Button([400,100],'R')

while True:
    success, img = cap.read()
    hands, img = detector.findHands(img)
    lmlist = hands[0]["lmList"] if hands else []
    bboxInfo = hands[0]["bbox"] if hands else []

    img=mybutton.draw(img)
    img=mybutton1.draw(img)
    img=mybutton2.draw(img)
    img=mybutton3.draw(img)

    cv2.imshow("Image",img)
    cv2.waitKey(1)