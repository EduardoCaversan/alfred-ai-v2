import os
import webbrowser
import datetime
import random
import subprocess
import pyautogui

def process_command(command, speak):
    if any(k in command for k in ["sair", "entendi", "entendido"]):
        speak("Tudo bem, se precisar é só chamar patrão!")
        return "exit"
    elif "google" in command:
        query = command.replace("abrir google", "").strip()
        webbrowser.open(f"https://www.google.com/search?q={query}")
        speak(f"Pesquisando {query} no Google.")
    elif "youtube" in command:
        query = command.replace("abrir youtube", "").strip()
        webbrowser.open(f"https://www.youtube.com/results?search_query={query}")
        speak(f"Pesquisando {query} no YouTube.")
    elif "hora" in command:
        now = datetime.datetime.now().strftime("%H:%M")
        speak(f"Agora são {now}.")
    elif "piada" in command:
        jokes = ["Por que o computador foi ao médico? Porque estava com um vírus.", "O que o pato disse para a pata? Vem quá!"]
        speak(random.choice(jokes))
    elif "frase" in command:
        quotes = ["Por que caímos, patrão? Para aprendermos a nos levantar."]
        speak(random.choice(quotes))
    elif "abrir" in command:
        app = command.replace("abrir", "").strip()
        try:
            subprocess.Popen([app])
            speak(f"Abrindo {app}")
        except:
            speak(f"Não consegui abrir {app}.")
    return None