from flask import Blueprint
from flask_pydantic import validate
from sqlalchemy import and_

from libs import getLogger
from models import Contact
from dto import ContactQueryDTO, ContactSearchQueryDTO
from mappers import ContactMapper

contact_bp = Blueprint('contact', __name__)
_logger = getLogger('CONTACT')


@contact_bp.route('/contacts', methods=['GET'])
@validate(query=ContactQueryDTO)
def get_contact(query: ContactQueryDTO):
    _logger.info(f'GET /contacts, args: {query.model_dump()}')

    pagination = Contact.query.paginate(
        page=query.page,
        per_page=query.page_size,
        error_out=False
    )
    results = [
        ContactMapper.model_to_dict(contact)
        for contact in pagination.items
    ]
    return {
        'page': query.page,
        'page_size': query.page_size,
        'total': pagination.total,
        'results': results
    }


@contact_bp.route('/contacts/search', methods=['GET'])
@validate(query=ContactSearchQueryDTO)
def search_contact(query: ContactSearchQueryDTO):
    _logger.info(f'GET /contacts/search, args: {query.model_dump()}')

    # Parse filters
    filters = []
    if query.first_name:
        filters.append(Contact.first_name.ilike(f"%{query.first_name}%"))
    if query.last_name:
        filters.append(Contact.last_name.ilike(f"%{query.last_name}%"))
    if query.email:
        filters.append(Contact.email.ilike(f"%{query.email}%"))
    base_query = Contact.query
    
    # Apply all filters
    if filters:
        base_query = base_query.filter(and_(*filters))
    
    # return result
    results = base_query.all()
    return {
        "count": len(results),
        "results": [
            ContactMapper.model_to_dict(contact)
            for contact in results
        ]
    }