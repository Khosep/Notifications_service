import os

from dotenv import load_dotenv
from flask import Flask, session, request
from flask_migrate import Migrate
from flask_admin import Admin
from flask_babel import Babel
from flask_sqlalchemy import SQLAlchemy
from flask_babel import lazy_gettext as _l

from admin_panel.core.config import settings


load_dotenv('admin_panel/.env')

babel = Babel()
db = SQLAlchemy()
admin = Admin()
migrate = Migrate()


def get_locale():
    if request.args.get('lang'):
        session['lang'] = request.args.get('lang')
    return session.get('lang', 'ru')


def create_app():
    # Импорты моделей пересены сюда, чтобы избежать циклических импортов
    from admin_panel.models.basic_models import TemplateModel, Tasks
    from admin_panel.routes.notifications import bp as bp_notifications
    from admin_panel.views.basic_views import TemplateModelView, TasksModelView

    admin.add_view(TasksModelView(Tasks, db.session, name=_l('tasks')))
    admin.add_view(TemplateModelView(TemplateModel, db.session, name=_l(
        'templates')))


    app = Flask(__name__, template_folder='../templates')
    app.config['SQLALCHEMY_DATABASE_URI'] = settings.SQLALCHEMY_DATABASE_URI

    app.config['SECRET_KEY'] = settings.SECRET_KEY
    app.register_blueprint(bp_notifications)
    db.init_app(app)
    babel.init_app(app, locale_selector=get_locale,
                   default_translation_directories='../translations')
    admin.init_app(app)
    migrate.init_app(app, db)

    return app