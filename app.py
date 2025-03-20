from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///airdrop_tracker.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class Airdrop(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    accounts_used = db.Column(db.Integer, nullable=False)
    date_joined = db.Column(db.Date, default=datetime.utcnow)
    claim_status = db.Column(db.String(20), nullable=False)
    estimated_rewards = db.Column(db.String(50), nullable=True)

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    airdrops = Airdrop.query.all()
    return render_template('index.html', airdrops=airdrops)

@app.route('/add', methods=['POST'])
def add_airdrop():
    name = request.form['name']
    accounts_used = request.form['accounts_used']
    claim_status = request.form['claim_status']
    estimated_rewards = request.form['estimated_rewards']

    new_airdrop = Airdrop(name=name, accounts_used=accounts_used,
                          claim_status=claim_status, estimated_rewards=estimated_rewards)
    db.session.add(new_airdrop)
    db.session.commit()

    return redirect('/')

@app.route('/delete/<int:id>')
def delete_airdrop(id):
    airdrop = Airdrop.query.get(id)
    if airdrop:
        db.session.delete(airdrop)
        db.session.commit()
    return redirect('/')

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 10000))  # Use PORT from environment, default to 10000
    app.run(host='0.0.0.0', port=port, debug=True)
