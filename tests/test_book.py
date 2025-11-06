import pytest
from reservation_app import build_app, db
from reservation_app.models import Guest, Category, Unit

@pytest.fixture
def client():
    app = build_app()
    app.config['TESTING'] = True
    with app.test_client() as client:
        with app.app_context():
            db.drop_all(); db.create_all()
            g = Guest(username='x', pwd='p')
            db.session.add(g); db.session.commit()
            c = Category(title='single', beds=1, rate=30.0); db.session.add(c); db.session.commit()
            u = Unit(code='SG1', category_id=c.id); db.session.add(u); db.session.commit()
        yield client

def signin(client):
    client.post('/user/signup', json={'username':'test','password':'pw'})
    client.post('/user/signin', json={'username':'test','password':'pw'})

def test_book_conflict(client):
    signin(client)
    rv1 = client.post('/book', json={'unit_id':1,'start':'2025-11-20','finish':'2025-11-22'})
    assert rv1.status_code == 200
    rv2 = client.post('/book', json={'unit_id':1,'start':'2025-11-21','finish':'2025-11-23'})
    assert rv2.status_code == 400
