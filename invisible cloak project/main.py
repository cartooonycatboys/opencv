import cv2
import numpy as np
import time
cap=cv2.VideoCapture(0)
#c:\Users\90544\AppData\Local\Packages\5319275A.WhatsAppDesktop_cv1g1gvanyjgm\LocalState\sessions\40035EAF99E0F2C175F1ADA626E0DE6C5AA16355\transfers\2026-47\WhatsApp Image 2026-11-24 at 19.45.14.jpeg
time.sleep(3)

background = 0
print("Please move out of the camera frame...")
print("Capturing background in 3 seconds...")

time.sleep(3)
for i in range(60):
    ret, background = cap.read()
    if not ret:
        continue

background = np.flip(background, axis=1) 
while cap.isOpened():
    ret,img=cap.read()
    if not ret:
        break
    img=np.flip(img,axis=1)
    # cv2.imshow("live camera",img)
    # if cv2.waitKey(10)==27:
    #      break
    hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)

    lower_red=np.array([0,120,70])
    upper_red=np.array([10,255,255])
    mask1=cv2.inRange(hsv,lower_red,upper_red)

    lower_red=np.array([170,120,70])
    upper_red=np.array([180,255,255])
    mask2=cv2.inRange(hsv,lower_red,upper_red)

    mask1=mask1+mask2
    mask1=cv2.morphologyEx(
        mask1,
        cv2.MORPH_OPEN,
        np.ones((3,3),np.uint8),
        iterations=2
    )
    mask1=cv2.dilate(
        mask1,
        np.ones((3,3),np.uint8),
        iterations=1
    )
    mask2=cv2.bitwise_not(mask1)
    res1=cv2.bitwise_and(background,background,mask=mask1)
    res2=cv2.bitwise_and(img,img,mask=mask2)
    final_output=cv2.addWeighted(
        res1,1,res2,1,0
    )
    cv2.imshow("invisable man",final_output)
    k=cv2.waitKey(10)
    if k==27:
        break
cap.release()
cv2.destroyAllWindows()



