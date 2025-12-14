# Imports
from flask import Flask, render_template
from flask_scss import Scss
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

# My App Setup
app = Flask(__name__)
Scss(app)

# configure the SQLite database, relative to the app instance folder
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
# initialize the app with the extension
db = SQLAlchemy(app)

# Data Class ~ Row of data
class MyTask(db.model):
    id = db.column(db.integer, primary_key = True)
    content = db.column(db.string(100), nullable = False)
    completed = db.column(db.integer, default = 0)
    created = db.column(db.DateTime, default = datetime.utcnow)

    def __repr__(self) -> str:
        return f"Task {self.id}"

# Routes to Webpages
@app.route("/")
def index():
    return render_template("index.html")

if __name__ in "__main__":
    with app.app_context():
        db.create_all()
    
    app.run(debug=True)