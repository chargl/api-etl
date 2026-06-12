from flask import Blueprint
from sqlalchemy import func

from config import DB
from models import Contact
from libs import getLogger


stats_bp = Blueprint("stats", __name__)

_logger = getLogger('STATS')


@stats_bp.route("/stats", methods=["GET"])
def stats():
    """
    use a single request to get both counts: distinct companies and all external_ids
    """
    _logger.info('GET /stats')
    result = DB.session.query(
        func.count(Contact.external_id),
        func.count(func.distinct(Contact.company))
    ).one()

    return {
        'total_contacts': result[0],
        'companies': result[1]
    }