from flask import Flask, render_template
import sqlite3
from flask import session, request, redirect
import pandas as pd
from flask import send_file
from werkzeug.security import check_password_hash

app = Flask(__name__)

def get_data():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    cursor.execute("SELECT nis, nama, waktu, status FROM absensi ORDER BY waktu DESC")
    data = cursor.fetchall()
    conn.close()
    return data

@app.route("/")
def index():
    data = get_data()
    return render_template("index.html", data=data)

if __name__ == "__main__":
    app.run(debug=True)

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()
        cursor.execute("SELECT password, role FROM users WHERE username=?", (username,))
        user = cursor.fetchone()

        if user and check_password_hash(user[0], password):
            session['login'] = True
            session['role'] = user[1]
            return redirect('/')
        return "Login gagal"
    return render_template('login.html')

@app.route('/')
def index():
    if 'login' not in session:
        return redirect('/login')
    return None


# migrasi ke excel
@app.route('/export')
def export():
    conn = sqlite3.connect("database.db")
    df = pd.read_sql_query("SELECT * FROM absensi", conn)
    df.to_excel("absensi.xlsx", index=False)
    return send_file("absensi.xlsx", as_attachment=True)

