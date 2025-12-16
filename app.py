from flask import Flask, render_template, request, jsonify
import time

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/check', methods=['POST'])
def check():
    last_activity = request.json.get('last_activity')
    current_time = time.time()
    if current_time - last_activity > 5:  # 5 seconds timeout
        return jsonify({'status': 'timeout'})
    return jsonify({'status': 'continue'})

if __name__ == '__main__':
    app.run(debug=True)