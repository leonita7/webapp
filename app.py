
from flask import Flask, render_template

app = Flask(__name__)

from db import db

@app.route('/')
def index():
    return render_template('index.html')



@app.route('/lists/')
def lists():
    return 'Todo: implement business logic to show all to-do lists'

@app.route('/lists/<int:id>')
def list(id):
    return 'Todo: implement business logic to show all to-dos of a particular list'
