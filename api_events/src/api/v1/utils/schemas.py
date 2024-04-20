from typing import List, Optional
from pydantic import BaseModel, EmailStr

class TemplateCreate(BaseModel):
    template_id: str
    notif_type: str  # 'email', 'sms', etc.
    action_type: str  # 'manager', 'scheduler', 'service'
    subject: str
    content: str

class NotificationCreate(BaseModel):
    template_id: str
    subject: str
    recipients: List[EmailStr]  # Список получателей

class NotificationOut(BaseModel):
    id: str
    status: str
