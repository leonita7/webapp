from app import app
from db import db, User, Category, ListingStatus, Listing
from db import ListingImage, Conversation, Message

# Melike: Beispielbenutzer
def create_users():
    pass

# Alina: Kategorien
def create_categories():
    categories = ['Taschenrechner', 'Bücher']

    for name in categories:
        category = db.session.execute(
            db.select(Category).filter_by(name=name)
        ).scalar_one_or_none()

        if category is None:
            db.session.add(Category(name=name))

    db.session.commit()

# Nita: Beispielangebote
def create_listings():
    pass

# Nita: Merkliste
def create_favorites():
    pass

# Beyza: Beispielkonversationen
def create_conversations():
    pass

# Beyza: Beispielnachrichten
def create_messages():
    pass