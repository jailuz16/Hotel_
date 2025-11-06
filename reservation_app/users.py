from flask import Blueprint, request, jsonify
from .models import Guest
from . import db
from flask_login import login_user, logout_user, login_required, current_user

user_bp = Blueprint('users', __name__, url_prefix='/user')

@user_bp.route('/signup', methods=['POST'])
def signup():
    data = request.json
    if Guest.query.filter_by(username=data['username']).first():
        return jsonify({'error':'username taken'}), 400
    g = Guest(username=data['username'], pwd=data['password'])
    db.session.add(g); db.session.commit()
    return jsonify({'message':'guest created','id':g.id})

@user_bp.route('/signin', methods=['POST'])
def signin():
    data = request.json
    g = Guest.query.filter_by(username=data['username'], pwd=data['password']).first()
    if not g:
        return jsonify({'error':'invalid'}), 401
    login_user(g)
    return jsonify({'message':'signed in','id':g.id})

@user_bp.route('/signout', methods=['POST'])
@login_required
def signout():
    logout_user()
    return jsonify({'message':'signed out'})
