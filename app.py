
from flask import Flask, render_template, request, redirect, url_for
from sqlalchemy import or_
import os
from uuid import uuid4
from werkzeug.utils import secure_filename

app = Flask(__name__)

app.config.from_mapping(
    SECRET_KEY='hwr_share_just_for_dev_environment'
)

from db import db, Listing, Category, User, ListingImage
from forms import CreateListingForm, DeleteListingForm


@app.route('/')
def index():
    return render_template('index.html')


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

    return render_template('listings.html', listings=listings)

@app.route('/listings/create/', methods=['GET', 'POST'])
def create_listing():
    form = CreateListingForm()
    categories = db.session.execute(db.select(Category)).scalars().all()
    form.category_id.choices = [(category.category_id, category.name) for category in categories]
   
    if form.validate_on_submit():
        listing = Listing(
            user_id=1,
            category_id=form.category_id.data,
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
def edit_listing(listing_id):
    listing = db.get_or_404(Listing, listing_id)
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
def delete_listing(listing_id):
    listing = db.get_or_404(Listing, listing_id)
    form = DeleteListingForm()

    if form.validate_on_submit():
        listing.status = 'deleted'
        db.session.commit()

    return redirect(url_for('listings'))

@app.route('/listings/<int:listing_id>/delete/confirm/')
def confirm_delete_listing(listing_id):
    listing = db.get_or_404(Listing, listing_id)
    form = DeleteListingForm()

    return render_template('confirm_delete_listing.html', listing=listing, form=form)