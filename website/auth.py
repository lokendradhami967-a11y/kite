from flask import Blueprint, render_template, request, url_for, redirect, flash
from .models import User
from werkzeug.security import generate_password_hash,check_password_hash
from . import db
from flask_login import login_user, logout_user, login_required, current_user


auth = Blueprint('auth', __name__)


@auth.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('auth.login'))


@auth.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        user = User.query.filter_by(email=email).first()
        if user:
            if check_password_hash(user.password,password):
                flash('Logged in successfully.!',category='success')
                login_user(user,remember=True)
            else:
                flash('Incorrect  password try again.!',category='error')
        else:
            flash('Email dose not Exit.!',category='error')

    return render_template('login.html',user=current_user)


@auth.route('/signUp', methods=['GET', 'POST'])
def signup():

    if request.method == 'POST':

        email = request.form.get('email', '').strip()
        firstName = request.form.get('firstName', '').strip()
        lastName = request.form.get('lastName', '').strip()
        password1 = request.form.get('password1', '')
        password2 = request.form.get('password2', '')

        user = User.query.filter_by(email=email).first()
        if user:
            flash('Email already exits.!',category='error')


        if len(email) < 4:
            flash('Email must be at least 4 characters.', category='error')

        elif len(firstName) < 2:
            flash('First name must be at least 2 characters.', category='error')

        elif len(lastName) < 2:
            flash('Last name must be at least 2 characters.', category='error')

        elif password1 != password2:
            flash("Passwords don't match.", category='error')

        elif len(password1) < 8:
            flash('Password must be at least 8 characters.', category='error')

        elif User.query.filter_by(email=email).first():
            flash('Email already exists.', category='error')

        else:
            new_user = User(
                email=email,
                firstName=firstName,
                lastName=lastName,
                password=generate_password_hash(password1)
            )

            db.session.add(new_user)
            db.session.commit()
            login_user(user,remember=True)
            flash('Account created successfully!', category='success')


            return redirect(url_for('views.home'))

    return render_template('signUp.html',user=current_user)


@auth.route('/about')
def about():
    return render_template('about.html')