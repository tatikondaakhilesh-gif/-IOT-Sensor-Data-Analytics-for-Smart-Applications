from flask import Flask, render_template, jsonify
import random

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/data')
def get_data():

    temperature = random.randint(20, 40)
    humidity = random.randint(40, 90)
    gas = random.randint(50, 200)

    alert = ""

    if temperature > 35:
        alert = "High Temperature Alert!"

    return jsonify({
        "temperature": temperature,
        "humidity": humidity,
        "gas": gas,
        "alert": alert
    })

if __name__ == '__main__':
    app.run(debug=True)