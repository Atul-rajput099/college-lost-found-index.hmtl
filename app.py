from flask import Flask, render_template, request, redirect, url_for
import sqlite3
from authlib.integrations.flask_client import OAuth
import os
from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3

app = Flask(__name__)
app.secret_key = "mera_secret_key"


oauth = OAuth(app)
google = oauth.register(
    name='google',
    client_id=os.environ.get("GOOGLE_CLIENT_ID", "APNA_CLIENT_ID_YAHAN_DALO"),
    client_secret=os.environ.get("GOOGLE_CLIENT_SECRET", "APNA_CLIENT_SECRET_YAHAN_DALO"),
    server_metadata_url='https://accounts.google.com/.well-known/openid-configuration',
    client_kwargs={'scope': 'openid email profile'}
)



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
            contact TEXT NOT NULL,
            status INTEGER DEFAULT 0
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

@app.route('/mark_found/<int:item_id>')
def mark_found(item_id):
    conn = sqlite3.connect("items.db")
    cursor = conn.cursor()
    cursor.execute('UPDATE items SET status = 1 WHERE id = ?', (item_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

@app.route('/delete/<int:item_id>')
def delete(item_id):
    conn = sqlite3.connect("items.db")
    cursor = conn.cursor()
    cursor.execute('DELETE FROM items WHERE id = ?', (item_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))
    
@app.route('/login/google')
def google_login():
    redirect_uri = url_for('google_callback', _external=True)
    return google.authorize_redirect(redirect_uri)

@app.route('/auth/callback')
def google_callback():
    token = google.authorize_access_token()
    user_info = token.get('userinfo')
    
    if user_info:
        email = user_info['email']
        name = user_info.get('name', email.split('@')[0])
        
        # Session mein user ka email/name save kar do
        session['user'] = email
        session['name'] = name
        
        # Optional: Agar aap user ko users table mein save karna chahte ho
        conn = sqlite3.connect("items.db")
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE username = ?', (email,))
        if not cursor.fetchone():
            cursor.execute('INSERT INTO users (username, password) VALUES (?, ?)', (email, 'google_oauth_user'))
            conn.commit()
        conn.close()
        
    return redirect(url_for('index'))
 @app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        # Simple check (apna username aur password yahan set karo)
        if username == "admin" and password == "1234":
            session['user'] = username
            return redirect(url_for('index'))
        else:
            return "Galat Username ya Password!"

    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('user', None)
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
