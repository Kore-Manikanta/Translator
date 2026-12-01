import tkinter as tk
from tkinter import Text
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
    input_lang_code = next(code for code, name in languages.items()if name == input_lang_var.get())
    output_lang_code = next(code for code, name in languages.items()if name == output_lang_var.get())

    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=1)
        status_label.config(text="🎤 Listening...")
        root.update()
        audio = recognizer.listen(source,timeout=5,phrase_time_limit=8)

    try:
        # Speech to text
        spoken_text = recognizer.recognize_google(audio, language=speech_lang_map[input_lang_code])
        input_text_box.config(state="normal")
        input_text_box.delete("1.0", tk.END)
        input_text_box.insert(tk.END, spoken_text)
        input_text_box.config(state="disabled")

        # Translate
        status_label.config(text="🔄 Translating...")
        root.update()
        translated = translator.translate(spoken_text, dest=output_lang_code)
        output_text_box.config(state="normal")
        output_text_box.delete("1.0", tk.END)
        output_text_box.insert(tk.END, translated.text)
        output_text_box.config(state="disabled")

        # Text to speech (read aloud)
        status_label.config(text="🔊 Generating Audio...")
        root.update()
        tts = gTTS(translated.text, lang=output_lang_code)
        audio_file = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3").name
        tts.save(audio_file)
        playsound.playsound(audio_file)


        status_label.config(text="✅ Translation Complete")

    except Exception as e:
        status_label.config(
            text=f"Error occurred. Check microphone and internet connection.")
        print(e)
def clear_text():
    input_text_box.config(state="normal")
    input_text_box.delete("1.0", tk.END)
    input_text_box.config(state="disabled")

    output_text_box.config(state="normal")
    output_text_box.delete("1.0", tk.END)
    output_text_box.config(state="disabled")

    status_label.config(text="Status: Idle")
root = tk.Tk()
root.title("Speech Translator")
window_width = 600
window_height = 400

screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

x = int((screen_width / 2) - (window_width / 2))
y = int((screen_height / 2) - (window_height / 2))

root.geometry(f"{window_width}x{window_height}+{x}+{y}")
root.resizable(False, False)
title_label = ttk.Label(
    root,
    text="AI Voice Translator",
    font=("Arial", 18, "bold")
)
title_label.pack(pady=15)

input_lang_var = tk.StringVar(value="English")
output_lang_var = tk.StringVar(value="Hindi")

ttk.Label(root, text="Input Language (speech)").pack(pady=5)
input_dropdown = ttk.Combobox(root, textvariable=input_lang_var,
                              values=list(languages.values()),state="readonly", width=25)
input_dropdown.pack(pady=5)

ttk.Label(root, text="Output Language (translation)").pack(pady=5)
output_dropdown = ttk.Combobox(root, textvariable=output_lang_var,
                               values=list(languages.values()),state="readonly", width=25)
output_dropdown.pack(pady=5)

start_button = ttk.Button(root, text="🎤Start Speaking", command=start_speaking)
start_button.pack(pady=10)
exit_button = ttk.Button(root,text="Exit",command=root.destroy)
exit_button.pack(pady=5)

ttk.Label(root, text="Input Text", font=("Arial", 10, "bold")).pack()

input_text_box = Text(root, height=3, width=60)
input_text_box.pack(pady=5)

ttk.Label(root, text="Translated Text", font=("Arial", 10, "bold")).pack()

output_text_box = Text(root, height=3, width=60)
output_text_box.pack(pady=5)

status_label = ttk.Label(root, text="Status: Idle")
status_label.pack(pady=5)

footer = ttk.Label(
    root,
    text="Developed by Manikanta",
    font=("Arial", 8)
)
footer.pack(side="bottom", pady=10)
root.mainloop()
