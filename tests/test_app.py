import json

from app import create_app


def test_items_endpoint():
    # create the app with default container
    app = create_app()
    client = app.test_client()

    rv = client.get('/items')
    assert rv.status_code == 200
    data = rv.get_json()
    assert 'items' in data
    assert isinstance(data['items'], list)
    # ensure the DataService returned the expected sample items
    assert 'apple' in data['items']
