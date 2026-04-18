from flask import Flask, flash

app=Flask(__name__)


# Set a secret key for session management (required for flashing messages)

@app.route('/')
def home():
    return "Hello, World!"

@app.route('/about')
def about():
    return "This is the about page."


@app.route('/contact')
def contact():
    return "This is the contact page."

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)