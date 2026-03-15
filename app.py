from flask import Flask, render_template, request, redirect, session, send_from_directory
from flask_socketio import SocketIO, send
import os
from config import *

app = Flask(__name__)
app.secret_key = "secret123"

socketio = SocketIO(app)

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

@app.route("/")
def home():

    if "user" not in session:
        return redirect("/login")

    files = os.listdir(UPLOAD_FOLDER)

    return render_template("dashboard.html", files=files, user=session["user"])


@app.route("/login", methods=["GET","POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if USERS.get(username) == password:
            session["user"] = username
            return redirect("/")

        return "Invalid login"

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.pop("user",None)
    return redirect("/login")


@app.route("/upload", methods=["POST"])
def upload():
    if "file" not in request.files:
        return "No file part", 400
    file = request.files["file"]
    if file.filename == "":
        return "No selected file", 400
    if file:
        try:
            path = os.path.join(UPLOAD_FOLDER, file.filename)
            file.save(path)
            return "success"
        except Exception as e:
            return f"Error saving file: {str(e)}", 500
    return "Invalid file", 400


@app.route("/download/<filename>")
def download(filename):

    return send_from_directory(UPLOAD_FOLDER, filename, as_attachment=True)


@socketio.on("message")
def handle_message(msg):
    send(msg, broadcast=True)


if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=5001)