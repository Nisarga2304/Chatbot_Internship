
from langdetect import detect, DetectorFactory
DetectorFactory.seed = 0
from googletrans import Translator

translator = Translator()

def detect_language(text):
    try:
        return detect(text)
    except Exception:
        return 'en'

def translate_to_en(text, src):
    try:
        res = translator.translate(text, src=src, dest='en')
        return res.text
    except Exception:
        return text

def translate_from_en(text, dest):
    try:
        res = translator.translate(text, src='en', dest=dest)
        return res.text
    except Exception:
        return text

def respond(text):
    lang = detect_language(text)
    if lang != 'en':
        en = translate_to_en(text, lang)
    else:
        en = text
    # simple echo response in English
    reply_en = "You said: " + en
    if lang != 'en':
        return translate_from_en(reply_en, lang), lang
    return reply_en, lang
