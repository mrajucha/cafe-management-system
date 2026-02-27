from flask import Flask, render_template, redirect, url_for, request, flash
from config import Config
from models import db, Admin, Customer, MenuItem, Order
from flask_login import LoginManager, login_user, login_required, logout_user
from datetime import datetime

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

login_manager = LoginManager()
login_manager.login_view = 'login'
login_manager.init_app(app)


@login_manager.user_loader
def load_user(user_id):
    return Admin.query.get(int(user_id))


@app.before_first_request
def create_tables():
    with app.app_context():
        db.create_all()
        # Ensure there is an admin account with the expected default credentials.
        desired_username = "kullad_admin"
        desired_password = "Nandini@704076#"

        admin_user = Admin.query.filter_by(username=desired_username).first()
        if not admin_user:
            first_admin = Admin.query.first()
            if not first_admin:
                # No admin exists at all — create one.
                admin = Admin(username=desired_username)
                admin.set_password(desired_password)
                db.session.add(admin)
                db.session.commit()
            else:
                # An admin exists but with a different username — update it to the desired defaults.
                first_admin.username = desired_username
                first_admin.set_password(desired_password)
                db.session.commit()


# Login
import re

USERNAME_RE = re.compile(r'^[A-Za-z0-9_]{3,20}$')
PASSWORD_MIN_LENGTH = 6


@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # grab and normalise inputs
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')

        # field presence
        if not username or not password:
            flash('Username and password are required', 'warning')
        # enforce format/length policy
        elif not USERNAME_RE.match(username):
            flash('Username must be 3–20 characters (letters, numbers or underscore only)', 'warning')
        elif len(password) < PASSWORD_MIN_LENGTH:
            flash(f'Password must be at least {PASSWORD_MIN_LENGTH} characters', 'warning')
        else:
            user = Admin.query.filter_by(username=username).first()
            if user and user.check_password(password):
                login_user(user)
                return redirect('/dashboard')
            flash('Invalid credentials', 'danger')
    return render_template('login.html')


@app.route('/dashboard')
@login_required
def dashboard():
    menu_count = MenuItem.query.count()
    customer_count = Customer.query.count()
    order_count = Order.query.count()
    return render_template('dashboard.html', menu_count=menu_count, customer_count=customer_count, order_count=order_count)


# MENU CRUD
@app.route('/menu')
@login_required
def menu():
    items = MenuItem.query.all()
    return render_template('menu.html', items=items)


@app.route('/add_menu', methods=['GET', 'POST'])
@login_required
def add_menu():
    if request.method == 'POST':
        price = float(request.form['price']) if request.form.get('price') else 0.0
        item = MenuItem(
            name=request.form['name'],
            category=request.form['category'],
            price=price,
            available=('available' in request.form)
        )
        db.session.add(item)
        db.session.commit()
        return redirect('/menu')
    return render_template('add_menu.html')


@app.route('/edit_menu/<int:id>', methods=['GET', 'POST'])
@login_required
def edit_menu(id):
    item = MenuItem.query.get_or_404(id)
    if request.method == 'POST':
        item.name = request.form['name']
        item.category = request.form['category']
        item.price = float(request.form['price'])
        item.available = ('available' in request.form)
        db.session.commit()
        return redirect('/menu')
    return render_template('add_menu.html', item=item)


@app.route('/delete_menu/<int:id>')
@login_required
def delete_menu(id):
    item = MenuItem.query.get_or_404(id)
    db.session.delete(item)
    db.session.commit()
    return redirect('/menu')


# CUSTOMER CRUD
@app.route('/customers')
@login_required
def customers():
    data = Customer.query.all()
    return render_template('customers.html', customers=data)


@app.route('/add_customer', methods=['GET', 'POST'])
@login_required
def add_customer():
    if request.method == 'POST':
        customer = Customer(
            name=request.form['name'],
            phone=request.form['phone'],
            email=request.form['email']
        )
        db.session.add(customer)
        db.session.commit()
        return redirect('/customers')
    return render_template('add_customer.html')


@app.route('/edit_customer/<int:id>', methods=['GET', 'POST'])
@login_required
def edit_customer(id):
    customer = Customer.query.get_or_404(id)
    if request.method == 'POST':
        customer.name = request.form['name']
        customer.phone = request.form['phone']
        customer.email = request.form['email']
        db.session.commit()
        return redirect('/customers')
    return render_template('add_customer.html', customer=customer)


@app.route('/delete_customer/<int:id>')
@login_required
def delete_customer(id):
    customer = Customer.query.get_or_404(id)
    db.session.delete(customer)
    db.session.commit()
    return redirect('/customers')


# ORDER CRUD
@app.route('/orders')
@login_required
def orders():
    data = Order.query.order_by(Order.date.desc()).all()
    return render_template('orders.html', orders=data)


@app.route('/add_order', methods=['GET', 'POST'])
@login_required
def add_order():
    if request.method == 'POST':
        customer_id = int(request.form['customer_id'])
        item_ids = request.form.getlist('items')
        items = []
        total = 0.0
        for iid in item_ids:
            m = MenuItem.query.get(int(iid))
            if m:
                items.append(m.name)
                total += float(m.price)
        order = Order(
            customer_id=customer_id,
            items=','.join(items),
            total_price=total,
            status="Pending",
            date=datetime.now()
        )
        db.session.add(order)
        db.session.commit()
        return redirect('/orders')
    customers = Customer.query.all()
    menu_items = MenuItem.query.filter_by(available=True).all()
    return render_template('add_order.html', customers=customers, menu_items=menu_items)


@app.route('/edit_order/<int:id>', methods=['GET', 'POST'])
@login_required
def edit_order(id):
    order = Order.query.get_or_404(id)
    if request.method == 'POST':
        order.status = request.form['status']
        db.session.commit()
        return redirect('/orders')
    return render_template('edit_order.html', order=order)


@app.route('/delete_order/<int:id>')
@login_required
def delete_order(id):
    order = Order.query.get_or_404(id)
    db.session.delete(order)
    db.session.commit()
    return redirect('/orders')


@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect('/')


if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0')