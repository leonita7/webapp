
import secrets
from flask import Flask, render_template, request, redirect, url_for, abort
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import LoginManager, login_user, logout_user, login_required, current_user

from sqlalchemy import or_

app = Flask(__name__)
app.config["SECRET_KEY"] = secrets.token_hex(32)

login_manager = LoginManager(app)
login_manager.login_view = "login"

from db import db, User, Listing
from favorite_forms import FavoriteForm


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        first_name = request.form.get('first_name', '').strip()
        last_name = request.form.get('last_name', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')

        if password != confirm_password:
            return render_template('register.html', error='Die Passwörter stimmen nicht überein.')

        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            return render_template('register.html', error='Diese E-Mail-Adresse ist bereits registriert.')

        new_user = User(
            first_name=first_name,
            last_name=last_name,
            email=email,
            password_hash=generate_password_hash(password)
        )

        db.session.add(new_user)
        db.session.commit()

        return redirect(url_for('index'))

    return render_template('register.html')
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')

        user = User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            next_page = request.args.get('next')

            if next_page and next_page.startswith('/') and not next_page.startswith('//'):
                return redirect(next_page)

            return redirect(url_for('index'))

        return render_template('login.html', error='E-Mail-Adresse oder Passwort ist falsch.')
    return render_template('login.html')
@app.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('index'))
@app.route('/')
def index():
    return render_template('index.html')
@app.route('/profile')
@login_required
def profile():
    return render_template('profile.html', listings=current_user.listings)


@app.route('/listings/')
def listings():

    suche = request.args.get('suche', '').strip()
    art = request.args.get('art', '')

    query = Listing.query.filter_by(status='available')

    if suche:
        query = query.filter(
            or_(
                Listing.title.ilike(f'%{suche}%'),
                Listing.description.ilike(f'%{suche}%')
            )
        )

    if art:
        query = query.filter_by(listing_type=art)

    sortierung = request.args.get('sortierung', 'neueste')

    if sortierung == 'aelteste':
        query = query.order_by(Listing.listing_id.asc())
    else:
        query = query.order_by(Listing.listing_id.desc())

    listings = query.all()
    form = FavoriteForm()

    return render_template('listings.html', listings=listings, form=form)


@app.route('/favorites/')
@login_required
def favorites():
    listings = [
        listing for listing in current_user.favorites
        if listing.status == 'available'
    ]

    form = FavoriteForm()

    return render_template('favorites.html', listings=listings, form=form)


@app.route('/favorites/<int:listing_id>/add/', methods=['POST'])
@login_required
def add_favorite(listing_id):
    form = FavoriteForm()

    if not form.validate_on_submit():
        abort(400)

    listing = db.get_or_404(Listing, listing_id)

    if listing.status != 'available':
        abort(404)

    if listing not in current_user.favorites:
        current_user.favorites.append(listing)
        db.session.commit()

    return redirect(url_for('listings'))

@app.route('/favorites/<int:listing_id>/remove/', methods=['POST'])
@login_required
def remove_favorite(listing_id):
    form = FavoriteForm()

    if not form.validate_on_submit():
        abort(400)

    listing = db.get_or_404(Listing, listing_id)

    if listing in current_user.favorites:
        current_user.favorites.remove(listing)
        db.session.commit()

    return redirect(url_for('favorites'))


@app.route('/favorites/clear/', methods=['POST'])
@login_required
def clear_favorites():
    form = FavoriteForm()

    if not form.validate_on_submit():
        abort(400)

    current_user.favorites.clear()
    db.session.commit()

    return redirect(url_for('favorites'))
