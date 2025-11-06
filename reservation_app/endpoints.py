from flask import Blueprint, request, jsonify
from .models import Category, Unit, Reservation, Transaction
from . import db
from datetime import datetime
from flask_login import login_required, current_user

api_bp = Blueprint('api', __name__)

def is_unit_free(unit_id, sdate, fdate):
    conflicts = Reservation.query.filter(
        Reservation.unit_id==unit_id,
        Reservation.state!='cancelled',
        Reservation.start < fdate,
        Reservation.finish > sdate
    ).count()
    return conflicts == 0

@api_bp.route('/find', methods=['GET'])
def find_units():
    s = request.args.get('start')
    f = request.args.get('finish')
    cat = request.args.get('category')
    if not s or not f:
        return jsonify({'error':'start and finish required'}), 400
    sd = datetime.fromisoformat(s).date()
    fd = datetime.fromisoformat(f).date()
    q = Unit.query
    if cat:
        c = Category.query.filter_by(title=cat).first()
        if not c:
            return jsonify([])
        q = q.filter_by(category_id=c.id)
    results = []
    for u in q.all():
        if is_unit_free(u.id, sd, fd):
            results.append({'id':u.id,'code':u.code,'category':u.category.title,'rate':u.category.rate})
    return jsonify(results)

@api_bp.route('/book', methods=['POST'])
@login_required
def book_unit():
    data = request.json
    unit_id = data['unit_id']
    sd = datetime.fromisoformat(data['start']).date()
    fd = datetime.fromisoformat(data['finish']).date()
    if not is_unit_free(unit_id, sd, fd):
        return jsonify({'error':'not available'}), 400
    r = Reservation(guest_id=current_user.id, unit_id=unit_id, start=sd, finish=fd, state='booked')
    db.session.add(r); db.session.commit()
    return jsonify({'message':'booked','reservation_id':r.id})

@api_bp.route('/checkout', methods=['POST'])
@login_required
def checkout():
    data = request.json
    res_id = data['reservation_id']
    chan = data.get('channel','card_sim')
    res = Reservation.query.get(res_id)
    if not res or res.guest_id != current_user.id:
        return jsonify({'error':'reservation not found'}), 404
    t = Transaction(reservation_id=res_id, total=150.0, channel=chan, status='success')
    res.state = 'paid'
    db.session.add(t); db.session.commit()
    return jsonify({'message':'payment done','transaction_id':t.id})
