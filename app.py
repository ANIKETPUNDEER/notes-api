from flask import Flask, request, jsonify, send_from_directory
import mysql.connector
import os


app = Flask(__name__)


def get_db():
    return mysql.connector.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER', 'root'),
        password=os.environ.get('DB_PASSWORD', ''),
        database=os.environ.get('DB_NAME', 'notesdb')
    )


@app.route('/notes', methods=['POST'])
def create_note():
    data = request.json
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO notes (title, content) VALUES (%s, %s)",
        (data['title'], data['content'])
    )
    db.commit()
    note_id = cursor.lastrowid
    cursor.close()
    db.close()
    return jsonify({
        'id': note_id,
        'title': data['title'],
        'content': data['content']
    }), 201


@app.route('/notes', methods=['GET'])
def get_notes():
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM notes")
    notes = cursor.fetchall()
    cursor.close()
    db.close()
    return jsonify(notes), 200


@app.route('/notes/<int:note_id>', methods=['GET'])
def get_note(note_id):
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM notes WHERE id = %s", (note_id,))
    note = cursor.fetchone()
    cursor.close()
    db.close()
    if not note:
        return jsonify({'error': 'Note not found'}), 404
    return jsonify(note), 200


@app.route('/notes/<int:note_id>', methods=['PUT'])
def update_note(note_id):
    data = request.json
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "UPDATE notes SET title = %s, content = %s WHERE id = %s",
        (data['title'], data['content'], note_id)
    )
    db.commit()
    cursor.close()
    db.close()
    return jsonify(
        {'id': note_id, 'title': data['title'], 'content': data['content']}), 200


@app.route('/notes/<int:note_id>', methods=['DELETE'])
def delete_note(note_id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM notes WHERE id = %s", (note_id,))
    db.commit()
    cursor.close()
    db.close()
    return jsonify({'message': 'Deleted successfully'}), 200


@app.route('/')
def index():
    return send_from_directory('static', 'index.html')


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
    