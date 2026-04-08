from database import get_connection

# ========================
# PRODUCTOS
# ========================

def create_product(data):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO products (name, category_id, unit, purchase_price, sale_price, stock)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        data.name,
        data.category_id,
        data.unit,
        float(data.purchase_price),
        float(data.sale_price),
        data.stock
    ))

    conn.commit()
    conn.close()


def list_products():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM products")
    rows = cursor.fetchall()

    conn.close()
    return [dict(row) for row in rows]



def get_product(search=""):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM products WHERE name LIKE ?", (f"%{search}%",))
    rows = cursor.fetchall()

    conn.close()
    return [dict(row) for row in rows]


def delete_product(search):
    conn = get_connection()
    cursor = conn.cursor()

    print(f"DELETE FROM products WHERE id = {search}", )


    cursor.execute("DELETE FROM products WHERE id = ?", (f"{search}",))
    conn.commit()

    conn.close()
    return {"message": "Producto eliminado"}



def create_client(data):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO CUSTOMERS (name, document_number, phone, email, address)
        VALUES (?, ?, ?, ?, ?)
    """, (
        data.name,
        data.document_number,
        data.phone,
        data.email,
        data.address
    ))

    conn.commit()
    conn.close()

def list_clients():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM CUSTOMERS")
    rows = cursor.fetchall()

    conn.close()
    return [dict(row) for row in rows]



def get_client_by_name(search=""):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM CUSTOMERS WHERE name LIKE ?", (f"%{search}%",))
    rows = cursor.fetchall()

    conn.close()
    return [dict(row) for row in rows]


def get_client_by_document_number(id=""):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM CUSTOMERS WHERE document_number LIKE ?", (f"%{id}%",))
    rows = cursor.fetchall()

    conn.close()
    return [dict(row) for row in rows]

# ========================
# VENTAS
# ========================

def create_sale(data):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        # crear venta
        cursor.execute(
            "INSERT INTO sales (customer_id, total) VALUES (?, ?)",
            (data.client_id, float(data.total))
        )
        sale_id = cursor.lastrowid

        # items + inventario
        for item in data.items:

            subtotal = item.quantity * item.price
            cursor.execute("""
                INSERT INTO sale_items (sale_id, product_id, quantity, sale_price, cost_price, subtotal)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (sale_id, item.product_id, item.quantity, float(item.price), float(item.cost), float(subtotal)))

            # descontar stock
            cursor.execute("""
                UPDATE products
                SET stock = stock - ?
                WHERE id = ?
            """, (item.quantity, item.product_id))

            # registrar movimiento
            cursor.execute("""
                INSERT INTO inventory_movements (product_id, type, quantity, reference, reference_id)
                VALUES (?, 'OUT', ?, 'SALE', ?)
            """, (item.product_id, item.quantity, sale_id))

        conn.commit()

    except Exception as e:
        conn.rollback()
        raise e

    finally:
        conn.close()

    
def analitics():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT 
            p.name AS product_name,
            SUM(si.quantity) AS total_sold,
            SUM(si.subtotal) AS total_revenue,
            SUM(si.subtotal) - SUM(p.cost_price * si.quantity) AS total_profit
        FROM sale_items si
        JOIN products p ON si.product_id = p.id
        GROUP BY si.product_id
        ORDER BY total_sold DESC
    """)
    rows = cursor.fetchall()

    conn.close()
    return [dict(row) for row in rows]