from flask import Blueprint, render_template, request, flash, jsonify
from .models import Note
from . import db
from flask_login import login_required, current_user
import json
views = Blueprint('views', __name__)
@views.route('/' , methods=['GET', 'POST'])
@login_required
def home():
    if request.method == 'POST':
        note = request.form.get('note')
        if len(note) < 1:
            flash('Note is too short!', category='error')
        else:
            new_note = Note(data=note, user_id=current_user.id)
            db.session.add(new_note)
            db.session.commit()
            flash('Note added!', category='success')
    return render_template("home.html", user=current_user)

@views.route('/delete-note', methods=['POST'])
@login_required
def delete_note():
    payload = request.get_json(silent=True) or {}
    note_id = payload.get('noteId')
    if not note_id:
        return jsonify({'error': 'Missing noteId'}), 400

    note = Note.query.filter_by(id=note_id, user_id=current_user.id).first()
    if not note:
        return jsonify({'error': 'Note not found'}), 404

    db.session.delete(note)
    db.session.commit()
    return jsonify({'success': True})