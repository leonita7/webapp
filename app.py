
from flask import Flask, render_template, request
from sqlalchemy import or_

app = Flask(__name__)

from db import db, Listing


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
@app.route('/chat/')
def chat():
    return render_template('chat.html')