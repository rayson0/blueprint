from flask import *
from forms import LoginForm

menu = [
    {
        'name': 'Главная',
        'url': '/admin',
    },
    {
        'name': 'Войти',
        'url': 'login',
    }
]


admin = Blueprint('admin', __name__, template_folder='templates', static_folder='static')


def login_user():
    session['logged'] = True
    menu[1]['name'] = 'Выйти'
    menu[1]['url'] = 'logout'

def logout_user():
    del session['logged']
    menu[1]['name'] = 'Войти'
    menu[1]['url'] = 'login'

@admin.route('/')
def index():
    return render_template('admin/index.html',
                    title='Страница администратора',
                    menu=menu)

@admin.route('/login' , methods=['POST', 'GET'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        if request.form['name'] == 'root' and request.form['psw'] == '1234':
            login_user()
            return redirect(url_for('.index'))
    return render_template('admin/login.html',
                           title='Авторизация',
                           menu=menu,
                           form=form)

@admin.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('.index'))

