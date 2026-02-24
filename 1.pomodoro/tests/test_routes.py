import pytest
from flask import Flask
from routes import bp

@pytest.fixture
def app():
    app = Flask(__name__, template_folder='../templates', static_folder='../static')
    app.register_blueprint(bp)
    app.config['TESTING'] = True
    return app

@pytest.fixture
def client(app):
    return app.test_client()

def test_index_route(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b'ポモドーロタイマー' in response.data
