from flask import Flask, request, jsonify
from flask_cors import CORS
from deep_translator import GoogleTranslator

app = Flask(__name__)
# Дозволяємо запити з будь-якого джерела (для роботи розширення)
CORS(app)

@app.route('/', methods=['GET'])
def home():
    return jsonify({"status": "online", "message": "Semantic Immersion API is running"})

@app.route('/translate', methods=['POST'])
def translate():
    try:
        # Отримуємо дані від розширення
        data = request.json
        words = data.get('q', [])
        target_lang = data.get('target', 'en')
        
        if not words or not isinstance(words, list):
            return jsonify({"error": "Invalid data format. 'q' must be a list of words."}), 400

        # Ліміт для безпеки (щоб не перевантажити безкоштовний сервер)
        if len(words) > 500:
             words = words[:500]

        print(f"🔄 Receiving {len(words)} words for translation...")
        
        # Використовуємо Google Translate (через бібліотеку deep-translator)
        # Це працює без API ключів
        translator = GoogleTranslator(source='auto', target=target_lang)
        
        # Batch translation (переклад списком)
        translated_list = translator.translate_batch(words)

        return jsonify({"translatedText": translated_list})

    except Exception as e:
        print(f"❌ Error: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)