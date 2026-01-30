from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, TextAreaField, SelectField, SubmitField
from wtforms.validators import DataRequired, Length, Email

class RegisterForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired(), Length(3, 25)])
    email = StringField("Email", validators=[DataRequired(), Email(), Length(max=120)])
    password = PasswordField("Password", validators=[DataRequired(), Length(4, 64)])
    submit = SubmitField("Sign Up")

class LoginForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired(), Length(3, 25)])
    password = PasswordField("Password", validators=[DataRequired(), Length(4, 64)])
    submit = SubmitField("Login")

class TravelPostForm(FlaskForm):
    category = SelectField("Category", choices=[("Flights","Flights"),("Routes","Routes"),("Tourism","Tourism"),("Guide","Guide")], validators=[DataRequired()])
    title = StringField("Title", validators=[DataRequired(), Length(3, 60)])
    content = TextAreaField("Information", validators=[DataRequired(), Length(10, 800)])
    submit = SubmitField("Add")
