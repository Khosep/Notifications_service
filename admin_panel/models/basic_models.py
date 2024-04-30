from flask_login import UserMixin

from admin_panel.src import db


class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.Text)
    email = db.Column(db.String(120), unique=True, nullable=False)
    pwd = db.Column(db.String(300), nullable=False, unique=True)

    def __repr__(self):
        return '<User %r>' % self.username


class NotificationTypes(db.Model):
    """Типы уведомлений."""

    id = db.Column(db.Text, primary_key=True)
    name = db.Column(db.Text)
    n_template = db.relationship('TemplateModel',
                                 back_populates='n_type')

    def __repr__(self):
        return self.name


class ActionTypes(db.Model):
    """Типы событий."""

    id = db.Column(db.Text, primary_key=True)
    name = db.Column(db.Text)
    act_template = db.relationship('TemplateModel',
                                   back_populates='act_type')

    def __repr__(self):
        return self.name


class TemplateModel(db.Model):
    """Шаблон уведомления."""

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.Text)
    content = db.Column(db.Text)
    notification_type = db.Column(db.Text, db.ForeignKey(
        'notification_types.id'),
                                  nullable=False)
    action_type = db.Column(db.Text, db.ForeignKey('action_types.id'),
                            nullable=False)
    # Связь необходима для возможности выбирать шаблон при создании задачи на
    # отправку уведомления
    tasks = db.relationship('Tasks', back_populates='template')
    n_type = db.relationship('NotificationTypes',
                             back_populates='n_template')
    act_type = db.relationship('ActionTypes', back_populates='act_template')

    def __repr__(self):
        return self.name


class Tasks(db.Model):
    """Задачи на отправку уведомлений."""

    id = db.Column(db.Integer, primary_key=True)
    template_id = db.Column(db.Integer, db.ForeignKey('template_model.id'),
                            nullable=False)
    subject = db.Column(db.Text)
    template = db.relationship('TemplateModel', back_populates='tasks')
    variables = db.Column(db.Text)
    users = db.Column(db.Text)

    def as_dict(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}
