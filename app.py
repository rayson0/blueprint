from flask import *
from admin.admin import admin


app = Flask(__name__)

app.register_blueprint(admin, url_prefix='/admin')

@app.route('/')
def index():
    return """<h1> hello </h1>"""

if '__main__' == __name__:
    app.config['SECRET_KEY'] = 'UIFEHUOYG#FUOYVgf3476'
    app.run(debug=True)
