from .mongo_rep import template_collection
from api.v1.utils.schemas import TemplateCreate

async def save_template(template_data: TemplateCreate):
    template_dict = template_data.dict()
    new_template = await template_collection.insert_one(template_dict)
    return new_template
