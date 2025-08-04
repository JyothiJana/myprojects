import pytest
from app.main import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_health_check(client):
    response = client.get('/')
    assert response.status_code == 200
    data = response.get_json()
    assert data['status'] == 'healthy'
    assert data['service'] == 'URL Shortener API'

def test_shorten_and_redirect_and_stats(client):
    # Test URL shortening
    response = client.post('/api/shorten', json={"url": "http://example.com"})
    assert response.status_code == 201
    data = response.get_json()
    short_code = data['short_code']
    assert len(short_code) == 6
    assert "short_url" in data

    # Test redirect (should 302 redirect)
    response = client.get(f'/{short_code}', follow_redirects=False)
    assert response.status_code == 302
    assert response.headers['Location'] == "http://example.com"

    # Test stats endpoint
    response = client.get(f'/api/stats/{short_code}')
    assert response.status_code == 200
    stats = response.get_json()
    assert stats['url'] == "http://example.com"
    assert stats['clicks'] == 1  # Redirect increments clicks
    assert 'created_at' in stats

def test_invalid_url(client):
    response = client.post('/api/shorten', json={"url": "invalidurl"})
    assert response.status_code == 400
    data = response.get_json()
    assert "error" in data

def test_not_found(client):
    response = client.get('/api/stats/notexist')
    assert response.status_code == 404

def test_missing_scheme(client):
    # URL without http/https should be rejected
    response = client.post('/api/shorten', json={"url": "www.example.com"})
    assert response.status_code == 400
    data = response.get_json()
    assert "error" in data

def test_empty_url(client):
    # Empty URL should be rejected
    response = client.post('/api/shorten', json={"url": ""})
    assert response.status_code == 400
