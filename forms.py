from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms.fields import StringField, TextAreaField, SelectField, SubmitField
from wtforms.validators import InputRequired, Length, ValidationError


class CreateListingForm(FlaskForm):
    title = StringField('Titel', validators=[InputRequired(), Length(max=100)])
    description = TextAreaField('Beschreibung', validators=[InputRequired(), Length(max=1000)])
    category_id = SelectField('Kategorie', coerce=int, validators=[InputRequired()])

    listing_type = SelectField('Angebotsart', choices=[
        ('giveaway', 'Verschenken'),
        ('exchange', 'Tauschen')
    ], validators=[InputRequired()])
    desired_item = StringField('Gewünschter Tauschartikel', validators=[Length(max=200)])
    image = FileField('Bild', validators=[FileAllowed(['jpg', 'jpeg', 'png'], 'Nur Bilder erlaubt!')])
    submit = SubmitField('Angebot erstellen')

    def validate_desired_item(self, field):
        if self.listing_type.data == 'exchange' and not (field.data or '').strip():
            raise ValidationError('Bitte gib einen gewünschten Tauschartikel an.')