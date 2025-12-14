# Offline English-Persian dictionary
# use http://127.0.0.1:5000/?w=apple to translate word in English to Persian
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/")
def main():
    db = sqlite3.connect("Dictionary//D.m2")
    word = request.args.get("w")
    courser = db.cursor()
    courser.execute(f"""SELECT * FROM word WHERE wname='{word}';""")
    result = courser.fetchall()
    return result[0][2]


if __name__ == "__main__":
    app.run()
