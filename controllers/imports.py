from flask import Blueprint, request, jsonify
from pydantic import ValidationError
from time import perf_counter
from sqlalchemy.dialects.postgresql import insert

from libs import getLogger, chunks
from config import DB
from models import Contact
from dto import ContactDTO
from services import ContactService

imports_bp = Blueprint('import', __name__)
_logger = getLogger('IMPORT')


@imports_bp.route('/import', methods=['POST'])
def import_contact():
    """
    Batch import
    """
    start_time = perf_counter()
    _logger.info('POST /import')
    _logger.info('Import operation started')
    
    # bypass flask pydantic to keep the list format. The other solution i had found was to ask for a json {'items': [...]}
    # use directly pydantic to validate the input
    try:
        data = [ContactDTO(**x) for x in request.get_json()]
    except ValidationError as e:
        return jsonify({
            "status": "error",
            "message": "Validation error",
            "errors": [
                {
                    "field": err.get("loc"),
                    "message": err.get("msg"),
                    "type": err.get("type")
                }
                for err in e.errors()
            ]
        }), 400
    # Upsert
    rows = {
        dto.external_id : dto.model_dump() for dto in data
    }
    total_upsert = ContactService.upsert(rows)

    # return batch execution data
    end_time = perf_counter()
    length = end_time - start_time
    length = '{:.6f}'.format(length)
    _logger.info(f'{total_upsert} rows imported successfully in {length}s')
    return {
        'status': 'données importées',
        'operation_length': f'{length}s',
        'upserted': total_upsert
    }
