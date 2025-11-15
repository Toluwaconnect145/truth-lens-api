from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/analyze', methods=['POST'])
def analyze_account():
    data = request.get_json()
    url = data.get('url', '')
    
    # Simple detection logic
    if 'crypto' in url or 'bitcoin' in url:
        return jsonify({'status': 'fake', 'message': 'High bot risk detected'})
    elif 'elon' in url or 'musk' in url:
        return jsonify({'status': 'fake', 'message': 'Fake celebrity account'})
    else:
        return jsonify({'status': 'real', 'message': 'Genuine account patterns'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
