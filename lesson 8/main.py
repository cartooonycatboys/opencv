import cv2
import os
cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
face_cascade = cv2.CascadeClassifier(cascade_path)

path=os.path.join("dataset","Ruzgar")
os.makedirs(path,exist_ok=True)

width,height=130,100
webcam=cv2.VideoCapture(0,cv2.CAP_DSHOW)
count=1
total_images=30
while count<=total_images:
    ret, im=webcam.read()
    if not ret:
        print("Cannot capture frame")
        break
    gray=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
    faces=face_cascade.detectMultiScale(gray,1.3,4)
    for(x,y,w,h) in faces:
        cv2.rectangle(im,(x,y),(x+w,y+h),(255,0,0),2)
        face=gray[y:y+h,x:x+w]
        face_resize=cv2.resize(face,(width,height))
        filename=os.path.join(path,f"{count}.png")
        saved=cv2.imwrite(filename,face_resize)
        if saved:
            print("Saved:",filename) 
            count+=1
        if count>total_images:
            break
    cv2.imshow("face_dataset",im)
    if cv2.waitKey(100)==27:
        break
webcam.release()
cv2.destroyAllWindows()
print("Dataset Colloction Finished!")