from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

database = 'cars.db'

def init_db():
    with sqlite3.connect(database) as db:
        cursor = db.cursor()
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS cars (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            color TEXT,
            number INTEGER,
            price INTEGER
        )
        ''')
        db.commit()

init_db()

def get_db_connection():
    connection = sqlite3.connect(database)
    connection.row_factory = sqlite3.Row
    return connection

def add_car_db(name, color, number, price):
    with get_db_connection() as connection:
        cursor = connection.cursor()
        cursor.execute('''
        INSERT INTO cars (name, color, number, price) VALUES (?, ?, ?, ?)
        ''', (name, color, number, price))
        connection.commit()

def get_cars():
    with get_db_connection() as connection:
        cursor = connection.cursor()
        cursor.execute('SELECT * FROM cars')
        return cursor.fetchall()

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/cars', methods=['GET', 'POST'])
def cars():
    if request.method == 'POST':
        name = request.form['name']
        color = request.form['color']
        number = request.form['number']
        price = request.form['price']
        add_car_db(name, color, number, price)
        return redirect(url_for('cars'))
    cars = get_cars()
    return render_template('cars.html', cars=cars)

if __name__ == '__main__':
    app.run(debug=True)
