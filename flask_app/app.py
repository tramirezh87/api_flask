from flask import Flask, request, jsonify
from .database import get_db_connection
from datetime import datetime

app = Flask(__name__)

# Endpoint de prueba
@app.route('/ping', methods=['GET'])
def ping():
    return "pong"

# --- Endpoint de categoría de producto ---

# Tabla: product_category
# Columnas: id (INT, PRIMARY KEY, AUTO_INCREMENT), name (VARCHAR)

@app.route('/product_category', methods=['POST'])
def create_product_category():
    data = request.get_json()
    name = data.get('name')

    if not name:
        return jsonify({'error': 'El nombre es obligatorio'}), 400

    conn = get_db_connection()
    if conn is None:
        return jsonify({'error': 'No se pudo conectar a la base de datos'}), 500

    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO product_category (name) VALUES (%s)", (name,))
        conn.commit()
        return jsonify({'id': cursor.lastrowid, 'name': name}), 201
    except Exception as e:
        conn.rollback()
        return jsonify({'error': str(e)}), 500
    finally:
        cursor.close()
        conn.close()

@app.route('/product_category', methods=['GET'])
def get_product_categories():
    conn = get_db_connection()
    if conn is None:
        return jsonify({'error': 'No se pudo conectar a la base de datos'}), 500

    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute("SELECT * FROM product_category")
        categories = cursor.fetchall()
        return jsonify(categories)
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        cursor.close()
        conn.close()

@app.route('/product_category/<int:category_id>', methods=['GET'])
def get_product_category(category_id):
    conn = get_db_connection()
    if conn is None:
        return jsonify({'error': 'No se pudo conectar a la base de datos'}), 500

    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute("SELECT * FROM product_category WHERE id = %s", (category_id,))
        category = cursor.fetchone()
        if category:
            return jsonify(category)
        else:
            return jsonify({'error': 'Categoría no encontrada'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        cursor.close()
        conn.close()

@app.route('/product_category/<int:category_id>', methods=['PUT'])
def update_product_category(category_id):
    data = request.get_json()
    name = data.get('name')

    if not name:
        return jsonify({'error': 'El nombre es obligatorio'}), 400

    conn = get_db_connection()
    if conn is None:
        return jsonify({'error': 'No se pudo conectar a la base de datos'}), 500

    cursor = conn.cursor()
    try:
        cursor.execute("UPDATE product_category SET name = %s WHERE id = %s", (name, category_id))
        conn.commit()
        if cursor.rowcount == 0:
            return jsonify({'error': 'Categoría no encontrada'}), 404
        return jsonify({'id': category_id, 'name': name})
    except Exception as e:
        conn.rollback()
        return jsonify({'error': str(e)}), 500
    finally:
        cursor.close()
        conn.close()

@app.route('/product_category/<int:category_id>', methods=['DELETE'])
def delete_product_category(category_id):
    conn = get_db_connection()
    if conn is None:
        return jsonify({'error': 'No se pudo conectar a la base de datos'}), 500

    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM product_category WHERE id = %s", (category_id,))
        conn.commit()
        if cursor.rowcount == 0:
            return jsonify({'error': 'Categoría no encontrada'}), 404
        return '', 204
    except Exception as e:
        conn.rollback()
        return jsonify({'error': str(e)}), 500
    finally:
        cursor.close()
        conn.close()

# --- Endpoint de pedidos ---

# Tabla: orders
# Columnas: id (INT, PRIMARY KEY, AUTO_INCREMENT), order_date (DATETIME), total_amount (DECIMAL)

@app.route('/orders', methods=['POST'])
def create_order():
    data = request.get_json()
    order_date_str = data.get('order_date')
    total_amount = data.get('total_amount')

    if not all([order_date_str, total_amount]):
        return jsonify({'error': 'order_date y total_amount son obligatorios'}), 400

    try:
        order_date = datetime.fromisoformat(order_date_str)
    except ValueError:
        return jsonify({'error': 'Formato de fecha inválido. Usar ISO 8601.'}), 400

    conn = get_db_connection()
    if conn is None:
        return jsonify({'error': 'No se pudo conectar a la base de datos'}), 500

    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO orders (order_date, total_amount) VALUES (%s, %s)", (order_date, total_amount))
        conn.commit()
        return jsonify({'id': cursor.lastrowid, 'order_date': order_date.isoformat(), 'total_amount': total_amount}), 201
    except Exception as e:
        conn.rollback()
        return jsonify({'error': str(e)}), 500
    finally:
        cursor.close()
        conn.close()

@app.route('/orders', methods=['GET'])
def get_orders():
    conn = get_db_connection()
    if conn is None:
        return jsonify({'error': 'No se pudo conectar a la base de datos'}), 500

    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute("SELECT * FROM orders")
        orders = cursor.fetchall()
        for order in orders:
            if isinstance(order['order_date'], datetime):
                order['order_date'] = order['order_date'].isoformat()
        return jsonify(orders)
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        cursor.close()
        conn.close()

@app.route('/orders/<int:order_id>', methods=['GET'])
def get_order(order_id):
    conn = get_db_connection()
    if conn is None:
        return jsonify({'error': 'No se pudo conectar a la base de datos'}), 500

    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute("SELECT * FROM orders WHERE id = %s", (order_id,))
        order = cursor.fetchone()
        if order:
            if isinstance(order['order_date'], datetime):
                order['order_date'] = order['order_date'].isoformat()
            return jsonify(order)
        else:
            return jsonify({'error': 'Pedido no encontrado'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        cursor.close()
        conn.close()

@app.route('/orders/<int:order_id>', methods=['PUT'])
def update_order(order_id):
    data = request.get_json()
    order_date_str = data.get('order_date')
    total_amount = data.get('total_amount')

    if not all([order_date_str, total_amount]):
        return jsonify({'error': 'order_date y total_amount son obligatorios'}), 400

    try:
        order_date = datetime.fromisoformat(order_date_str)
    except ValueError:
        return jsonify({'error': 'Formato de fecha inválido. Usar ISO 8601.'}), 400

    conn = get_db_connection()
    if conn is None:
        return jsonify({'error': 'No se pudo conectar a la base de datos'}), 500

    cursor = conn.cursor()
    try:
        cursor.execute("UPDATE orders SET order_date = %s, total_amount = %s WHERE id = %s",
                       (order_date, total_amount, order_id))
        conn.commit()
        if cursor.rowcount == 0:
            return jsonify({'error': 'Pedido no encontrado'}), 404
        return jsonify({'id': order_id, 'order_date': order_date.isoformat(), 'total_amount': total_amount})
    except Exception as e:
        conn.rollback()
        return jsonify({'error': str(e)}), 500
    finally:
        cursor.close()
        conn.close()

@app.route('/orders/<int:order_id>', methods=['DELETE'])
def delete_order(order_id):
    conn = get_db_connection()
    if conn is None:
        return jsonify({'error': 'No se pudo conectar a la base de datos'}), 500

    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM orders WHERE id = %s", (order_id,))
        conn.commit()
        if cursor.rowcount == 0:
            return jsonify({'error': 'Pedido no encontrado'}), 404
        return '', 204
    except Exception as e:
        conn.rollback()
        return jsonify({'error': str(e)}), 500
    finally:
        cursor.close()
        conn.close()

# --- Endpoint de producto ---

# Tabla: product
# Columnas: id (INT, PRIMARY KEY, AUTO_INCREMENT), name (VARCHAR), price (DECIMAL), category_id (INT, FOREIGN KEY)

@app.route('/product', methods=['POST'])
def create_product():
    data = request.get_json()
    name = data.get('name')
    price = data.get('price')
    category_id = data.get('category_id')

    if not all([name, price, category_id]):
        return jsonify({'error': 'nombre, precio y category_id son obligatorios'}), 400

    conn = get_db_connection()
    if conn is None:
        return jsonify({'error': 'No se pudo conectar a la base de datos'}), 500

    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO product (name, price, category_id) VALUES (%s, %s, %s)",
                       (name, price, category_id))
        conn.commit()
        return jsonify({'id': cursor.lastrowid, 'name': name, 'price': price, 'category_id': category_id}), 201
    except Exception as e:
        conn.rollback()
        return jsonify({'error': str(e)}), 500
    finally:
        cursor.close()
        conn.close()

@app.route('/product', methods=['GET'])
def get_products():
    conn = get_db_connection()
    if conn is None:
        return jsonify({'error': 'No se pudo conectar a la base de datos'}), 500

    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute("SELECT * FROM product")
        products = cursor.fetchall()
        return jsonify(products)
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        cursor.close()
        conn.close()

@app.route('/product/<int:product_id>', methods=['GET'])
def get_product(product_id):
    conn = get_db_connection()
    if conn is None:
        return jsonify({'error': 'No se pudo conectar a la base de datos'}), 500

    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute("SELECT * FROM product WHERE id = %s", (product_id,))
        product = cursor.fetchone()
        if product:
            return jsonify(product)
        else:
            return jsonify({'error': 'Producto no encontrado'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        cursor.close()
        conn.close()

@app.route('/product/<int:product_id>', methods=['PUT'])
def update_product(product_id):
    data = request.get_json()
    name = data.get('name')
    price = data.get('price')
    category_id = data.get('category_id')

    if not all([name, price, category_id]):
        return jsonify({'error': 'nombre, precio y category_id son obligatorios'}), 400

    conn = get_db_connection()
    if conn is None:
        return jsonify({'error': 'No se pudo conectar a la base de datos'}), 500

    cursor = conn.cursor()
    try:
        cursor.execute("UPDATE product SET name = %s, price = %s, category_id = %s WHERE id = %s",
                       (name, price, category_id, product_id))
        conn.commit()
        if cursor.rowcount == 0:
            return jsonify({'error': 'Producto no encontrado'}), 404
        return jsonify({'id': product_id, 'name': name, 'price': price, 'category_id': category_id})
    except Exception as e:
        conn.rollback()
        return jsonify({'error': str(e)}), 500
    finally:
        cursor.close()
        conn.close()

@app.route('/product/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):
    conn = get_db_connection()
    if conn is None:
        return jsonify({'error': 'No se pudo conectar a la base de datos'}), 500

    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM product WHERE id = %s", (product_id,))
        conn.commit()
        if cursor.rowcount == 0:
            return jsonify({'error': 'Producto no encontrado'}), 404
        return '', 204
    except Exception as e:
        conn.rollback()
        return jsonify({'error': str(e)}), 500
    finally:
        cursor.close()
        conn.close()

if __name__ == '__main__':
    app.run(debug=True)
