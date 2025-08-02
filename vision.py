import cv2
import time
import os
import json

# Carregar configurações
with open("config.json") as f:
    config = json.load(f)

IDLE_SECONDS = config.get("idle_seconds", 30)

# Carregar classificador Haar cascade para detecção de rosto
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

last_seen_time = time.time()

def start_face_tracking():
    global last_seen_time
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Erro ao acessar a câmera.")
        return

    while True:
        ret, frame = cap.read()
        if not ret:
            continue

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

        if len(faces) > 0:
            last_seen_time = time.time()
        elif time.time() - last_seen_time > IDLE_SECONDS:
            print("Inatividade detectada. Bloqueando...")
            os.system("rundll32.exe user32.dll,LockWorkStation")
            time.sleep(10)
            last_seen_time = time.time()

        cv2.waitKey(100)