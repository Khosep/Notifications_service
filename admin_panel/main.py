from flask_bcrypt import check_password_hash
import traceback
from admin_panel.src import create_app
from flask import request, Response, render_template, redirect, url_for, \
    flash,session
from datetime import timedelta
from flask_login import login_user, logout_user
from flask_babel import lazy_gettext as _l
from admin_panel.forms.forms import login_form
from admin_panel.models.basic_models import User

app = create_app()


@app.route('/api/events', methods=['POST'])
def api_url():
    data = request.get_json()
    print(f"Я получил запрос с данными {data}")

    return Response(status=200)


@app.before_request
def session_handler():
    session.permanent = True
    app.permanent_session_lifetime = timedelta(minutes=15)


@app.route('/login', methods=['GET', 'POST'],strict_slashes=False)
def login():
    form = login_form()

    if form.validate_on_submit():
        try:
            user = User.query.filter_by(email=form.email.data).first()
            if user:
                if check_password_hash(user.pwd, form.pwd.data):
                    login_user(user)
                    return redirect(url_for('admin.index'))
                else:
                    flash("Invalid Username or password!", "danger")
            else:
                flash("Такого пользователя нет")
        except Exception as e:
            print(traceback.format_exc())
            # flash(e, "danger")

    return render_template("admin/auth/login.html",
                           form=form,
                           title=_l("authorization"),
                           btn_action=_l("login")
                           )


@app.route('/logout', methods=['GET'])
def logout():
    logout_user()
    return 'Logged out'


