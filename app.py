from flask import Flask, flash, redirect, render_template, request, url_for

app = Flask(__name__)
app.config["SECRET_KEY"] = "beginner-blog-secret-key"


puzzles = [
    {
        "title": "Stuck on the middle-left box",
        "author": "Avery",
        "grid": "530070000\n600195000\n098000060\n800060003\n400803001\n700020006\n060000280\n000419005\n000080079",
        "question": "Can someone explain the next logical step?",
    }
]

posts = [
    {
        "title": "What is your favorite Sudoku strategy?",
        "author": "Jordan",
        "body": "I am practicing candidates and hidden singles. What strategy helped you improve most?",
    }
]


@app.route("/")
def index():
    return render_template("index.html", puzzles=puzzles, posts=posts)


@app.route("/puzzles")
def puzzle_list():
    return render_template("puzzles.html", puzzles=puzzles)


@app.route("/posts")
def post_list():
    return render_template("posts.html", posts=posts)


@app.route("/new", methods=["GET", "POST"])
def new_post():
    if request.method == "POST":
        kind = request.form.get("kind", "post")
        title = request.form.get("title", "").strip()
        author = request.form.get("author", "Anonymous").strip() or "Anonymous"

        if not title:
            flash("Please add a title before submitting.", "danger")
            return render_template("new_post.html")

        if kind == "puzzle":
            grid = request.form.get("grid", "").strip()
            question = request.form.get("body", "").strip()
            if not grid:
                flash("Please paste a Sudoku grid.", "danger")
                return render_template("new_post.html")
            puzzles.insert(0, {"title": title, "author": author, "grid": grid, "question": question})
            flash("Your Sudoku puzzle was uploaded!", "success")
        else:
            body = request.form.get("body", "").strip()
            if not body:
                flash("Please write a message.", "danger")
                return render_template("new_post.html")
            posts.insert(0, {"title": title, "author": author, "body": body})
            flash("Your post was published!", "success")

        return redirect(url_for("index"))

    return render_template("new_post.html")


if __name__ == "__main__":
    app.run(debug=True)
