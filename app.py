import os
import time
from flask import Flask, request, jsonify, send_from_directory
from google import genai

app = Flask(__name__, static_folder='static')

@app.get('/')
def home():
    return send_from_directory('static', 'index.html')

@app.post('/api/chat')
def chat():
    api_key = os.environ.get('GEMINI_API_KEY')
    if not api_key:
        return jsonify(error='GEMINI_API_KEY is not configured on the server.'), 503
    data = request.get_json(silent=True) or {}
    message = (data.get('message') or '').strip()
    if not message:
        return jsonify(error='Please enter a message.'), 400
    history = data.get('history') or []
    if not isinstance(history, list):
        history = []
    lines = ['You are Laksh AI, a friendly and helpful personal AI assistant. Reply in the language used by the user (Tamil or English). Be clear, warm, and practical.']
    for item in history[-10:]:
        if isinstance(item, dict):
            role = 'User' if item.get('role') == 'user' else 'Laksh AI'
            content = str(item.get('text', ''))[:4000]
            lines.append(role + ': ' + content)
    lines.append('User: ' + message[:4000])
        try:
        client = genai.Client(api_key=api_key)

        for attempt in range(3):
            try:
                result = client.interactions.create(
                    model='gemini-3.8-flash',
                    input='\n'.join(lines)
                )
                return jsonify(reply=result.output_text)

            except Exception as exc:
                error = str(exc).lower()

                if attempt == 2 or not any(
                    x in error for x in ['503', 'service_unavailable', 'high demand']
                ):
                    raise

                time.sleep(2 * (attempt + 1))

    except Exception as exc:
        app.logger.exception('Gemini request failed')
        return jsonify(error='AI request failed. Please try again. Details: ' + str(exc)[:300]), 502
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', '5000')), debug=False)
