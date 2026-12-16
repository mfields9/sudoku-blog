# Sudoku Blog
Live site: https://sudoku-blog-3xs0.onrender.com/

## What it does
This is a blog site for people who enjoy sudoku puzzles. They have the opportunity to upload images or directly type in their puzzles, chat with others and ask for advice on their sudoku journey. 

## How I used AI
I am a beginner learning Python and Flask. Build a small Flask app:
A blog where people are able to upload their sudoku puzzles and ask for advice. Also able to post inquires or general posts.

Requirements:
- app.py with app = Flask(__name__) and one route per page
- templates/base.html with a main navigation bar linking every page
  and a footer; every other page extends it with {% block content %}
- at least 3 HTML pages: index.html plus at least two more
- at least one HTML form that the app processes and responds to
- Bootstrap 5 from a CDN for styling, no other frameworks
- no database: keep data in a Python list or read it from a JSON file
- requirements.txt containing Flask and gunicorn
- end app.py with: if __name__ == "__main__": app.run(debug=True)

Show every file with its full path, and explain each file in one
or two sentences

## How to run it
pip install -r requirements.txt
python app.py
