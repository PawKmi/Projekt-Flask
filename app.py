from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect("movies.db")
    return conn


@app.route('/', methods=['GET'])
def home():
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("SELECT id, title, year, actors FROM movies")
    movies = cur.fetchall()

    conn.close()
    return render_template('home.html', movies=movies)


@app.route('/addMovie', methods=['GET', 'POST'])
def add_movie():
    if request.method == 'POST':
        title = request.form.get('title')
        year = request.form.get('year')
        actors = request.form.get('actors')

        conn = get_db_connection()
        cursor = conn.cursor()

        query = "INSERT INTO movies (title, year, actors) VALUES (?, ?, ?)"
        cursor.execute(query, (title, year, actors))
        conn.commit()
        conn.close()

        return redirect(url_for('home'))

    return render_template('add.html')


if __name__ == "__main__":
    app.run(debug=True)