from reservation_app import build_app, db
from reservation_app.models import Category, Unit
app = build_app()
with app.app_context():
    db.session.query(Unit).delete()
    db.session.query(Category).delete()
    c1 = Category(title='single', beds=1, rate=35.0)
    c2 = Category(title='double', beds=2, rate=60.0)
    c3 = Category(title='deluxe', beds=3, rate=140.0)
    db.session.add_all([c1,c2,c3]); db.session.commit()
    for i in range(1,5):
        db.session.add(Unit(code=f'SG{i}', category_id=c1.id))
    for i in range(5,11):
        db.session.add(Unit(code=f'DB{i}', category_id=c2.id))
    for i in range(11,14):
        db.session.add(Unit(code=f'DX{i}', category_id=c3.id))
    db.session.commit()
    print('oasis DB seeded')
