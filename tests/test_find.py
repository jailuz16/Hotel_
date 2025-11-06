import pytest
from reservation_app import build_app, db
from reservation_app.models import Category, Unit

@pytest.fixture
def client():
    app = build_app()
    app.config['TESTING'] = True
    with app.test_client() as client:
        with app.app_context():
            db.drop_all(); db.create_all()
            c = Category(title='single', beds=1, rate=30.0)
            db.session.add(c); db.session.commit()
            db.session.add(Unit(code='SG1', category_id=c.id))
            db.session.commit()
        yield client

def test_find_single(client):
    rv = client.get('/find?start=2025-11-12&finish=2025-11-14&category=single')
    assert rv.status_code == 200
    data = rv.get_json()
    assert isinstance(data, list)
    assert len(data) == 1
