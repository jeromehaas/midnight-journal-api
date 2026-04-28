# IMPORT
from datetime import datetime, timezone
from flask import Blueprint, jsonify, request
from app.extensions import db
from app.models import DiaryEntry
from app.utils.formatters.date_formatter import format_date_to_iso, format_date_to_label
from app.middlewares.require_auth_token import require_auth_token
from app.utils.crypto.encryption import encrypt_value, decrypt_value

# CREATE BLUEPRINT
diary_entries_bp = Blueprint("diary_entries", __name__)

# FUNCTION: SERIALIZE DIARY ENTRY
def serialize_diary_entry(entry):

    # RETURN
    return {
        "id": entry.id,
        "title": decrypt_value(entry.title),
        "text": decrypt_value(entry.text),
        "creationDate": format_date_to_iso(entry.creation_date),
        "creationDateLabel": entry.creation_date_label,
    }


# FUNCTION: SERIALIZE DIARY ENTRIES
def serialize_diary_entries(entries):

    # SETUP SERIALIZED ENTRIES
    serialized_entries = []

    # APPEND ENTRIES IN LIST
    for entry in entries:
        serialized_entries.append(serialize_diary_entry(entry))

    # RETURN
    return serialized_entries


# ROUTE: GET DIARY ENTRIES
@diary_entries_bp.route("/diary-entries", methods=["GET"])
@require_auth_token
def list_diary_entries():

    # EXECUTE QUERY
    entries = db.session.execute(
        db.select(DiaryEntry).order_by(DiaryEntry.creation_date.desc())
    ).scalars()

    # RETURN
    return jsonify(serialize_diary_entries(entries))


# ROUTE: GET FIRST DIARY ENTRY
@diary_entries_bp.route("/diary-entries/first", methods=["GET"])
def get_first_diary_entry():

    # EXECUTE QUERY
    entry = db.session.execute(
        db.select(DiaryEntry).order_by(DiaryEntry.creation_date.desc())
    ).scalars().first()

    # CHECK IF ENTRY IS AVAILABLE
    if entry is None:
        return jsonify({
            "error": "No diary entries found."
        }), 404

    # RETURN
    return jsonify(serialize_diary_entry(entry))

# ROUTE: GET DIARY ENTRY
@diary_entries_bp.route("/diary-entries/<int:diary_entry_id>", methods=["GET"])
def get_diary_entry_by_id(diary_entry_id):

    # GET DIARY ENTRY
    entry = db.session.get(DiaryEntry, diary_entry_id)

    # CHECK IF ENTRY IS AVAILABLE
    if entry is None:
        return jsonify({"error": "Diary entry not found."}), 404

    # SEND RESPONSE
    return jsonify(serialize_diary_entry(entry))

# ROUTE: CREATE DIARY ENTRY
@diary_entries_bp.route("/diary-entries", methods=["POST"])
def create_diary_entry():

    # GET BODY
    data = request.get_json(silent=True) or {}

    # STRIP TITLE AND TEXT
    title = (data.get("title") or "").strip()
    text = (data.get("text") or "").strip()

    # MAKE TITLE EMPTY STRING IF NOT AVAILABLE
    if not title:
        title = ""

    # MAKE TEXT EMPTY STRING IF NOT AVAILABLE
    if not text:
       text = ""

    # GET CURRENT TIME
    current_time = datetime.now(timezone.utc)

    # DEFINE DIARY ENTRY
    diary_entry = DiaryEntry(
        title=encrypt_value(title),
        text=encrypt_value(text),
        creation_date=current_time,
        creation_date_label=format_date_to_label(current_time),
    )

    # EXECUTE DB QUERY
    db.session.add(diary_entry)
    db.session.commit()

    # SEND RESPONSE
    return jsonify(
        serialize_diary_entry(diary_entry)
    ), 201

# ROUTE: UPDATE DIARY ENTRY
@diary_entries_bp.route("/diary-entries/<int:diary_entry_id>", methods=["PUT"])
def update_diary_entry(diary_entry_id):

    # GET DIARY ENTRY
    diary_entry = db.session.get(DiaryEntry, diary_entry_id)

    # CHECK IF DIARY ENTRY IS AVAILABLE
    if diary_entry is None:
        return jsonify({"error": "Diary entry not found."}), 404

    # GET DATA OF DIARY ENTRY
    data = request.get_json(silent=True) or {}

    # GET TITLE AND TEXT
    title = data.get("title")
    text = data.get("text")

    # UPDATE TITLE
    if title is not None:

        # STRIP TITLE
        title = title.strip()

        # CREATE DEFAULT TITLE
        if not title:
            title = "Unnamed Entry"

        # ENCRYPT AND UPDATE TITLE
        diary_entry.title = encrypt_value(title)

    # UPDATE TEXT
    if text is not None:

        # STRIP TEXT
        text = text.strip()

        # ENCRYPT AND UPDATE TEXT
        diary_entry.text = encrypt_value(text)

    # EXECUTE DB QUERY
    db.session.commit()
    db.session.refresh(diary_entry)

    # SEND RESPONSE
    return jsonify(
        serialize_diary_entry(diary_entry)
    ), 200


# ROUTE: DELETE DIARY ENTRY
@diary_entries_bp.route("/diary-entries/<int:diary_entry_id>", methods=["DELETE"])
def delete_diary_entry(diary_entry_id):

    # GET DIARY ENTY
    diary_entry = db.session.get(DiaryEntry, diary_entry_id)

    # CHECK FOR DIARY ENTRY
    if diary_entry is None:
        return jsonify({"error": "Diary entry not found."}), 404

    # EXECUTE DB QUERY
    db.session.delete(diary_entry)
    db.session.commit()

    # SEND RESPONSE
    return jsonify({
        "message": "Diary entry deleted successfully.",
        "id": diary_entry_id,
    })
