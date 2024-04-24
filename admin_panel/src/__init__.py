import os

from dotenv import load_dotenv
from flask import Flask, session, request
from flask_bcrypt import Bcrypt
from flask_migrate import Migrate
from flask_login import LoginManager
from flask_admin import Admin
from flask_babel import Babel
from flask_babel import lazy_gettext as _l
from flask_sqlalchemy import SQLAlchemy

from admin_panel.core.config import settings

load_dotenv('admin_panel/.env')

babel = Babel()
admin = Admin()
migrate = Migrate()
bcrypt = Bcrypt()
login_manager = LoginManager()
db = SQLAlchemy()


def get_locale():
    if request.args.get('lang'):
        session['lang'] = request.args.get('lang')
    return session.get('lang', 'ru')


@login_manager.user_loader
def load_user(user_id):
    from ..models.basic_models import User
    return User.query.get(user_id)

def create_app():
    # Импорты моделей пересены сюда, чтобы избежать циклических импортов
    from admin_panel.models.basic_models import TemplateModel, Tasks
    from admin_panel.routes.notifications import bp as bp_notifications
    from admin_panel.views.basic_views import TemplateModelView, TasksModelView
    from admin_panel.views.basic_views import MyAdminIndexView

    admin.add_view(TasksModelView(Tasks, db.session, name=_l('tasks')))
    admin.add_view(TemplateModelView(TemplateModel, db.session, name=_l(
        'templates')))


    app = Flask(__name__, template_folder='../templates',
                static_folder='../static')
    app.config['SQLALCHEMY_DATABASE_URI'] = settings.SQLALCHEMY_DATABASE_URI
    app.config['BASIC_AUTH_USERNAME'] = os.getenv('SUPER_USER')
    app.config['BASIC_AUTH_PASSWORD'] =os.getenv('SUPER_PASSSWORD')
    app.config['BASIC_AUTH_FORCE'] = True

    app.config['SECRET_KEY'] = settings.SECRET_KEY
    app.register_blueprint(bp_notifications)
    db.init_app(app)
    babel.init_app(app, locale_selector=get_locale,
                   default_translation_directories='../translations')
    admin.init_app(app, index_view=MyAdminIndexView(),)
    migrate.init_app(app, db)
    login_manager.session_protection = "strong"
    login_manager.login_view = "login"
    login_manager.login_message_category = "info"
    login_manager.init_app(app)
    bcrypt.init_app(app)


    return app