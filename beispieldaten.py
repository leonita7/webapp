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
    listings = [
        {
            "email": "lena.mueller@stud.hwr-berlin.de",
            "category": "Bücher",
            "title": "Mathematik-Lehrbuch",
            "description": "Lehrbuch in gutem Zustand.",
            "listing_type": "exchange",
            "desired_item": "Statistik-Lehrbuch",
            "condition": "good",
            "campus": "schoeneberg",
            "status": "available",
            "image": "images/mathematikbuch.png"
        },
        {
            "email": "tom.becker@stud.hwr-berlin.de",
            "category": "Bücher",
            "title": "BWL-Bücherpaket",
            "description": "Mehrere gut erhaltene Bücher für das BWL-Studium.",
            "listing_type": "giveaway",
            "desired_item": None,
            "condition": "very_good",
            "campus": "lichtenberg",
            "status": "available",
            "image": "images/buecherpaket.png"
        },
        {
            "email": "aylin.yilmaz@stud.hwr-berlin.de",
            "category": "Taschenrechner",
            "title": "CASIO FX-87 DE Taschenrechner",
            "description": "Gut erhaltener Taschenrechner für das Studium.",
            "listing_type": "exchange",
            "desired_item": "Mathematik-Lehrbuch",
            "condition": "good",
            "campus": "lichtenberg",
            "status": "reserved",
            "image": "images/taschenrechner.png"
        },
        {
            "email": "lena.mueller@stud.hwr-berlin.de",
            "category": "Bücher",
            "title": "Rechtsbuch",
            "description": "Nur einmal benutzt.",
            "listing_type": "giveaway",
            "desired_item": None,
            "condition": "like_new",
            "campus": "schoeneberg",
            "status": "available",
            "image": None
        },
        {
            "email": "tom.becker@stud.hwr-berlin.de",
            "category": "Bücher",
            "title": "Statistik-Lehrbuch",
            "description": "Lehrbuch mit Übungen zur Statistik.",
            "listing_type": "giveaway",
            "desired_item": None,
            "condition": "acceptable",
            "campus": "schoeneberg",
            "status": "completed",
            "image": None
        }
    ]

    for data in listings:
        user = db.session.execute(
            db.select(User).filter_by(email=data["email"])
        ).scalar_one()

        category = db.session.execute(
            db.select(Category).filter_by(name=data["category"])
        ).scalar_one()

        status = db.session.execute(
            db.select(ListingStatus).filter_by(name=data["status"])
        ).scalar_one()

        existing_listing = db.session.execute(
            db.select(Listing).filter_by(
                user_id=user.user_id,
                title=data["title"]
            )
        ).scalar_one_or_none()

        if existing_listing is None:
            listing = Listing(
                user_id=user.user_id,
                category_id=category.category_id,
                title=data["title"],
                description=data["description"],
                listing_type=data["listing_type"],
                desired_item=data["desired_item"],
                condition=data["condition"],
                campus=data["campus"],
                status_id=status.status_id
            )

            db.session.add(listing)

            if data["image"] is not None:
                listing.images.append(
                    ListingImage(image_url=data["image"])
                )

    db.session.commit()

# Nita: Merkliste
def create_favorites():
    favorites = [
        (
            "lena.mueller@stud.hwr-berlin.de",
            "tom.becker@stud.hwr-berlin.de",
            "BWL-Bücherpaket"
        ),
        (
            "lena.mueller@stud.hwr-berlin.de",
            "aylin.yilmaz@stud.hwr-berlin.de",
            "CASIO FX-87 DE Taschenrechner"
        ),
        (
            "tom.becker@stud.hwr-berlin.de",
            "lena.mueller@stud.hwr-berlin.de",
            "Mathematik-Lehrbuch"
        ),
        (
            "aylin.yilmaz@stud.hwr-berlin.de",
            "lena.mueller@stud.hwr-berlin.de",
            "Rechtsbuch"
        )
    ]

    for user_email, owner_email, title in favorites:
        user = db.session.execute(
            db.select(User).filter_by(email=user_email)
        ).scalar_one()

        owner = db.session.execute(
            db.select(User).filter_by(email=owner_email)
        ).scalar_one()

        listing = db.session.execute(
            db.select(Listing).filter_by(
                user_id=owner.user_id,
                title=title
            )
        ).scalar_one()

        if listing.user_id != user.user_id:
            if listing.status.name in ['available', 'reserved']:
                if listing not in user.favorites:
                    user.favorites.append(listing)

    db.session.commit()

# Beyza: Beispielkonversationen
def create_conversations():
    lena = db.session.execute(
        db.select(User).filter_by(
            email="lena.mueller@stud.hwr-berlin.de"
        )
    ).scalar_one()

    tom = db.session.execute(
        db.select(User).filter_by(
            email="tom.becker@stud.hwr-berlin.de"
        )
    ).scalar_one()

    listing = db.session.execute(
        db.select(Listing).filter_by(
            user_id=lena.user_id,
            title="Mathematik-Lehrbuch"
        )
    ).scalar_one()

    conversation = db.session.execute(
        db.select(Conversation).filter_by(
            listing_id=listing.listing_id,
            interested_user_id=tom.user_id
        ).order_by(Conversation.conversation_id)
    ).scalars().first()

    if conversation is None:
        db.session.add(Conversation(
            listing_id=listing.listing_id,
            interested_user_id=tom.user_id,
            request_status="pending"
        ))

    db.session.commit()


# Beyza: Beispielnachrichten
def create_messages():
    from datetime import datetime

    lena = db.session.execute(
        db.select(User).filter_by(
            email="lena.mueller@stud.hwr-berlin.de"
        )
    ).scalar_one()

    tom = db.session.execute(
        db.select(User).filter_by(
            email="tom.becker@stud.hwr-berlin.de"
        )
    ).scalar_one()

    listing = db.session.execute(
        db.select(Listing).filter_by(
            user_id=lena.user_id,
            title="Mathematik-Lehrbuch"
        )
    ).scalar_one()

    conversation = db.session.execute(
        db.select(Conversation).filter_by(
            listing_id=listing.listing_id,
            interested_user_id=tom.user_id
        ).order_by(Conversation.conversation_id)
    ).scalars().first()

    if conversation is None:
        raise ValueError(
            "Bitte zuerst create_conversations() ausführen."
        )

    messages = [
        {
            "sender": tom,
            "content": (
                "Hallo Lena, ist dein Mathematik-Lehrbuch noch zum Tauschen verfügbar?"
            ),
            "sent_at": datetime(2026, 12, 14, 10, 0)
        },
        {
            "sender": lena,
            "content": (
                "Hallo Tom, ja! Ich suche ein Statistik-Lehrbuch. "
                "Hast du eins zum Tauschen da?"
            ),
            "sent_at": datetime(2026, 12, 14, 10, 5)
        }
    ]

    for data in messages:
        existing_message = db.session.execute(
            db.select(Message).filter_by(
                conversation_id=conversation.conversation_id,
                sender_id=data["sender"].user_id,
                content=data["content"],
                sent_at=data["sent_at"]
            )
        ).scalars().first()

        if existing_message is None:
            db.session.add(Message(
                conversation_id=conversation.conversation_id,
                sender_id=data["sender"].user_id,
                content=data["content"],
                sent_at=data["sent_at"]
            ))

    db.session.commit()

if __name__ == "__main__":
    with app.app_context():
        create_users()
        create_categories()
        create_listings()
        create_favorites()
        create_conversations()
        create_messages()

