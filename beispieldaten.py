from app import app
from db import db, User, Category, ListingStatus, Listing
from db import ListingImage, Conversation, Message
from werkzeug.security import generate_password_hash
# Melike: Beispielbenutzer
def create_users():
        users = [
        {
            "first_name": "Lena",
            "last_name": "Müller",
            "email": "lena.mueller@stud.hwr-berlin.de",
            "password": "HWRtest2026!"
        },
        {
            "first_name": "Tom",
            "last_name": "Becker",
            "email": "tom.becker@stud.hwr-berlin.de",
            "password": "HWRtest2026!"
        },
        {
            "first_name": "Aylin",
            "last_name": "Yilmaz",
            "email": "aylin.yilmaz@stud.hwr-berlin.de",
            "password": "HWRtest2026!"
        }
    ]

        for user_data in users:
            existing_user = db.session.execute(
            db.select(User).filter_by(email=user_data["email"])
        ).scalar_one_or_none()

            if existing_user is None:
                db.session.add(User(
                    first_name=user_data["first_name"],
                    last_name=user_data["last_name"],
                    email=user_data["email"],
                    password_hash=generate_password_hash(user_data["password"])
                ))

        db.session.commit()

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