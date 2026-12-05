"""Text to Speech — by Shabd Vyas. Needs: pip install pyttsx3"""
import sys

def speak(text):
    try:
        import pyttsx3
    except ImportError:
        print("Install first: pip install pyttsx3"); return
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

if __name__ == "__main__":
    speak(" ".join(sys.argv[1:]) or "Hello, I am Shabd Vyas, an AI Engineer.")
