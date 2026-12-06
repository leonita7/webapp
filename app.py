
from flask import Flask, render_template, request, redirect, url_for
from sqlalchemy import or_

app = Flask(__name__)

app.config.from_mapping(
    SECRET_KEY='hwr_share_just_for_dev_environment'
)

from db import db, Listing, Category, User
from forms import CreateListingForm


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
            desired_item=form.desired_item.data if form.listing_type.data == 'exchange' else None
        )

        db.session.add(listing)
        db.session.commit()

        return redirect(url_for('listings'))

    return render_template('create_listing.html', form=form)