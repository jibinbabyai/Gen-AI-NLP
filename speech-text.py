import speech_recognition as sr
import pyaudio

def speech():
    r=sr.Recognizer()
    while True:
        with sr.Microphone() as source:
            print("Speak something")
            audio=r.listen(source)
            text = ""
            try:
                text = r.recognize_google(audio)
                print("You said:", text)
            except Exception as e:
                print("Not clear")
            if text and text.lower() == "stop":
                break    
h=speech()               