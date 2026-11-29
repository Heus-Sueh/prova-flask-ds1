import os
from flask import Flask

app = Flask(__name__)
app.secret_key = "avaliacao_final_ds1"

app.config["UPLOAD_FOLDER"] = os.path.join("static", "uploads")
os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

from routes import *

if __name__ == "__main__":
    app.run(debug=True)