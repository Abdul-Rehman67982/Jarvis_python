import speech_recognition as sr
import webbrowser
import pyttsx3
import pywhatkit as kit
import requests
import docs
import os
import phone


r = sr.Recognizer()

newsAPI="3a88071a8e7fb1e067368c63ac328adb"
openAI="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"


API_KEY = "8872b9272a2a4ec684c171703253008"
CITY = "quetta"
URL = f"http://api.weatherapi.com/v1/current.json?key={API_KEY}&q={CITY}"


def parse_message(c):
    if c.lower().startswith("say "):
        parts = c.split(" to ")
        if len(parts) == 2:
            message = parts[0].replace("say", "").strip()   # message part
            person = parts[1].strip()                      # person part
            return message, person
    return None, None


def processcommand(c):
  if "open google" in c.lower():
     webbrowser.open("https://google.com")
  elif "open youtube" in c.lower():
     webbrowser.open("https://youtube.com")
  elif "open linkedin" in c.lower():
     webbrowser.open("https://linkedin.com")
  elif "open facebook" in c.lower():
     webbrowser.open("https://facebook.com")
  elif "open youtube" in c.lower():
     webbrowser.open("https://youtube.com")
  elif "open ai" in c.lower():
     webbrowser.open("https://chatgpt.com")
  elif c.lower().startswith("search"):
     quiry=c.lower().split(" ")[1]
     webbrowser.open(f"https://{quiry}.com")
     speak(f"searching {quiry}")
  elif c.lower().startswith("play"):
     song=c.lower().split(" ")[1]
     kit.playonyt(song)
     speak(f"playing {song}")
  elif c.lower().endswith("weather"):
      response = requests.get(URL)
      if response.status_code == 200:
         data = response.json()
         speak(f"Weather in {CITY}: {data['current']['condition']['text']}")
         speak(f"Temperature: {data['current']['temp_c']}°C")
  elif c.lower().startswith("open"):
     file=c.lower().split(" ")[1]
     os.startfile(docs.path[file])
     speak(f"opening {file}")
  elif c.lower().startswith("say "):
    msg, person = parse_message(c)
    if msg and person:
        person = person.lower().strip()   
        
        if person in phone.num:
            kit.sendwhatmsg_instantly(
                phone.num[person],
                msg,
                wait_time=20,
                tab_close=True,
                close_time=3
            )
            speak(f"Sending message '{msg}' to {person}")
        else:
            speak(f"Sorry, I don't have {person}'s number saved.")


      
  else:
     print(c)


     

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
    engine.stop()   # Make sure engine is closed after speaking



speak(",hey, I am Jarvis")
speak("how can I help you?")


while True:
    print("Reconizing....")
    try:
            with sr.Microphone() as source:
             print("Listining.....")
             audio = r.listen(source,timeout=2,phrase_time_limit=3)
    # to activate jarvis
            word=r.recognize_google(audio)
            if "jarvis" in word.lower():
                speak("Yes, sir")
            #listen for command
            with sr.Microphone() as source:
              print("Jarvis active")
              audio = r.listen(source)
              command=r.recognize_google(audio)
              processcommand(command)

    except Exception as e:
        print("error; {0}".format(e))