from flask_wtf import FlaskForm
from wtforms.fields import SubmitField


class FavoriteForm(FlaskForm):
    submit = SubmitField('Angebot merken')