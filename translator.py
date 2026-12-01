from deep_translator import GoogleTranslator, MyMemoryTranslator

SUPPORTED_LANGUAGES = {
    "ta": ("Tamil", "ta-IN"),
    "hi": ("Hindi", "hi-IN"),
    "fr": ("French", "fr-FR"),
    "es": ("Spanish", "es-ES"),
    "de": ("German", "de-DE"),
    "ja": ("Japanese", "ja-JP")
}

def translate_with_api(text, target_lang):
    if not text.strip():
        return "Error: Input text cannot be empty."

    lang_name, locale_code = SUPPORTED_LANGUAGES[target_lang]

    # Primary: GoogleTranslator
    try:
        return GoogleTranslator(source="auto", target=target_lang).translate(text)
    except Exception:
        # Fallback: MyMemoryTranslator (handles Google 429 rate-limit errors)
        try:
            print("Google server busy (rate-limited). Switching to backup translator...")
            return MyMemoryTranslator(source="en-US", target=locale_code).translate(text)
        except Exception as fallback_error:
            return f"Translation failed on both services: {fallback_error}"

def translate_with_transformer(text):
    if not text.strip():
        return "Error: Input text cannot be empty."
    try:
        from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

        model_name = "Helsinki-NLP/opus-mt-en-hi"
        print("Loading pre-trained Transformer model (English to Hindi)...")
        tokenizer = AutoTokenizer.from_pretrained(model_name)
        model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

        inputs = tokenizer(text, return_tensors="pt", padding=True)
        outputs = model.generate(**inputs, max_new_tokens=128)
        return tokenizer.decode(outputs[0], skip_special_tokens=True)
    except ImportError:
        return "Transformers library not installed. Run: pip install transformers torch sentencepiece"
    except Exception as error:
        return f"Transformer model error: {error}"

def main():
    print("=== Language Translation Application ===")
    print("1. Multi-Language Translation (API Mode with Fallback)")
    print("2. Neural Machine Translation (Hugging Face Transformer Mode - EN to HI)")

    choice = input("Select mode (1 or 2): ").strip()
    user_text = input("Enter text to translate: ")

    if choice == "1":
        display_langs = {code: info[0] for code, info in SUPPORTED_LANGUAGES.items()}
        print("Supported Language Codes:", display_langs)
        lang_code = input("Enter target language code (e.g., ta, hi, fr): ").strip().lower()
        if lang_code not in SUPPORTED_LANGUAGES:
            print("Invalid language code selected.")
            return
        result = translate_with_api(user_text, lang_code)
        print(f"\nTranslated Output ({SUPPORTED_LANGUAGES[lang_code][0]}): {result}")

    elif choice == "2":
        result = translate_with_transformer(user_text)
        print(f"\nTransformer Output (Hindi): {result}")

    else:
        print("Invalid choice. Please enter 1 or 2.")

if __name__ == "__main__":
    main()