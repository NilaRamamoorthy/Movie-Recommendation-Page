from flask import Flask, render_template

app = Flask(__name__)

@app.route("/movies")
def movies():
    movie_list = [
        {
            "title": "Dune: Part Two",
            "poster": "dune.jpg",
            "rating": 5,
            "new_release": True
        },
        {
            "title": "Oppenheimer",
            "poster": "oppenheimer.jpg",
            "rating": 4,
            "new_release": False
        },
        {
            "title": "Soul",
            "poster": "soul.jpg",
            "rating": 5,
            "new_release": False
        }
    ]
    return render_template("movies.html", movies=movie_list)

if __name__ == "__main__":
    app.run(debug=False)
