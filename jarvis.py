import speech_recognition as sr
import webbrowser
import win32com.client
import pywhatkit
import wikipedia
import requests
import edge_tts
import asyncio
import os
from dotenv import load_dotenv


load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")

if not API_KEY:
    raise Exception("❌ API KEY missing! Check .env file")


async def async_speak(text):
    communicate = edge_tts.Communicate(
        text=text,
        voice="hi-IN-MadhurNeural"
    )
    await communicate.save("voice.mp3")
    os.system("start voice.mp3")  


recognizer = sr.Recognizer()

speaker = win32com.client.Dispatch("SAPI.SpVoice")

def speak(text):
    asyncio.run(async_speak(text))
    
def ask_ai(prompt):
    try:
        url = "https://openrouter.ai/api/v1/chat/completions"

        headers = {
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json",
                "HTTP-Referer": "http://localhost",
                "X-Title": "Jarvis AI"
}

        data = {
            "model": "openai/gpt-4o-mini",
            "messages": [
                {
                    "role": "user",
                    "content": f"Short motivational reply in Hindi: {prompt}"
                }
            ]
        }

        response = requests.post(url, headers=headers, json=data)

        print("STATUS:", response.status_code)
        print("FULL RESPONSE:", response.text)

        result = response.json()

        if "choices" in result:
            return result['choices'][0]['message']['content']
        else:
            return f"Error: {result}"

    except Exception as e:
        print("AI error:", e)
        return "AI kaam nahi kar raha hai"    
      

         
         
   

def procesingcommands(command):
    print(command)

    if "open google" in command.lower():
        webbrowser.open("https://www.google.com")

    elif "open youtube" in command.lower():
        webbrowser.open("https://www.youtube.com/")

    elif "open linkedin" in command.lower():
        webbrowser.open("https://www.linkedin.com/in/abhay-parihar-4191021b9")

    elif "open chatgpt" in command.lower():
        webbrowser.open("https://chatgpt.com/")

    elif "open gemini" in command.lower():
        webbrowser.open("https://gemini.google.com/app")

    elif "open gmail" in command.lower():
        webbrowser.open("https://mail.google.com/mail/u/0/?tab=rm&ogbl#inbox")

    elif "open spotify" in command.lower():
        webbrowser.open("https://open.spotify.com/")

    elif command.lower().startswith("play"):
        # Yahan se replace(" ", "") hata diya gaya hai
        song = command.lower().replace("play", "").strip()
        speak(f"Playing {song} on YouTube")
        pywhatkit.playonyt(song)
        
        
    elif command.lower().startswith("wikipedia"):
        try:
            query = command.replace("wikipedia", "").strip()

            if query == "":
                speak("kya search karna hai wikipedia par")
                return

            speak(f"Searching Wikipedia for {query}")
            
            result = wikipedia.summary(query, sentences=2)
            
            print(result)
            
            speak(result)

        except Exception as e:
            print("Wikipedia Error:", e)
            speak("Wikipedia se information nahi mili")    
        
    else:
            # speak("samajh nahi aaya, AI se poochta hoon")

            result = ask_ai(command)

            print(result)
            speak(result)   


if __name__ == "__main__":

    speak("Initializing Jarvis")

    while True:

        #    print("recognizing")

        try:
            with sr.Microphone() as source:
                #   print("jarvis is listening")
                recognizer.adjust_for_ambient_noise(source, duration=0.5)

                print("jarvis is listening...")
                audio = recognizer.listen(source, timeout=2, phrase_time_limit=4)
                    

            command = recognizer.recognize_google(audio)
            command = command.lower().strip()

            print("Heard:", command)

            if "exit" in command or "stop" in command or "band karo" in command:
                speak("Goodbye Abhay")
                break

            if command.startswith("jarvis"):
                # print("Speaking now...")
                speak("yes abhay")

                # listening for actual command
                with sr.Microphone() as source:
                    print("jarvis is active")
                    audio = recognizer.listen(source)
                    command = recognizer.recognize_google(audio).lower()
                    #  print("command :", command)

                    procesingcommands(command)

        except sr.UnknownValueError:
            print("❌ did'nt get it ,sorry ")
        except sr.WaitTimeoutError:
            print("⏱️ Timeout")

        except Exception as e:
            print("Error:", e)
