import click
from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from sqlalchemy import orm
from app import app

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///hwr_share.sqlite'

db = SQLAlchemy()
db.init_app(app)


class User(UserMixin, db.Model):
    user_id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String, nullable=False)
    last_name = db.Column(db.String, nullable=False)
    email = db.Column(db.String, unique=True, nullable=False)
    password_hash = db.Column(db.String, nullable=False)
    def get_id(self):
        return str(self.user_id)
    listings = db.relationship('Listing', back_populates='user')
    favorites = db.relationship('Listing', secondary='favorite', back_populates='favorited_by')
    conversations = db.relationship('Conversation', back_populates='interested_user')
    messages = db.relationship('Message', back_populates='sender')


class Category(db.Model):
    category_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)

    listings = db.relationship('Listing', back_populates='category')


class ListingStatus(db.Model):
    status_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, unique=True, nullable=False)

    listings = db.relationship('Listing', back_populates='status')


class Listing(db.Model):
    listing_id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.user_id'), nullable=False)
    category_id = db.Column(db.Integer, db.ForeignKey('category.category_id'), nullable=False)
    title = db.Column(db.String, nullable=False)
    description = db.Column(db.Text, nullable=False)
    listing_type = db.Column(db.String, nullable=False)
    desired_item = db.Column(db.String)
    status_id = db.Column(db.Integer, db.ForeignKey('listing_status.status_id'), nullable=False)
    condition = db.Column(db.String)
    campus = db.Column(db.String)

    user = db.relationship('User', back_populates='listings')
    category = db.relationship('Category', back_populates='listings')
    status = db.relationship('ListingStatus', back_populates='listings')
    favorited_by = db.relationship('User', secondary='favorite', back_populates='favorites')
    images = db.relationship('ListingImage', back_populates='listing')
    conversations = db.relationship('Conversation', back_populates='listing')


favorite = db.Table(
    'favorite',
    db.Column('user_id', db.Integer, db.ForeignKey('user.user_id'), primary_key=True),
    db.Column('listing_id', db.Integer, db.ForeignKey('listing.listing_id'), primary_key=True)
)


class ListingImage(db.Model):
    image_id = db.Column(db.Integer, primary_key=True)
    listing_id = db.Column(db.Integer, db.ForeignKey('listing.listing_id'), nullable=False)
    image_url = db.Column(db.String, nullable=False)

    listing = db.relationship('Listing', back_populates='images')


class Conversation(db.Model):
    conversation_id = db.Column(db.Integer, primary_key=True)
    listing_id = db.Column(db.Integer, db.ForeignKey('listing.listing_id'), nullable=False)
    interested_user_id = db.Column(db.Integer, db.ForeignKey('user.user_id'), nullable=False)
    request_status = db.Column(db.String, default='pending', nullable=False)

    listing = db.relationship('Listing', back_populates='conversations')
    interested_user = db.relationship('User', back_populates='conversations')
    messages = db.relationship('Message', back_populates='conversation')


class Message(db.Model):
    message_id = db.Column(db.Integer, primary_key=True)
    conversation_id = db.Column(db.Integer, db.ForeignKey('conversation.conversation_id'), nullable=False)
    sender_id = db.Column(db.Integer, db.ForeignKey('user.user_id'), nullable=False)
    content = db.Column(db.Text, nullable=False)
    sent_at = db.Column(db.DateTime, nullable=False)
    read_at = db.Column(db.DateTime)

    conversation = db.relationship('Conversation', back_populates='messages')
    sender = db.relationship('User', back_populates='messages')


with app.app_context():
    db.create_all()

    for name in ['available', 'reserved', 'completed', 'deleted']:
        status = db.session.execute(
            db.select(ListingStatus).filter_by(name=name)
        ).scalar_one_or_none()

        if status is None:
            db.session.add(ListingStatus(name=name))

    db.session.commit()