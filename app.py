from flask import Flask, render_template, jsonify
import json

app = Flask(__name__)

# Load grocery data
with open('data.json', 'r') as f:
    grocery_items = json.load(f)

@app.route('/')
def index():
    return render_template('index.html', items=grocery_items)

if __name__ == '__main__':
    app.run(debug=True)
