from flask import Flask, request, jsonify
from translator import translate_text
app = Flask(__name__)

@app.route('/translate', methods=['POST'])
def translate():
    data = request.get_json()
    text = data.get('text')
    to_lang = data.get('to', 'en')
    translated = translate_text(text, to_lang)
    return jsonify({'translated_text': translated})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
