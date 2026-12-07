
import secrets
from flask import Flask, render_template
from flask_login import LoginManager

app = Flask(__name__)
app.config["SECRET_KEY"] = secrets.token_hex(32)

login_manager = LoginManager(app)
login_manager.login_view = "login"

from db import db, User


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))

@app.route('/')
def index():
    return render_template('index.html')



@app.route('/lists/')
def lists():
    return 'Todo: implement business logic to show all to-do lists'

@app.route('/lists/<int:id>')
def list(id):
    return 'Todo: implement business logic to show all to-dos of a particular list'
