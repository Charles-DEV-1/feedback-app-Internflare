from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
app = Flask(__name__)
CORS(app)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///internflare.db'
db = SQLAlchemy(app)

class Feedback(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.String(200), nullable=False)

@app.route('/feedback', methods=['POST'])
def feedback():
    data = request.get_json()
    new_feedback = Feedback(content=data['content'])
    db.session.add(new_feedback)
    db.session.commit()
    return jsonify({'status': 'success', 'data': data}), 201


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)


