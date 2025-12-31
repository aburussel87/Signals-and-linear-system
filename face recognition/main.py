import cv2
import face_recognition
import pygame

pygame.mixer.init()
alert_sound = pygame.mixer.Sound("/Users/aburussel/My PC/Repository/signals-and-linear-system/face recognition/ding-dong.mp3")


cap = cv2.VideoCapture(0)
sound_played = False

if not cap.isOpened():
    print("Cannot open camera")
    exit()

while True:
    ret, frame = cap.read()
    faces = face_recognition.face_locations(frame)
    if faces and not sound_played:
        alert_sound.play()
        sound_played = True
    elif not faces and sound_played:
        sound_played = False
    
    if not ret:
        print("Can't receive frame (stream end?). Exiting ...")
        break

    cv2.imshow("Frame", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
