import io
import os

import speech_recognition as sr
import sounddevice as sd
import soundfile as sf
import pyttsx3
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url=os.getenv("OPENAI_BASE_URL", "http://localhost:11434/v1"),
    api_key=os.getenv("OPENAI_API_KEY", "ollama")
)

model = os.getenv("OPENAI_MODEL", "llama3.1")

tts_engine = pyttsx3.init()

def speak(text):
    tts_engine.say(text)
    tts_engine.runAndWait()

def listen(duration=5, samplerate=16000):
    print("Listening...")
    audio_np = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1, dtype='int16')
    sd.wait()

    audio_bytes = io.BytesIO()
    sf.write(audio_bytes, audio_np, samplerate, format='WAV')
    audio_bytes.seek(0)

    r = sr.Recognizer()
    with sr.AudioFile(audio_bytes) as source:
        audio = r.record(source)

    try:
        text = r.recognize_google(audio)
        print(f"You said: {text}")
        return text
    except sr.UnknownValueError:
        print("Sorry, I could not understand what you said.")
        return None
    except sr.RequestError as e:
        print(f"Error occurred; {e}")
        return None

def ask_ai(text):
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "user", "content": text}
        ]
    )
    return response.choices[0].message.content

while True:
    text = listen()
    if text is None:
        continue

    print(f"You said: {text}")
    reply = ask_ai(text)
    print(f"SWAT: {reply}")
    speak(reply)