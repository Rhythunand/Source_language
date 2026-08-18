import speech_recognition as sr
import pyttsx3
from googletrans import Translator

def speak(text, language = "en"):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    voices = engine.getProperty('voices')

    if language == "en":
        engine.setProperty('voice', voices[0].id)

    else:
        engine.setProperty('voice', voices[1].id)

    engine.say(text)
    engine.runAndWait()

def speech_to_text(source_language = "en"):
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print(f"???? Please speak now in {source_language}...")
        audio = recognizer.listen(source)
    
    try:
        print("???? Recognizing speech...")
        text = recognizer.recognize_google(audio, language = source_language)
        print(f"You said: {text}")
        return text

    except sr.UnknownValueError:
        print("❌ Could not understand the audio.")
    
    except sr.RequestError as e:
        print(f"❌ API error: {e}")

    return ""

def translate_text(text, target_language = "es", source_language = "en"):
    translator = Translator()
    translation = translator.translate(text, src = source_language, dest = target_language)
    print(f"???? Translated text: {translation.text}")
    return translation.text

def display_language_options():
    print("???? Available source languages:")
    print("1. English (en)")
    print("2. Spanish (es)")
    print("3. French (fr)")
    print("4. German (de)")
    print("5. Italian (it)")
    print("6. Portuguese (pt)")
    print("7. Russian (ru)")
    print("8. Chinese (zh)")

    source_choice = input("Please select the source language number (1-8): ")

    source_language_dict = {
        "1": "en",
        "2": "es",
        "3": "fr",
        "4": "de",
        "5": "it",
        "6": "pt",
        "7": "ru",
        "8": "zh"
    }


    print("???? Available target languages:")
    print("1. Hindi (hi)")
    print("2. Tamil (ta)")
    print("3. Telugu (te)")
    print("4. Bengali (bn)")
    print("5. Marathi (mr)")
    print("6. Gujarati (gu)")
    print("7. Malayalam (ml)")
    print("8. Punjabi (pa)")

    choice = input("Please select the target language number (1-8): ")

    language_dict = {
        "1": "hi",
        "2": "ta",
        "3": "te",
        "4": "bn",
        "5": "mr",
        "6": "gu",
        "7": "ml",
        "8": "pa"
    }
    return language_dict.get(choice, "es"), source_language_dict.get(source_choice, "en")

def save_translation_file(original_text, translated_text, source_language, target_language):
    print("???? Do you want to save the translation to a file? (y/n): ")
    choice = input().lower()

    if choice == "y":
        filename = f"translation.txt"
        with open(filename, "a", encoding="utf-8") as f:
            f.write(f"Source Language ({source_language}): {original_text}\n")
            f.write(f"Target Language ({target_language}): {translated_text}\n")
        print(f"✅ Translation saved to {filename}.")

    else:
        print("❌ Translation not saved.")

def main():
    target_language, source_language = display_language_options()
    original_text = speech_to_text(source_language = source_language)
    if original_text:
        translated_text = translate_text(original_text, target_language = target_language, source_language = source_language)
        save_translation_file(original_text, translated_text, source_language, target_language)
        speak(translated_text, language = "en")
        print("✅ Translation spoken out!")

if __name__ == "__main__":
    main()