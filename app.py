from flask import Flask, request, jsonify
from flask_cors import CORS
from deep_translator import GoogleTranslator

app = Flask(__name__)
CORS(app)

@app.route('/', methods=['GET'])
def home():
    return jsonify({"status": "online"})

@app.route('/translate', methods=['POST'])
def translate():
    try:
        data = request.json
        text_segments = data.get('q', []) # Це можуть бути слова АБО цілі речення
        target_lang = data.get('target', 'en')
        
        if not text_segments:
            return jsonify({"translatedText": []})

        # === ВАЖЛИВО ===
        # Ми не обрізаємо запит жорстко. Ми довіряємо клієнту (розширенню),
        # що він надішле адекватну кількість (ми налаштуємо це в content.js).
        # Але про всяк випадок ліміт 100 сегментів, щоб не впала пам'ять.
        if len(text_segments) > 100:
             text_segments = text_segments[:100]

        print(f"🔄 Translating batch of {len(text_segments)} segments...")
        
        translator = GoogleTranslator(source='auto', target=target_lang)
        translated_list = translator.translate_batch(text_segments)

        return jsonify({"translatedText": translated_list})

    except Exception as e:
        print(f"❌ Error: {e}")
        return jsonify({"error": str(e), "translatedText": []}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)