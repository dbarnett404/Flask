from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

@app.route("/")
def home():
    connection = sqlite3.connect("movies.db")
    connection.row_factory = sqlite3.Row

    movies = connection.execute(
        "SELECT * FROM movies ORDER BY rating DESC"
    ).fetchall()

    connection.close()

    return render_template("index.html", movies=movies)