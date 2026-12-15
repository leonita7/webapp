
import secrets
from flask import Flask, render_template, request, redirect, url_for, abort, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import LoginManager, login_user, logout_user, login_required, current_user

from sqlalchemy import or_
import os
from uuid import uuid4
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config["SECRET_KEY"] = secrets.token_hex(32)

login_manager = LoginManager(app)
login_manager.login_view = "login"

@login_manager.unauthorized_handler
def unauthorized():
    if request.path.startswith('/api/'):
        return jsonify({"error": "Anmeldung erforderlich."}), 401

    return redirect(url_for('login'))

from db import db, User, Listing, Category, ListingImage, ListingStatus
from forms import CreateListingForm, DeleteListingForm, EditProfileForm, ChangePasswordForm,  ChangeListingStatusForm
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

        return redirect(url_for('listings'))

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

            return redirect(url_for('listings'))

        return render_template('login.html', error='E-Mail-Adresse oder Passwort ist falsch.')
    return render_template('login.html')
@app.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('index'))
@app.route('/')
def index():
    return render_template('index.html')


@app.route('/impressum')
def impressum():
    return render_template('impressum.html')

@app.route('/datenschutz')
def datenschutz():
    return render_template('datenschutz.html')

@app.route('/profile')
@login_required
def profile():
    status_form = ChangeListingStatusForm()
    listings = Listing.query.join(ListingStatus).filter(
        Listing.user_id == current_user.user_id,
        ListingStatus.name != 'deleted'
    ).all()

    active_count = Listing.query.join(ListingStatus).filter(
        Listing.user_id == current_user.user_id,
        ListingStatus.name.in_(['available', 'reserved'])
    ).count()

    completed_count = Listing.query.join(ListingStatus).filter(
        Listing.user_id == current_user.user_id,
        ListingStatus.name == 'completed'
    ).count()

    saved_count = len(current_user.favorites)

    return render_template(
        'profile.html',
        listings=listings,
        active_count=active_count,
        completed_count=completed_count,
        saved_count=saved_count,
        status_form=status_form
    )
@app.route('/profile/edit', methods=['GET', 'POST'])
@login_required
def edit_profile():
    form = EditProfileForm()

    if form.validate_on_submit():
        current_user.first_name = form.first_name.data.strip()
        current_user.last_name = form.last_name.data.strip()
        db.session.commit()
        return redirect(url_for('profile'))

    if request.method == 'GET':
        form.first_name.data = current_user.first_name
        form.last_name.data = current_user.last_name

    return render_template('edit_profile.html', form=form)
@app.route('/profile/password', methods=['GET', 'POST'])
@login_required
def change_password():
    form = ChangePasswordForm()

    if form.validate_on_submit():
        if not check_password_hash(
            current_user.password_hash,
            form.current_password.data
        ):
            form.current_password.errors.append(
                'Das aktuelle Passwort ist falsch.'
            )
        else:
            current_user.password_hash = generate_password_hash(
                form.new_password.data
            )
            db.session.commit()
            return redirect(url_for('profile'))

    return render_template('change_password.html', form=form)
@app.route('/listings/')
@login_required
def listings():

    suche = request.args.get('suche', '').strip()
    art = request.args.get('art', '')

    query = Listing.query.join(ListingStatus).filter(
    ListingStatus.name.in_(['available', 'reserved'])
    )

    if suche:
        query = query.filter(
            or_(
                Listing.title.ilike(f'%{suche}%'),
                Listing.description.ilike(f'%{suche}%')
            )
        )

    if art in ['Tauschen', 'tauschen', 'exchange']:
        query = query.filter(
            Listing.listing_type.in_(['Tauschen', 'tauschen', 'exchange'])
        )

    elif art in ['Verschenken', 'verschenken', 'giveaway']:
        query = query.filter(
            Listing.listing_type.in_(['Verschenken', 'verschenken', 'giveaway'])
        )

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
        if listing.status.name in ['available','reserved']
        and listing.user_id != current_user.user_id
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

    if listing.user_id == current_user.user_id:
        abort(403)

    if listing.status.name != 'available':
        abort(404)

    if listing not in current_user.favorites:
        current_user.favorites.append(listing)
        db.session.commit()

    return redirect(url_for('listings'))

    return render_template('listings.html', listings=listings)


@app.route('/api/listings/', methods=['GET'])
@login_required
def api_listings():
    listings = Listing.query.join(ListingStatus).filter(
        ListingStatus.name.in_(['available', 'reserved'])
    ).all()

    return jsonify({
        "listings": [
            {
                "id": listing.listing_id,
                "title": listing.title,
                "description": listing.description,
                "type": listing.listing_type,
                "status": listing.status.name,
                "condition": listing.condition,
                "campus": listing.campus,
                "image_urls": [
                url_for('static', filename=image.image_url.removeprefix('/static/'))
                for image in listing.images
                ]
            }
            for listing in listings
        ]
    }), 200


@app.route('/api/listings/<int:listing_id>/', methods=['GET'])
@login_required
def api_listing_detail(listing_id):
    listing = Listing.query.join(ListingStatus).filter(
        Listing.listing_id == listing_id,
        ListingStatus.name.in_(['available', 'reserved'])
    ).first()

    if listing is None:
        return jsonify({
            "error": "Angebot nicht gefunden."
        }), 404

    return jsonify({
        "id": listing.listing_id,
        "title": listing.title,
        "description": listing.description,
        "type": listing.listing_type,
        "status": listing.status.name,
        "condition": listing.condition,
        "campus": listing.campus,
        "image_urls": [
            url_for('static', filename=image.image_url.removeprefix('/static/'))
            for image in listing.images
         ]
    }), 200


@app.route('/listings/create/', methods=['GET', 'POST'])
@login_required
def create_listing():
    form = CreateListingForm()
    categories = db.session.execute(db.select(Category)).scalars().all()
    form.category_id.choices = [(category.category_id, category.name) for category in categories]
    if form.validate_on_submit():
        available_status = db.session.execute(
            db.select(ListingStatus).filter_by(name='available')
        ).scalar_one()
        listing = Listing(
            user_id=current_user.user_id,
            category_id=form.category_id.data,
            status_id=available_status.status_id,
            title=form.title.data,
            description=form.description.data,
            listing_type=form.listing_type.data,
            condition=form.condition.data,
            campus=form.campus.data,
            desired_item=form.desired_item.data if form.listing_type.data == 'exchange' else None
        )

        db.session.add(listing)
        if form.image.data:
            image = form.image.data
            filename = secure_filename(image.filename)
            filename = str(uuid4()) + '_' + filename

            upload_folder = os.path.join(app.static_folder, 'uploads')
            os.makedirs(upload_folder, exist_ok=True)
            image.save(os.path.join(upload_folder, filename))
            listing_image = ListingImage(
                listing=listing,
                image_url='uploads/' + filename
            )

            db.session.add(listing_image)
        db.session.commit()

        return redirect(url_for('listings'))

    return render_template('create_listing.html', form=form)


@app.route('/listings/<int:listing_id>/edit/', methods=['GET', 'POST'])
@login_required
def edit_listing(listing_id):
    listing = db.get_or_404(Listing, listing_id)

    if listing.user_id != current_user.user_id:
        abort(403)

    if listing.status.name == 'deleted':
        abort(404)

    form = CreateListingForm(obj=listing)

    categories = db.session.execute(db.select(Category)).scalars().all()
    form.category_id.choices = [(category.category_id, category.name) for category in categories]


    if form.validate_on_submit():
        listing.title = form.title.data
        listing.description = form.description.data
        listing.category_id = form.category_id.data
        listing.listing_type = form.listing_type.data
        listing.condition = form.condition.data
        listing.campus = form.campus.data
        listing.desired_item = form.desired_item.data if form.listing_type.data == 'exchange' else None

        db.session.commit()

        return redirect(url_for('listings'))

    return render_template('edit_listing.html', form=form, listing=listing)

@app.route('/listings/<int:listing_id>/delete/', methods=['POST'])
@login_required
def delete_listing(listing_id):
    listing = db.get_or_404(Listing, listing_id)

    if listing.user_id != current_user.user_id:
        abort(403)

    if listing.status.name == 'deleted':
        abort(404)

    form = DeleteListingForm()

    if form.validate_on_submit():
        deleted_status = db.session.execute(
            db.select(ListingStatus).filter_by(name='deleted')
        ).scalar_one()
        listing.status_id = deleted_status.status_id
        db.session.commit()

    return redirect(url_for('listings'))

@app.route('/listings/<int:listing_id>/status/<string:status_name>/', methods=['POST'])
@login_required
def change_listing_status(listing_id, status_name):
    listing = db.get_or_404(Listing, listing_id)

    if listing.user_id != current_user.user_id:
        abort(403)

    if listing.status.name == 'deleted':
        abort(404)

    form = ChangeListingStatusForm()

    if not form.validate_on_submit():
        abort(400)

    allowed_transitions = {
        'available': ['reserved', 'completed'],
        'reserved': ['available', 'completed']
    }

    if status_name not in allowed_transitions.get(listing.status.name, []):
        abort(409)

    new_status = db.session.execute(
        db.select(ListingStatus).filter_by(name=status_name)
    ).scalar_one()

    listing.status_id = new_status.status_id
    db.session.commit()

    return redirect(url_for('profile'))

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
@app.route('/listings/<int:listing_id>/delete/confirm/')
@login_required
def confirm_delete_listing(listing_id):
    listing = db.get_or_404(Listing, listing_id)

    if listing.user_id != current_user.user_id:
        abort(403)

    if listing.status.name == 'deleted':
        abort(404)

    form = DeleteListingForm()

    return render_template('confirm_delete_listing.html', listing=listing, form=form)
from chat_feature import chat_feature
app.register_blueprint(chat_feature)
