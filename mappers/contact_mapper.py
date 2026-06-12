from models import Contact
from dto.contact_dto import ContactDTO

class ContactMapper:

    @staticmethod
    def model_to_dto(model: Contact):
        return ContactDTO.model_validate(model)

    @staticmethod
    def model_to_dict(model: Contact):
        return ContactDTO.model_validate(model).model_dump()
    
    @staticmethod
    def dto_to_model(dto: ContactDTO):
        model = Contact()
        model.external_id = dto.external_id
        model.email = dto.email
        model.first_name = dto.first_name
        model.last_name = dto.last_name
        model.company = dto.company
        model.created_at = dto.created_at
        return model