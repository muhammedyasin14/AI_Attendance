import cv2, os, time, sys
import database

if len(sys.argv) > 1:
    student_id = sys.argv[1]
    # For now, we'll keep it simple, but we could pass name/dept too
    student_name = f"Student {student_id}" 
    student_dept = "Unknown"
else:
    student_id = input("Enter Student ID: ").strip()
    student_name = input("Enter Student Name: ").strip()
    student_dept = input("Enter Department: ").strip()

database.init_db()
database.add_student(student_id, student_name, student_dept)

BASE = os.path.dirname(os.path.abspath(__file__))
SAVE = os.path.join(BASE, "data", "faces", student_id)
os.makedirs(SAVE, exist_ok=True)

face = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
cam = cv2.VideoCapture(0)
if not cam.isOpened():
    print("Error: Could not open camera")
    exit()
count = 0

while count < 30:
    ret, frame = cam.read()
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face.detectMultiScale(gray, 1.3, 5)
    for (x,y,w,h) in faces:
        roi = cv2.resize(gray[y:y+h, x:x+w], (200,200))
        count += 1
        cv2.imwrite(os.path.join(SAVE, f"{count}.jpg"), roi)
        time.sleep(0.1)
    cv2.imshow("Capture Faces", frame)
    if cv2.waitKey(1) & 0xFF == 27:
        break

cam.release()
cv2.destroyAllWindows()
