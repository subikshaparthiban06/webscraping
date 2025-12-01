from flask import Flask, render_template
from models import SessionLocal, Movie

app = Flask(__name__)

@app.route("/")
def index():
    session = SessionLocal()
    movies = session.query(Movie).order_by(Movie.id).all()
    return render_template("index.html", movies=movies)

if __name__ == "__main__":
    app.run(debug=True)
