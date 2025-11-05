def test_home_route(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b'Welcome to the Shopping Website' in response.data

def test_products_route(client):
    response = client.get('/products')
    assert response.status_code == 200
    assert b'Available Products' in response.data

def test_cart_route(client):
    response = client.get('/cart')
    assert response.status_code == 200
    assert b'Your Shopping Cart' in response.data

def test_checkout_route(client):
    response = client.get('/checkout')
    assert response.status_code == 200
    assert b'Checkout' in response.data