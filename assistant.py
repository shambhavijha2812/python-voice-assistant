import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import os
import requests
import wikipedia
import pyjokes

# Text to Speech
def speak(audio):
    engine = pyttsx3.init()
    engine.say(audio)
    engine.runAndWait()

# Wish user
def wish_me():
    hour = int(datetime.datetime.now().hour)
    if 0 <= hour < 12:
        speak("Good Morning!")
    elif 12 <= hour < 18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")
    speak("I am your Advanced Assistant. How can I help you?")

# Listen
def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language="en-in")
        print(f"User said: {query}\n")
    except Exception:
        print("Say that again please...")
        return "none"
    return query.lower()

# Weather
def get_weather(city="Delhi"):
    api_key = "YOUR_API_KEY"  # <-- OpenWeatherMap API key
    base_url = "http://api.openweathermap.org/data/2.5/weather?"
    url = f"{base_url}appid={api_key}&q={city}&units=metric"
    response = requests.get(url)
    data = response.json()
    if data["cod"] != "404":
        main = data["main"]
        temp = main["temp"]
        weather = data["weather"][0]["description"]
        return f"The temperature in {city} is {temp}°C with {weather}."
    else:
        return "City not found."

# Save notes
def save_note(note):
    with open("notes.txt", "a") as f:
        f.write(f"{datetime.datetime.now()}: {note}\n")
    speak("I have saved the note.")

# Main
if __name__ == "__main__":
    wish_me()
    while True:
        query = take_command()

        # --- Websites ---
        if "open youtube" in query:
            webbrowser.open("https://youtube.com")

        elif "open google" in query:
            webbrowser.open("https://google.com")

        elif "open stackoverflow" in query:
            webbrowser.open("https://stackoverflow.com")

        # --- Music ---
        elif "play music" in query:
            music_dir = "C:\\Users\\shamb\\Music"
            songs = os.listdir(music_dir)
            if songs:
                os.startfile(os.path.join(music_dir, songs[0]))

        # --- Time ---
        elif "the time" in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The time is {strTime}")

        # --- Weather ---
        elif "weather" in query:
            speak("Please tell me the city name.")
            city = take_command()
            report = get_weather(city)
            speak(report)

        # --- Wikipedia ---
        elif "wikipedia" in query or "who is" in query or "what is" in query:
            speak("Searching Wikipedia...")
            query = query.replace("wikipedia", "").replace("who is", "").replace("what is", "")
            results = wikipedia.summary(query, sentences=2)
            speak("According to Wikipedia")
            print(results)
            speak(results)

        # --- Google Search ---
        elif "search" in query:
            query = query.replace("search", "")
            webbrowser.open(f"https://www.google.com/search?q={query}")
            speak(f"Here are the search results for {query}")

        # --- Apps ---
        elif "open notepad" in query:
            os.system("notepad.exe")

        elif "open calculator" in query:
            os.system("calc.exe")

        elif "open chrome" in query:
            chrome_path = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
            os.startfile(chrome_path)

        elif "close notepad" in query:
            os.system("taskkill /f /im notepad.exe")

        # --- Fun ---
        elif "tell me a joke" in query or "joke" in query:
            joke = pyjokes.get_joke()
            speak(joke)

        # --- Notes ---
        elif "make a note" in query or "remember this" in query:
            speak("What should I note down?")
            note = take_command()
            save_note(note)

        # --- System Commands ---
        elif "shutdown" in query:
            speak("Shutting down the system.")
            os.system("shutdown /s /t 5")

        elif "restart" in query:
            speak("Restarting the system.")
            os.system("shutdown /r /t 5")

        elif "log out" in query:
            speak("Logging out.")
            os.system("shutdown -l")

        # --- Exit ---
        elif "quit" in query or "exit" in query:
            speak("Goodbye! Have a nice day.")
            break
