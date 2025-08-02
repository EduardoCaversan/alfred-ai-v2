import time
import json
import pyautogui
import datetime

with open("config.json") as f:
    config = json.load(f)

scheduled_tasks = config.get("scheduled_tasks", [])

def start_scheduler():
    while True:
        now = datetime.datetime.now().strftime("%H:%M")
        for task in scheduled_tasks:
            if task["time"] == now:
                pyautogui.hotkey(*task["action"].split("+"))
                print("Executando tarefa agendada.")
                if "message" in task:
                    pyautogui.alert(task["message"])
                time.sleep(60)  # Evita múltiplas execuções por minuto
        time.sleep(10)