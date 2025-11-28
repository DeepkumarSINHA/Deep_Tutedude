from flask import Flask, render_template, request
from datetime import datetime
import requests

BACKEND_URL = 'http://127.0.0.1:9000'
app = Flask(__name__)

@app.route('/')
def home():
    day_of_week = datetime.today().strftime('%A')
    current_time = datetime.now().strftime('%H:%M:%S')
    return render_template('index.html',
                           day_of_week=day_of_week,
                           current_time=current_time)

@app.route('/submit', methods=['POST'])
def submit():
    form_data = dict(request.form)

    try:
        # Send form as form-data instead of JSON
        response = requests.post(BACKEND_URL + '/submit', data=form_data)
        if response.status_code == 200:
            return f"✅ {response.json()['message']}"
        else:
            return f"❌ Error from backend: {response.json().get('error', 'Unknown error')}"
    except requests.exceptions.RequestException as e:
        return f"❌ Failed to connect to backend: {e}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=True)
