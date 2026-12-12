from datetime import datetime, timezone

from flask import Blueprint, abort, redirect, render_template, url_for
from flask_login import current_user, login_required
from flask_wtf import FlaskForm
from sqlalchemy import exists, insert, literal, or_, select
from wtforms import SubmitField, TextAreaField
from wtforms.validators import InputRequired, Length

from db import db, Listing, Conversation, Message


# Ein Blueprint bündelt die Seiten für deinen Aufgabenbereich.
chat_feature = Blueprint("chat_feature", __name__)


class StartChatForm(FlaskForm):
    submit = SubmitField("Nachricht senden")


class MessageForm(FlaskForm):
    content = TextAreaField(
        "Deine Nachricht",
        filters=[lambda value: value.strip() if value else ""],
        validators=[
            InputRequired(message="Bitte schreibe eine Nachricht."),
            Length(
                min=1,
                max=2000,
                message="Bitte gib 1 bis 2000 Zeichen ein.",
            ),
        ],
    )
    submit = SubmitField("Senden")


CONDITIONS = {
    "like_new": "Wie neu",
    "very_good": "Sehr gut",
    "good": "Gut",
    "acceptable": "Akzeptabel",
}

CAMPUSES = {
    "schoeneberg": "Campus Schöneberg",
    "lichtenberg": "Campus Lichtenberg",
}


def own_conversations():
    """Nur Unterhaltungen der angemeldeten Person abrufen."""
    query = (
        select(Conversation)
        .join(Listing)
        .where(
            or_(
                Conversation.interested_user_id == current_user.user_id,
                Listing.user_id == current_user.user_id,
            )
        )
        .order_by(Conversation.conversation_id.desc())
    )

    return db.session.execute(query).scalars().all()


def participant_conversation(conversation_id):
    """Prüfen, ob die angemeldete Person diesen Chat öffnen darf."""
    conversation = db.get_or_404(Conversation, conversation_id)

    participants = (
        conversation.interested_user_id,
        conversation.listing.user_id,
    )

    if current_user.user_id not in participants:
        abort(403)

    return conversation


def render_detail(listing, form):
    return render_template(
        "chat_feature/detail.html",
        listing=listing,
        form=form,
        conditions=CONDITIONS,
        campuses=CAMPUSES,
    )


@chat_feature.get("/listings/<int:listing_id>/")
def listing_detail(listing_id):
    listing = db.get_or_404(Listing, listing_id)

    if listing.status == "deleted":
        abort(404)

    return render_detail(listing, StartChatForm())


@chat_feature.post("/listings/<int:listing_id>/conversation/")
@login_required
def start_conversation(listing_id):
    listing = db.get_or_404(Listing, listing_id)

    if listing.status == "deleted":
        abort(404)

    # Niemand soll eine Unterhaltung mit sich selbst starten.
    if listing.user_id == current_user.user_id:
        abort(403)

    if listing.status != "available":
        abort(
            409,
            description="Zu diesem Angebot kann kein neuer Chat gestartet werden.",
        )

    form = StartChatForm()

    if not form.validate_on_submit():
        return render_detail(listing, form), 400

    matching = select(Conversation.conversation_id).where(
        Conversation.listing_id == listing_id,
        Conversation.interested_user_id == current_user.user_id,
    )

    # Nur dann anlegen, wenn noch keine passende Unterhaltung existiert.
    # Diese einzelne SQL-Anweisung schützt bei SQLite auch vor
    # doppeltem Anlegen durch gleichzeitiges Klicken.
    values = select(
        literal(listing_id),
        literal(current_user.user_id),
        literal("pending"),
    ).where(~exists(matching))

    try:
        db.session.execute(
            insert(Conversation).from_select(
                ["listing_id", "interested_user_id", "request_status"],
                values,
            )
        )

        query = (
            select(Conversation)
            .where(
                Conversation.listing_id == listing_id,
                Conversation.interested_user_id == current_user.user_id,
            )
            .order_by(Conversation.conversation_id)
        )

        conversation = db.session.execute(query).scalars().first()
        conversation_id = conversation.conversation_id

        db.session.commit()

    except Exception:
        db.session.rollback()
        raise

    return redirect(
        url_for(
            "chat_feature.conversation",
            conversation_id=conversation_id,
        )
    )


@chat_feature.get("/chat/")
@login_required
def inbox():
    conversations = own_conversations()

    if conversations:
        return redirect(
            url_for(
                "chat_feature.conversation",
                conversation_id=conversations[0].conversation_id,
            )
        )

    return render_template(
        "chat_feature/chat.html",
        conversations=[],
        active=None,
        messages=[],
        form=None,
    )


@chat_feature.route(
    "/chat/<int:conversation_id>/",
    methods=["GET", "POST"],
)
@login_required
def conversation(conversation_id):
    active = participant_conversation(conversation_id)
    form = MessageForm()

    if form.validate_on_submit():
        # Gelöschte Angebote behalten ihren Verlauf.
        # Neue Nachrichten sind dort nicht mehr erlaubt.
        if active.listing.status == "deleted":
            abort(
                409,
                description="Dieses Angebot wurde gelöscht. Der Chat ist geschlossen.",
            )

        message = Message(
            conversation_id=active.conversation_id,
            sender_id=current_user.user_id,
            content=form.content.data,
            sent_at=datetime.now(timezone.utc).replace(tzinfo=None),
        )

        db.session.add(message)
        db.session.commit()

        # Weiterleitung verhindert erneutes Senden beim Neuladen.
        return redirect(
            url_for(
                "chat_feature.conversation",
                conversation_id=active.conversation_id,
            )
        )

    query = (
        select(Message)
        .where(Message.conversation_id == active.conversation_id)
        .order_by(Message.sent_at, Message.message_id)
    )

    messages = db.session.execute(query).scalars().all()

    return render_template(
        "chat_feature/chat.html",
        conversations=own_conversations(),
        active=active,
        messages=messages,
        form=form,
    )