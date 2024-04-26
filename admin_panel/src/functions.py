import json
from admin_panel.models.basic_models import Tasks


def save_users(task_model: Tasks, users: list) -> None:
    """
    Сохранение списка пользователей из csv файла.

    :param task_model: модель задач
    :param users: список пользователей
    :return: None
    """
    from admin_panel.src import db

    task_model.users = json.dumps(users)
    db.session.add(task_model)
    db.session.commit()
