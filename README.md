# c2d-flask-uploads

- **Tests:** files written to disk, which need a persistent volume on `./uploads`
- **Framework:** Flask
- **Port:** 5000 (reads `PORT`)
- **Databases and services:** none, only the `uploads` folder
- **Variables:** `APP_MESSAGE` (optional), `PORT` (optional)
- **Version:** edit `version.py`
- **Lock file:** `requirements.txt` pins every package, from `pip freeze`

| Step | Command |
|---|---|
| Install | `pip install -r requirements.txt` |
| Start | `python app.py`, or `gunicorn app:app --bind 0.0.0.0:$PORT` |

Only `.txt` files are accepted, and a request can be at most 1 MB. A file with the same name replaces the old one.

**Expected result:** upload a file, then redeploy. With a volume on `uploads`, the file is still listed. Without one, it is gone.
