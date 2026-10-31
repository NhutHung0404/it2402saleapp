from itertools import product

from flask import render_template, request

from eapp import app, dao


@app.route('/')
def index():
    products = dao.load_products()

    return render_template('index.html', products=products)

@app.route('/login')
def login_view():
    return render_template('login.html')

@app.route('/register')
def register_view():
    return render_template('register.html')

@app.context_processor

def common_responses():

    return {'categories': dao.load_categories()}

if __name__ == '__main__':
    with app.app_context():
        from eapp import admin
        app.run(debug=True)
