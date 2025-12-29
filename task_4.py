from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os

app = Flask(__name__)

# Создание базы данных
def init_db():
    if not os.path.exists('products.db'):
        conn = sqlite3.connect('products.db')
        c = conn.cursor()
        c.execute('''CREATE TABLE products
                    (id INTEGER PRIMARY KEY AUTOINCREMENT,
                     name TEXT NOT NULL,
                     price REAL NOT NULL,
                     quantity INTEGER NOT NULL)''')
        
        # Добавим тестовые данные для примера
        c.execute("INSERT INTO products (name, price, quantity) VALUES (?, ?, ?)",
                 ('Молоко 2.5%', 89.99, 10))
        c.execute("INSERT INTO products (name, price, quantity) VALUES (?, ?, ?)",
                 ('Хлеб белый', 45.50, 20))
        c.execute("INSERT INTO products (name, price, quantity) VALUES (?, ?, ?)",
                 ('Яйца куриные', 120.00, 5))
        
        conn.commit()
        conn.close()
        print("✅ База данных создана с тестовыми данными!")

@app.route('/')
def index():
    conn = sqlite3.connect('products.db')
    c = conn.cursor()
    c.execute("SELECT * FROM products")
    products = c.fetchall()
    conn.close()
    
    # Посчитаем общее количество и стоимость
    total_quantity = sum(p[3] for p in products)
    total_value = sum(p[2] * p[3] for p in products)
    
    return render_template('products.html', products=products, 
                          total_quantity=total_quantity, 
                          total_value=total_value)

@app.route('/add', methods=['GET', 'POST'])
def add_product():
    if request.method == 'POST':
        try:
            name = request.form['name']
            price = float(request.form['price'])
            quantity = int(request.form['quantity'])
            
            conn = sqlite3.connect('products.db')
            c = conn.cursor()
            c.execute("INSERT INTO products (name, price, quantity) VALUES (?, ?, ?)",
                     (name, price, quantity))
            conn.commit()
            conn.close()
            
            return redirect(url_for('index'))
        
        except ValueError:
            # Если введены не числа
            return "Ошибка: введите корректные числа для цены и количества", 400
    
    return render_template('add_product.html')

@app.route('/delete/<int:id>')
def delete_product(id):
    conn = sqlite3.connect('products.db')
    c = conn.cursor()
    c.execute("DELETE FROM products WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    
    return redirect(url_for('index'))

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_product(id):
    conn = sqlite3.connect('products.db')
    c = conn.cursor()
    
    if request.method == 'POST':
        try:
            name = request.form['name']
            price = float(request.form['price'])
            quantity = int(request.form['quantity'])
            
            c.execute("UPDATE products SET name = ?, price = ?, quantity = ? WHERE id = ?",
                     (name, price, quantity, id))
            conn.commit()
            conn.close()
            
            return redirect(url_for('index'))
        
        except ValueError:
            conn.close()
            return "Ошибка: введите корректные числа для цены и количества", 400
    
    c.execute("SELECT * FROM products WHERE id = ?", (id,))
    product = c.fetchone()
    conn.close()
    
    if product is None:
        return "Товар не найден", 404
    
    return render_template('edit_product.html', product=product)

if __name__ == '__main__':
    init_db()
    print("=" * 50)
    print("🛒 FLASK CRUD С БАЗОЙ ДАННЫХ")
    print("=" * 50)
    print("Откройте в браузере: http://127.0.0.1:5000")
    print("=" * 50)
    app.run(debug=True)