from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms.fields import StringField, TextAreaField, SelectField, SubmitField, PasswordField
from wtforms.validators import InputRequired, Length, ValidationError, EqualTo


class CreateListingForm(FlaskForm):
    title = StringField('Titel', validators=[InputRequired(), Length(max=100)])
    description = TextAreaField('Beschreibung', validators=[InputRequired(), Length(max=1000)])
    category_id = SelectField('Kategorie', coerce=int, validators=[InputRequired()])

    condition = SelectField('Zustand', choices=[
        ('like_new', 'Wie neu'),
        ('very_good', 'Sehr gut'),
        ('good', 'Gut'),
        ('acceptable', 'Akzeptabel')
    ], validators=[InputRequired()])

    campus = SelectField('Übergabeort (Campus)', choices=[
        ('schoeneberg', 'Campus Schöneberg'),
        ('lichtenberg', 'Campus Lichtenberg')
    ], validators=[InputRequired()])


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
        

class EditListingForm(CreateListingForm):
    submit = SubmitField('Änderungen speichern')

class DeleteListingForm(FlaskForm):
    submit = SubmitField('Angebot löschen')

class ChangeListingStatusForm(FlaskForm):
    submit = SubmitField('Status ändern')

class EditProfileForm(FlaskForm):
    first_name = StringField(
        'Vorname',
        validators=[InputRequired(), Length(max=100)]
    )
    last_name = StringField(
        'Nachname',
        validators=[InputRequired(), Length(max=100)]
    )
    submit = SubmitField('Profildaten speichern')


class ChangePasswordForm(FlaskForm):
    current_password = PasswordField(
        'Aktuelles Passwort',
        validators=[InputRequired()]
    )
    new_password = PasswordField(
        'Neues Passwort',
        validators=[
            InputRequired(),
            Length(min=8, message='Das Passwort muss mindestens 8 Zeichen lang sein.')
        ]
    )
    confirm_password = PasswordField(
        'Neues Passwort wiederholen',
        validators=[
            InputRequired(),
            EqualTo('new_password', message='Die Passwörter stimmen nicht überein.')
        ]
    )
    submit = SubmitField('Passwort ändern')