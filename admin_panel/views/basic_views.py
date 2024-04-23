import json

import requests
from flask import redirect, url_for
from flask_admin.contrib.sqla import ModelView
from flask_babel import lazy_gettext as _l
from flask_admin import AdminIndexView
from flask_login import current_user, login_user, logout_user


from admin_panel.core.config import settings


class TemplateModelView(ModelView):
    def is_accessible(self):
        return current_user.is_authenticated

    def inaccessible_callback(self, name, **kwargs):
        return redirect(url_for('login'))

    column_filters = ['name']
    list_template = 'admin/templatemodel_list.html'

    column_list = ['name', 'content', 'notification_type',
                    'action_type']
    form_columns = ['name', 'content', 'notification_type',
                    'action_type']
    column_labels = {
        'name': _l('template_name'),
        'content': _l('content'),
        'notification_type': _l('notification_type'),
        'action_type': _l('action_type')
    }

    form_choices = {
        'notification_type': [(el, _l(el)) for el in
                              settings.NOTIFICATION_TYPES],
        'action_type': [(el, _l(el)) for el in
                              settings.ACTION_TYPES]
    }


class TasksModelView(ModelView):
    def is_accessible(self):
        return current_user.is_authenticated

    def inaccessible_callback(self, name, **kwargs):
        return redirect(url_for('login'))

    column_labels = {
        'template': _l('template'),
        'subject': _l('subject'),
        'variables': _l('variables'),
        'group': _l('group')
    }
    form_columns = ['template', 'subject', 'variables', 'group']

    def after_model_change(self, form, model, is_created):
        url = settings.API_NOTIFICATION_SERVICE_URL
        headers = {"Content-Type": "application/json"}
        model_data = model.as_dict()

        requests.post(url, data=json.dumps(model_data), headers=headers)


class MyAdminIndexView(AdminIndexView):
    def is_accessible(self):
        return current_user.is_authenticated

    def inaccessible_callback(self, name, **kwargs):
        return redirect(url_for('login'))



