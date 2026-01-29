import cv2, os, numpy as np, pandas as pd, datetime
import database

BASE = os.path.dirname(os.path.abspath(__file__))
faces_dir = os.path.join(BASE, "data", "faces")

# Ensure DB is initialized
database.init_db()

recognizer = cv2.face.LBPHFaceRecognizer_create()
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

faces_data, labels, label_map = [], [], {}
current_id = 0

for sid in os.listdir(faces_dir):
    spath = os.path.join(faces_dir, sid)
    if os.path.isdir(spath):
        label_map[current_id] = sid
        for img in os.listdir(spath):
            if img.endswith(".jpg"):
                im = cv2.imread(os.path.join(spath, img), 0)
                if im is not None:
                    faces_data.append(im)
                    labels.append(current_id)
        current_id += 1

if not faces_data:
    print("No faces found for training.")
    exit()

recognizer.train(faces_data, np.array(labels))

cam = cv2.VideoCapture(0)
recognized_id = "Unknown"

while True:
    ret, frame = cam.read()
    if not ret: break
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x,y,w,h) in faces:
        roi = cv2.resize(gray[y:y+h, x:x+w], (200,200))
        label, conf = recognizer.predict(roi)
        if conf < 85:
            recognized_id = label_map[label]
            name = database.get_student_name(recognized_id)
            cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)
            cv2.putText(frame, f"{name} ({recognized_id})", (x,y-10),
                        cv2.FONT_HERSHEY_SIMPLEX,0.8,(0,255,0),2)

    cv2.imshow("Attendance", frame)
    key = cv2.waitKey(1)
    if key & 0xFF == 32 and recognized_id != "Unknown": # Space to mark
        database.mark_attendance(recognized_id)
        print(f"Attendance marked for {recognized_id}")
        break
    if key & 0xFF == 27: # ESC to quit
        break

cam.release()
cv2.destroyAllWindows()
