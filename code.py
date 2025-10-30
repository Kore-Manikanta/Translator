import speech_recognition as sr
from googletrans import Translator
from gtts import gTTS
from playsound import playsound
recognizer = sr.Recognizer()
translator = Translator()
languages = {
    'en': 'English', 'hi': 'Hindi', 'te': 'Telugu', 'ta': 'Tamil',
    'kn': 'Kannada', 'ml': 'Malayalam', 'mr': 'Marathi', 'gu': 'Gujarati',
    'bn': 'Bengali', 'ur': 'Urdu', 'pa': 'Punjabi', 'fr': 'French',
    'es': 'Spanish', 'de': 'German', 'it': 'Italian', 'zh-cn': 'Chinese',
    'ja': 'Japanese', 'ko': 'Korean', 'ru': 'Russian', 'ar': 'Arabic',
    'tr': 'Turkish', 'pt': 'Portuguese', 'nl': 'Dutch', 'el': 'Greek',
    'he': 'Hebrew', 'id': 'Indonesian', 'tl': 'Filipino', 'th': 'Thai',
    'si': 'Sinhala', 'ne': 'Nepali', 'vi': 'Vietnamese'
}
def listen_to_user():
    with sr.Microphone() as source:
        print("Speak now...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
    try:
        text = recognizer.recognize_google(audio)
        print(f"You said: {text}")
        return text
    except sr.UnknownValueError:
        print("Sorry, I did't understand your speech.")
        return None
def translate_text(text, dest_lang):
    translated = translator.translate(text, dest=dest_lang)
    print(f"Translated Text ({dest_lang}): {translated.text}")
    return translated.text
def speak_text(text, lang):
    tts = gTTS(text=text, lang=lang)
    tts.save("output.mp3")
    playsound("output.mp3")
if __name__ == "__main__":
    print("Welcome to AI Voice Translator")
    print("\nExample language codes:\n")

    for code, name in languages.items():
        print(f"{name:20} : {code}")

    input_lang = input("Enter your input language code: ")
    output_lang = input("Enter your output language code: ")

    print(f"Listening ({input_lang} → {output_lang})...")

    text = listen_to_user()

    if text:
        translated = translate_text(text, output_lang)
        speak_text(translated, output_lang)
        print("Translation completed!")
