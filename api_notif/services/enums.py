from enum import Enum

class ActionType(Enum):
    REGISTRATION = 'registration'
    MANAGER = 'manager'
    WEEKLY_FILMS = 'weekly_films'

class UserKeyType(Enum):
    EMAIL = 'email'
