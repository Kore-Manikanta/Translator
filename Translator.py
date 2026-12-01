import tkinter as tk
from tkinter import ttk
import speech_recognition as sr
from googletrans import Translator
from gtts import gTTS
import playsound
import tempfile

# Language dictionary
languages = {
    'en': 'English', 'hi': 'Hindi', 'te': 'Telugu', 'ta': 'Tamil', 'kn': 'Kannada',
    'ml': 'Malayalam', 'mr': 'Marathi', 'gu': 'Gujarati', 'bn': 'Bengali', 'ur': 'Urdu',
    'pa': 'Punjabi', 'fr': 'French', 'es': 'Spanish', 'de': 'German', 'it': 'Italian',
    'zh-cn': 'Chinese', 'ja': 'Japanese', 'ko': 'Korean', 'ru': 'Russian', 'ar': 'Arabic',
    'tr': 'Turkish', 'pt': 'Portuguese', 'nl': 'Dutch', 'el': 'Greek', 'he': 'Hebrew',
    'id': 'Indonesian', 'tl': 'Filipino', 'th': 'Thai', 'si': 'Sinhala', 'ne': 'Nepali',
    'vi': 'Vietnamese'
}

# Mapping for SpeechRecognition input (BCP-47 codes)
speech_lang_map = {
    'en': 'en-US', 'hi': 'hi-IN', 'te': 'te-IN', 'ta': 'ta-IN', 'kn': 'kn-IN',
    'ml': 'ml-IN', 'mr': 'mr-IN', 'gu': 'gu-IN', 'bn': 'bn-IN', 'ur': 'ur-IN',
    'pa': 'pa-IN', 'fr': 'fr-FR', 'es': 'es-ES', 'de': 'de-DE', 'it': 'it-IT',
    'zh-cn': 'zh-CN', 'ja': 'ja-JP', 'ko': 'ko-KR', 'ru': 'ru-RU', 'ar': 'ar-SA',
    'tr': 'tr-TR', 'pt': 'pt-PT', 'nl': 'nl-NL', 'el': 'el-GR', 'he': 'he-IL',
    'id': 'id-ID', 'tl': 'fil-PH', 'th': 'th-TH', 'si': 'si-LK', 'ne': 'ne-NP',
    'vi': 'vi-VN'
}

translator = Translator()

def start_speaking():
    input_lang_code = input_lang_var.get()
    output_lang_code = output_lang_var.get()

    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        status_label.config(text="Listening...")
        root.update()
        audio = recognizer.listen(source)

    try:
        # Speech to text
        spoken_text = recognizer.recognize_google(audio, language=speech_lang_map[input_lang_code])
        input_text_label.config(text=f"Input ({languages[input_lang_code]}): {spoken_text}")

        # Translate
        translated = translator.translate(spoken_text, dest=output_lang_code)
        output_text_label.config(text=f"Output ({languages[output_lang_code]}): {translated.text}")

        # Text to speech (read aloud)
        tts = gTTS(translated.text, lang=output_lang_code)
        audio_file = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3").name
        tts.save(audio_file)
        playsound.playsound(audio_file)


        status_label.config(text="Done")

    except Exception as e:
        status_label.config(
            text=f"Error occurred. Check microphone and internet connection.")
        print(e)

root = tk.Tk()
root.title("Speech Translator")

input_lang_var = tk.StringVar(value="en")
output_lang_var = tk.StringVar(value="hi")

ttk.Label(root, text="Input Language (speech)").pack(pady=5)
input_dropdown = ttk.Combobox(root, textvariable=input_lang_var,
                              values=list(languages.keys()))
input_dropdown.pack(pady=5)

ttk.Label(root, text="Output Language (translation)").pack(pady=5)
output_dropdown = ttk.Combobox(root, textvariable=output_lang_var,
                               values=list(languages.keys()))
output_dropdown.pack(pady=5)

start_button = ttk.Button(root, text="Start Speaking", command=start_speaking)
start_button.pack(pady=10)

input_text_label = ttk.Label(root, text="Input: ")
input_text_label.pack(pady=5)

output_text_label = ttk.Label(root, text="Output: ")
output_text_label.pack(pady=5)

status_label = ttk.Label(root, text="Status: Idle")
status_label.pack(pady=5)

root.mainloop()
