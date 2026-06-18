from more_itertools import take 
import pyttsx3 
import speech_recognition 
import datetime 
import os 
import pyautogui 
import requests 
import random 
import webbrowser 
from bs4 import BeautifulSoup 
 
engine = pyttsx3.init("sapi5") 
voices = engine.getProperty("voices") 
engine.setProperty("voices", voices[0].id) 
engine.setProperty("rate",170) 
 
def speak(audio): 
    engine.say(audio) 
    engine.runAndWait() 
 
def takecommand(): 
    r = speech_recognition.Recognizer() 
    with speech_recognition.Microphone() as source: 
        print("Listening...") 
        r.pause_threshold = 1 
        r.energy_threshold = 300 
        audio = r.listen(source,0,4) 
 
    try: 
        print("Understanding...") 
        query = r.recognize_google(audio,language='en-in') 
        print(f"You Said:{query}\n") 
    except Exception as e: 
        print("you Said Nothing") 
        return "None" 
    return query 
 
def alarm(query): 
    timehere = open("Alrmtext.txt", "a") 
    timehere.write(query) 
    timehere.close() 
    os.startfile("alarm.py") 

if __name__ == "__main__": 
    while True: 
        query = takecommand().lower() 
        if "wake up" in query: 
          from GreetMe import greetMe 
          greetMe() 
     
        while True: 
            query = takecommand().lower() 
            if "go to sleep" in query: 
                speak("As you wish sir") 
                break  
 
            elif "Hello" in query: 
                speak("Hello sir , how are you") 
 
            elif "I am fine " in query: 
                speak("That's great sir") 
 
            elif "how are you" in query: 
                speak("great sir") 
 
            elif "thank you" in query: 
                speak("you are welcome Sir") 
 
            elif "tired" in query: 
                speak("playing your favourite songs") 
                a = (1,2,3) 
                b = random.choice(a) 
                if b==1: 
                    webbrowser.open("https://www.youtube.com/watch?v=uFaTNxrWhw&list=RDu-FaTNxrWhw&start_radio=1") 
 
            elif "pause" in query: 
                pyautogui.press("k") 
                speak("Video is paused") 
 
            elif "play" in query: 
                pyautogui.press("k") 
 
            elif "mute" in query: 
                pyautogui.press("m") 
                speak("Video is on mute now") 
 
            elif "full screen" in query: 
                pyautogui.press("f") 

            elif "miniplayer" in query: 
                pyautogui.press("i") 
 
            elif "cinema mode" in query: 
                pyautogui.press("t") 
 
            elif "umute" in query: 
                pyautogui.press("m") 
 
            elif "volume up" in query or "increase the volume" in query: 
                from keyboard import volumeup 
                volumeup() 
 
            elif "volume down" in query or "decrease the volume" in query: 
                from keyboard import volumedown 
                volumedown() 
 
            elif "open" in query: 
                from DictApp import openappweb 
                openappweb(query) 
 
            elif "close" in query: 
                from DictApp import closeappweb 
                closeappweb(query)  
 
            elif "google" in query: 
                from Searchnow import searchGoogle 
                searchGoogle(query) 
 
            elif "youtube" in query: 
                from Searchnow import searchYoutube 
                searchYoutube(query) 
 
            elif "wikipedia" in query: 
                from Searchnow import searchWikipedia 
                searchWikipedia(query) 
 
            elif "news" in query: 
                from NewsRead import latestnews 
                latestnews() 
 
            elif "calculate" in query: 
                from CalculateNumbers import wolframalpha 
                from CalculateNumbers import calc 
                query = query.replace("calculate","") 
                query = query.replace("jarvis","") 
                calc(query)

            elif "screenshot" in query: 
                import pyautogui 
                im = pyautogui.screenshot() 
                im.save("ss.jpg") 
 
            elif "click my photo" in query: 
                pyautogui.press("super") 
                pyautogui.typewrite("camera") 
                pyautogui.press("enter") 
                pyautogui.sleep(2) 
                speak("smile") 
                pyautogui.press("enter") 
 
            elif "temperature" in query: 
                search = "temperature in Mumbai" 
                url = f"https://www.google.com/search?q={search}" 
                r = requests.get(url) 
                data = BeautifulSoup(r.text,"html.parser") 
                temp = data.find("div" , class_ = "BNeawe").text 
                speak(f"current{search} is {temp}") 
 
            elif "weather" in query: 
                search = "temperature in Mumbai" 
                url = f"https://www.google.com/search?q={search}" 
                r = requests.get(url) 
                data = BeautifulSoup(r.text,"html.parser") 
                temp = data.find("div" , class_ = "BNeawe").text 
                speak(f"current{search} is {temp}") 
 
            elif "set an alarm" in query: 
                print("inputn time example :- 10 and 10 and 10 ") 
                speak("Set the time") 
                a = input("Please tell the time:-") 
                alarm(a) 
                speak("Done Sir") 
 
            elif "remember that" in query: 
                rememberMessage = query.replace("remember that", "") 
                rememberMessage = query.replace("jarvis", "") 
                speak("you told me to remember that " + rememberMessage) 
                remember = open("Remember.txt","w") 
                remember.write(rememberMessage) 
                remember.close() 
 
            elif "what do you remember" in query: 
                remember = open("Remember.txt","r") 
                speak("you told me to remember that" + remember.read())

            elif "the time" in query: 
                strTime = datetime.datetime.now().strftime("%H:%M") 
                speak(f"Sir The time is {strTime}") 
 
            elif "take rest" in query: 
                speak("As you wish sir") 
                exit()