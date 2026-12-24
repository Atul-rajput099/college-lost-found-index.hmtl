from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)
DB_NAME = "items.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            type TEXT NOT NULL,
            title TEXT NOT NULL,
            location TEXT NOT NULL,
            contact TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

@app.route('/')
def index():
    init_db()
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM items ORDER BY id DESC')
    items = cursor.fetchall()
    conn.close()
    return render_template('index.html', items=items)

@app.route('/submit', methods=['POST'])
def submit():
    init_db()
    item_type = request.form['type']
    title = request.form['title']
    location = request.form['location']
    contact = request.form['contact']
    
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('INSERT INTO items (type, title, location, contact) VALUES (?, ?, ?, ?)',
                   (item_type, title, location, contact))
    conn.commit()
    conn.close()
    
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)




''' from flask import Flask, render_template, request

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
    app.run(debug=True)'''
