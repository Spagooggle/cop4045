# Comment Board

Create a virtual environment if desired, then run these commands from the `p5` folder.

```powershell
python -m pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000. SQLite creates `instance/comments.sqlite3` when you first open the board. The app remembers the most recent posting name in the browser's session. For sessions to survive a server restart, set a stable, private `SECRET_KEY` environment variable.

Set `PROGRAM_AUTHOR` before starting the app to change the footer credit. It defaults to Brian Fornaro.

Search requires all entered terms to match. Words match whole words in the comment body or hashtag names. Terms starting with # match whole hashtags. The author field matches part of the name. Matches are case-insensitive and the newest posts appear first. Submit blank fields to browse all comments.

