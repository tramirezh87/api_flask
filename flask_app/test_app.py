import pytest
from unittest.mock import patch, MagicMock
from flask_app.app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

# --- Pruebas de categoría de producto ---

@patch('flask_app.app.get_db_connection')
def test_create_product_category(mock_get_db_connection, client):
    mock_conn = MagicMock()
    mock_cursor = MagicMock()
    mock_get_db_connection.return_value = mock_conn
    mock_conn.cursor.return_value = mock_cursor
    mock_cursor.lastrowid = 1

    response = client.post('/product_category', json={'name': 'Electrónica'})
    assert response.status_code == 201
    assert response.get_json() == {'id': 1, 'name': 'Electrónica'}

@patch('flask_app.app.get_db_connection')
def test_get_product_categories(mock_get_db_connection, client):
    mock_conn = MagicMock()
    mock_cursor = MagicMock()
    mock_get_db_connection.return_value = mock_conn
    mock_conn.cursor.return_value = mock_cursor
    mock_cursor.fetchall.return_value = [{'id': 1, 'name': 'Electrónica'}]

    response = client.get('/product_category')
    assert response.status_code == 200
    assert response.get_json() == [{'id': 1, 'name': 'Electrónica'}]

# --- Pruebas de pedidos ---

@patch('flask_app.app.get_db_connection')
def test_create_order(mock_get_db_connection, client):
    mock_conn = MagicMock()
    mock_cursor = MagicMock()
    mock_get_db_connection.return_value = mock_conn
    mock_conn.cursor.return_value = mock_cursor
    mock_cursor.lastrowid = 1

    order_data = {'order_date': '2024-01-01T12:00:00', 'total_amount': 100.50}
    response = client.post('/orders', json=order_data)
    assert response.status_code == 201
    json_response = response.get_json()
    assert json_response['id'] == 1
    assert json_response['total_amount'] == 100.50

# --- Pruebas de producto ---

@patch('flask_app.app.get_db_connection')
def test_create_product(mock_get_db_connection, client):
    mock_conn = MagicMock()
    mock_cursor = MagicMock()
    mock_get_db_connection.return_value = mock_conn
    mock_conn.cursor.return_value = mock_cursor
    mock_cursor.lastrowid = 1

    product_data = {'name': 'Laptop', 'price': 1200.00, 'category_id': 1}
    response = client.post('/product', json=product_data)
    assert response.status_code == 201
    assert response.get_json() == {'id': 1, 'name': 'Laptop', 'price': 1200.00, 'category_id': 1}
