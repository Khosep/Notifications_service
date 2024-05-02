import json
from datetime import timedelta
from http import HTTPStatus

import requests
from flask import redirect, url_for
from flask import render_template, flash, session
from flask_babel import lazy_gettext as _l
from flask_login import login_user, logout_user

from admin_panel.core.config import settings
from admin_panel.forms.forms import LoginForm
from admin_panel.src import create_app

app = create_app()


@app.before_request
def session_handler():
    session.permanent = True
    app.permanent_session_lifetime = timedelta(minutes=15)


@app.route('/login', methods=['GET', 'POST'], strict_slashes=False)
def login():
    """
    Route с карточкой авторизации.
    В src/__init__.py прописано,
     что это роут для операции авторизации Flask Login. Must have.
    Flask login было принято использовать в учебных целях.
    В рамках замечания ревьюера, авторизация была выполнена через сервис
    авторизации, но flask login также используется."""
    from admin_panel.models.basic_models import User
    form = LoginForm()

    if form.validate_on_submit():
        try:
            email = form.email.data
            password = form.pwd.data
            # Авторизация

            response = requests.post(f"{settings.AUTH_SERVICE_URL}/auth/signin",
                                     data=json.dumps(
                                         {"login": email, "password":
                                             password}))

            if response.status_code == HTTPStatus.UNAUTHORIZED:
                # Flask login корректно отображает exception
                raise Exception("Неверный логин/пароль")

            tokens = response.json()

            response = requests.get(f"{settings.AUTH_SERVICE_URL}/access/roles",
                                    headers={
                                        "Authorization": f"Bearer {tokens['access_token']}"})

            if not response.status_code == HTTPStatus.OK:
                # Flask login корректно отображает exception
                raise Exception("Вы не администратор")

            roles = response.json()
            roles = list(map(lambda x: x["name"], roles))

            # Дополнительная проверка на всякий случай
            if 'admin' in roles:
                """ 
                Подразмевалось, что для админ панели будут свои 
                пользователи.
                Flask_login требует модель User, поэтому, несмотря на
                авторизацию через сервис авторизации все равно нужно 
                формально заполнить модель пользователя.
                """
                fake_id = 1
                user = User(id=fake_id, email='fake_email@yandex.ru',
                            pwd='fake_pwd',
                            name='fake_name')
                login_user(user)

                return redirect(url_for('admin.index'))

            # Flask login корректно отображает exception
            raise Exception("Вы не администратор")

        except Exception as e:
            flash(e, "danger")

    return render_template("admin/auth/login.html",
                           form=form,
                           title=_l("authorization"),
                           btn_action=_l("login")
                           )


@app.route('/logout', methods=['GET'])
def logout():
    logout_user()
    return 'Logged out'
