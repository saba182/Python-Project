from flask import Flask, render_template, redirect, url_for, request
from flask_login import LoginManager, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, User, TravelPost
from forms import RegisterForm, LoginForm, TravelPostForm

app = Flask(__name__)
app.config["SECRET_KEY"] = "school-project"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///site.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

login_manager = LoginManager()
login_manager.login_view = "login"
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


@app.route("/", methods=["GET", "POST"])
def index():
    form = TravelPostForm()

    if form.validate_on_submit() and current_user.is_authenticated:
        post = TravelPost()
        post.category = form.category.data
        post.title = form.title.data
        post.content = form.content.data
        post.author_id = current_user.id
        db.session.add(post)
        db.session.commit()
        return redirect(url_for("index"))

    posts = TravelPost.query.order_by(TravelPost.created_at.desc()).all()
    return render_template("index.html", form=form, posts=posts)


@app.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("index"))

    form = RegisterForm()
    if form.validate_on_submit():
        user = User()
        user.username = form.username.data.strip()
        user.email = form.email.data.strip().lower()
        user.password_hash = generate_password_hash(form.password.data)

        db.session.add(user)
        db.session.commit()
        return redirect(url_for("login"))

    return render_template("register.html", form=form)


@app.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("index"))

    form = LoginForm()
    error = None

    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and check_password_hash(user.password_hash, form.password.data):
            login_user(user)
            return redirect(request.args.get("next") or url_for("index"))
        else:
            error = "Incorrect username or password. Please try again."

    return render_template("login.html", form=form, error=error)


@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("index"))


@app.route("/flights")
@login_required
def flights():
    return render_template("flights.html")


@app.route("/routes")
@login_required
def routes():
    return render_template("routes.html")


@app.route("/tourism")
@login_required
def tourism():
    return render_template("tourism.html")


@app.route("/guide")
@login_required
def guide():
    return render_template("guide.html")


@app.route("/init-db")
def init_db():
    db.create_all()
    return "OK"


if __name__ == "__main__":
    app.run(debug=True)

from ext import app
from routes import *

app.run(host='0.0.0.0')