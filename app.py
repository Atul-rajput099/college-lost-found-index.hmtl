from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    item_type = request.form['type']
    title = request.form['title']
    location = request.form['location']
    contact = request.form['contact']
    return f"Received: {item_type} - {title} at {location} ({contact})"

if __name__ == '__main__':
    app.run(debug=True)
