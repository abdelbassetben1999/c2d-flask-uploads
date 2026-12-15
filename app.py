import logging
import os
from pathlib import Path

from flask import Flask, redirect, render_template_string, request
from werkzeug.utils import secure_filename

from version import VERSION

UPLOADS = Path(__file__).parent / "uploads"
UPLOADS.mkdir(exist_ok=True)
PORT = int(os.environ.get("PORT") or 5000)
PAGE = """<!doctype html>
<html lang="en">
<title>c2d-flask-uploads</title>
<h1>c2d-flask-uploads</h1>
<p>Version: {{ version }}</p>
<p>Message: {{ message }}</p>
<form method="post" action="/upload" enctype="multipart/form-data">
  <input type="file" name="file" accept=".txt" aria-label="Text file" required> <button>Upload</button>
</form>
<ul>{% for name in files %}<li>{{ name }}</li>{% endfor %}</ul>
</html>"""

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 1024 * 1024  # 1 MB for the whole request, Flask answers 413 above it
print(f"c2d-flask-uploads {VERSION} started", flush=True)


@app.after_request
def log(response):
    print(request.method, request.path, response.status_code, flush=True)
    return response


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/")
def index():
    return render_template_string(
        PAGE,
        version=VERSION,
        message=os.environ.get("APP_MESSAGE", "hello"),
        files=sorted(f.name for f in UPLOADS.glob("*.txt")),
    )


@app.post("/upload")
def upload():
    file = request.files.get("file")
    name = secure_filename(file.filename or "") if file else ""
    if not name.lower().endswith(".txt"):
        return "Only .txt files are accepted", 400
    file.save(UPLOADS / name)
    return redirect("/")


if __name__ == "__main__":
    logging.getLogger("werkzeug").setLevel(logging.ERROR)  # log() already prints each request
    app.run(host="0.0.0.0", port=PORT)
