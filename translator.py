import deepl


def translate_function(text):
    auth_key = "fdeb0f1e-ba72-118e-3eb4-c632b26c3174:fx"
    translator = deepl.Translator(auth_key)
    try:
        result = translator.translate_text(text, target_lang="EN-GB")
        return result.text
    except Exception as e:
        return f"An error occurred: {e}"
