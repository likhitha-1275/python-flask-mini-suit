
from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Welcome to My Flask Project!"

@app.route('/welcome')
def welcome():
    return "Welcome! Flask application is running successfully."

if __name__ == '__main__':
    app.run(debug=True)
