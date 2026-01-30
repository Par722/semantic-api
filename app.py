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
        words = data.get('q', [])
        target_lang = data.get('target', 'en')
        
        if not words:
            return jsonify({"translatedText": []})

        # === ЗМІНА 1: Жорсткий ліміт ===
        # Якщо слів більше 50, беремо тільки перші 50.
        # Це врятує сервер від перевантаження.
        if len(words) > 50:
             print(f"⚠️ Trimming request from {len(words)} to 50 words to avoid timeout.")
             words = words[:50]

        print(f"🔄 Translating {len(words)} words...")
        
        translator = GoogleTranslator(source='auto', target=target_lang)
        
        # deep-translator робить запити послідовно або групами, це довго.
        translated_list = translator.translate_batch(words)

        return jsonify({"translatedText": translated_list})

    except Exception as e:
        print(f"❌ Error: {e}")
        # Повертаємо пустий список замість помилки 500, щоб розширення не ламалось
        return jsonify({"translatedText": [], "error": str(e)}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)