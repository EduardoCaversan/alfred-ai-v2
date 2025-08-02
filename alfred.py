import threading
import time
import pyttsx3
from speech import listen
from commands import process_command
from vision import start_face_tracking
from scheduler import start_scheduler

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def run_assistant():
    activated = False
    speak("Olá patrão! Estou pronto para ajudar. Basta me chamar dizendo Alfred.")

    while True:
        command = listen()
        if not activated:
            if "alfred" in command:
                speak("Estou ouvindo patrão!")
                activated = True
            if "sair" in command:
                speak("Estou saindo patrão!")
                return
        else:
            if process_command(command, speak) == "exit":
                activated = False

if __name__ == "__main__":
    # Inicia rastreamento facial e agendador em threads separadas
    threading.Thread(target=start_face_tracking, daemon=True).start()
    threading.Thread(target=start_scheduler, daemon=True).start()
    run_assistant()