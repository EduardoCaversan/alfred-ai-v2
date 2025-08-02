import speech_recognition as sr

recognizer = sr.Recognizer()

def listen():
    with sr.Microphone() as source:
        print("🎤 Ouvindo...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        
        try:
            audio = recognizer.listen(source, timeout=10, phrase_time_limit=10)
            command = recognizer.recognize_google(audio, language="pt-BR")
            command = command.lower().strip()
            print(f"🗣️ Você disse: {command}")
            return command
        
        except sr.WaitTimeoutError:
            print("⏱️ Tempo de escuta excedido.")
        except sr.UnknownValueError:
            print("🤷 Não entendi o que foi dito.")
        except sr.RequestError as e:
            print(f"❌ Erro na API de reconhecimento de voz: {e}")
        except Exception as e:
            print(f"⚠️ Erro inesperado: {e}")
        
        return ""
