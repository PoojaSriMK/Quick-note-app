from flask import Flask, render_template, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///notes.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Note(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.Text, nullable=False)
    date = db.Column(db.DateTime, default=datetime.utcnow)

@app.route('/')
def home():
    notes = Note.query.order_by(Note.date.desc()).all()
    return render_template('index.html', notes=notes)

@app.route('/save', methods=['POST'])
def save_note():
    data = request.get_json()
    new_note = Note(content=data['note'])
    db.session.add(new_note)
    db.session.commit()
    return jsonify({"status": "success"})

@app.route('/get_notes')
def get_notes():
    notes = Note.query.order_by(Note.date.desc()).all()
    return jsonify([{"id": n.id, "content": n.content, "date": n.date.strftime("%d-%m-%Y")} for n in notes])

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
