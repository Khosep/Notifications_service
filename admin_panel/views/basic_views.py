import json
import os

import pandas as pd
import requests
from flask import redirect, url_for
from flask_admin import AdminIndexView
from flask_admin.contrib.sqla import ModelView
from flask_admin.form.upload import FileUploadField
from flask_babel import lazy_gettext as _l
from flask_login import current_user

from admin_panel.core.config import settings


class TemplateModelView(ModelView):
    """View для шаблонов."""

    def is_accessible(self):
        return current_user.is_authenticated

    def inaccessible_callback(self, name, **kwargs):
        return redirect(url_for('login'))

    column_filters = ['name']

    column_list = ['name', 'content', 'n_type',
                   'act_type']

    form_columns = ['name', 'content', 'n_type',
                    'act_type']
    column_labels = {
        'name': _l('template_name'),
        'content': _l('content'),
        'n_type': _l('notification_type'),
        'act_type': _l('action_type')
    }

    notification_types = settings.NOTIFICATION_TYPES
    action_types = settings.ACTION_TYPES


class TasksModelView(ModelView):
    """View для задач по отправке писем."""

    column_labels = {
        'template': _l('template'),
        'subject': _l('subject'),
        'variables': _l('variables'),
        'users': _l('users')
    }
    form_columns = ['template', 'subject', 'variables', 'users_file']

    form_extra_fields = {
        'users_file': FileUploadField(_l('users_file_csv'),
                                      base_path=settings.STORAGE_PATH,
                                      allowed_extensions=['csv'])
    }

    def _change_path_data(self, _form):
        """Метод необходим, чтобы не вылетала ошибка."""
        return _form

    def inaccessible_callback(self, name, **kwargs):
        return redirect(url_for('login'))

    def is_accessible(self):
        return current_user.is_authenticated

    def create_form(self, obj=None):
        return self._change_path_data(
            super(TasksModelView, self).create_form(obj)
        )

    def after_model_change(self, form, model, is_created):
        from admin_panel.src.functions import save_users

        url = settings.API_NOTIFICATION_SERVICE_URL
        headers = {"Content-Type": "application/json"}
        model_data = model.as_dict()

        users_file = os.path.join(settings.STORAGE_PATH, os.listdir(
            settings.STORAGE_PATH)[0])

        data = pd.read_csv(users_file, delimiter=';')
        if 'email' in data.columns:
            users = {'type': 'email', 'emails': data['email'].to_list()}
        else:
            users = {'type': 'ids', 'ids': data['id'].to_list()}

        os.remove(users_file)

        model_data['users'] = users

        requests.post(url, data=json.dumps(model_data), headers=headers)

        save_users(model, users['emails'])


class MyAdminIndexView(AdminIndexView):
    def is_accessible(self):
        return current_user.is_authenticated

    def inaccessible_callback(self, name, **kwargs):
        return redirect(url_for('login'))
