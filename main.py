#main.py

from googletrans import Translator, LANGUAGES

translator = Translator()

def CodeLang(lang):
    lang = lang.lower()
    if lang in LANGUAGES:
        return LANGUAGES[lang]
    for code, name in LANGUAGES.items():
        if name.lower() == lang:
            return code
    return "Error"

def LangDetect(txt):
    try:
        res = translator.detect(txt)
        return res.lang, res.confidence
    except:
        return "Error", 0

def TransLate(s, lang):
    try:
        code = lang.lower()
        if code not in LANGUAGES:
            for c, name in LANGUAGES.items():
                if name.lower() == code:
                    code = c
                    break
        res = translator.translate(s, dest=code)
        return res.text
    except:
        return "Error"

text = input("Text: ")
lang = input("Language: ")

print("Detected:", LangDetect(text))
print("CodeLang:", CodeLang(lang))
print("Translate:", TransLate(text, lang))