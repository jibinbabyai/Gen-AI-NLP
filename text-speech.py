import pyttsx3

txt_sp=pyttsx3.init()

voices = txt_sp.getProperty('voices')
txt_sp.setProperty('voice', voices[1].id)
txt_sp.setProperty('volume', 0.9)
txt_sp.setProperty('noise', 100)
text = input("Enter the text: ")
txt_sp.say(text)
txt_sp.runAndWait()