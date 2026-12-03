from flask_wtf import FlaskForm
from wtforms.fields import StringField, TextAreaField, SelectField, SubmitField
from wtforms.validators import InputRequired, Length, Optional


class CreateListingForm(FlaskForm):
    title = StringField('Titel', validators=[InputRequired(), Length(max=100)])
    description = TextAreaField('Beschreibung', validators=[InputRequired(), Length(max=1000)])
    category_id = SelectField('Kategorie', coerce=int, validators=[InputRequired()])

    listing_type = SelectField('Angebotsart', choices=[
        ('giveaway', 'Verschenken'),
        ('exchange', 'Tauschen')
    ], validators=[InputRequired()])
    desired_item = StringField('Gewünschter Tauschartikel', validators=[Optional(), Length(max=200)])
    submit = SubmitField('Angebot erstellen')