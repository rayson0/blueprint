from wtforms import *
from wtforms.validators import *
from flask import *
from flask_wtf import FlaskForm

class LoginForm(FlaskForm):
    name = StringField('Логин', validators=[DataRequired('Поле должно быть заполнено'), Length(min=4, message='Длина от 4 символов')])
    psw = PasswordField('Пароль', validators=[DataRequired('Поле должно быть заполнено')])
    submit = SubmitField('Войти')