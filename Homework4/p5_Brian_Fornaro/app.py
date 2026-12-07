import os
import re
import secrets
import sqlite3
from contextlib import closing
from datetime import datetime
from pathlib import Path

from flask import Flask, redirect, render_template, request, session, url_for

app = Flask(__name__, instance_relative_config=True)
app.config.from_mapping(
    DATABASE=Path(app.instance_path) / "comments.sqlite3",
    SECRET_KEY=os.environ.get("SECRET_KEY") or secrets.token_hex(32),
    PROGRAM_AUTHOR=os.environ.get("PROGRAM_AUTHOR", "Brian Fornaro"),
    MAX_CONTENT_LENGTH=32_768,
)

HASHTAG = re.compile(r"#?([\w]+)")
WORD = re.compile(r"\w+")


def load_comments(new_comment=None):
    database = app.config["DATABASE"]
    database.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(database)) as connection, connection:
        connection.row_factory = sqlite3.Row
        connection.execute("""
            CREATE TABLE IF NOT EXISTS comments (
                id INTEGER PRIMARY KEY,
                author TEXT NOT NULL,
                body TEXT NOT NULL,
                tags TEXT NOT NULL,
                posted_at TEXT NOT NULL
            )
        """)
        if new_comment is not None:
            connection.execute(
                "INSERT INTO comments (author, body, tags, posted_at) VALUES (?, ?, ?, ?)",
                new_comment,
            )
        rows = connection.execute("SELECT * FROM comments ORDER BY id DESC").fetchall()

    return [
        {
            "author": row["author"],
            "body": row["body"],
            "tags": row["tags"].split(),
            "posted_at": row["posted_at"],
            "display_time": datetime.fromisoformat(row["posted_at"]).strftime(
                "%b %d, %Y at %I:%M %p"
            ),
        }
        for row in rows
    ]


@app.context_processor
def shared_template_values():
    return {"program_author": app.config["PROGRAM_AUTHOR"]}


@app.route("/", methods=["GET", "POST"])
def index():
    author = session.get("author", "")
    body = tags = error = ""
    if request.method == "POST":
        author = request.form.get("author", "").strip()
        body = request.form.get("body", "").strip()
        tags = request.form.get("tags", "").strip()
        entries = tags.replace(",", " ").split()
        if not author or not body:
            error = "Enter your name and a comment."
        elif len(author) > 60 or len(body) > 2000 or len(tags) > 240:
            error = "Keep your name, comment, and hashtags within the field limits."
        elif any(not HASHTAG.fullmatch(tag) for tag in entries):
            error = "Separate hashtags with spaces or commas, for example #NBA, #Heat."
        else:
            normalized = " ".join(dict.fromkeys("#" + tag.lstrip("#") for tag in entries))
            timestamp = datetime.now().astimezone().isoformat(timespec="seconds")
            load_comments((author, body, normalized, timestamp))
            session["author"] = author
            return redirect(url_for("index"), code=303)

    return render_template(
        "index.html", comments=load_comments(), name=author,
        body=body, tags=tags, error=error,
    ), 400 if error else 200


@app.get("/search")
def search():
    query = request.args.get("q", "").strip()
    author = request.args.get("author", "").strip()
    terms = re.findall(r"#?\w+", query.casefold())
    matches = []
    for comment in load_comments():
        if author.casefold() not in comment["author"].casefold():
            continue
        tags = {tag.casefold() for tag in comment["tags"]}
        words = set(WORD.findall(comment["body"].casefold()))
        searchable = tags | words | {tag[1:] for tag in tags}
        if all(term in searchable for term in terms):
            matches.append(comment)
    return render_template("search.html", comments=matches, q=query, author=author)


if __name__ == "__main__":
    app.run()

