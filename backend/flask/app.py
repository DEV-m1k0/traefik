from config import app
from models import User, db

from flask import jsonify
from flask_cors import CORS

CORS(app)


@app.route('/api/flask/users', methods=['GET'])
def get_users():
    users = User.query.all()
    return jsonify([{'id': u.id, 'username': u.username, 'email': u.email} for u in users])


@app.route('/api/flask/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'ok'})


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        if not User.query.first():
            user1 = User(username='alice', email="alice@alice.com")
            db.session.add(user1)
            db.session.commit()
    app.run(host="0.0.0.0", port=5000)