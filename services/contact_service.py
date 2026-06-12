from sqlalchemy.dialects.postgresql import insert

from libs import getLogger, chunks
from config import DB, CHUNK_SIZE
from models import Contact

_logger = getLogger('CONTACT SERVICE')


class ContactService:

    @staticmethod
    def upsert(rows: dict):
        total_upsert = 0
        chunk_number = 1
        row_list = list(rows.values())
        statement = insert(Contact)
        
        
        for chunk in chunks(row_list, CHUNK_SIZE):
            # Clean up chunk
            emails = [r["email"] for r in chunk]
            existing = {
                email: external_id
                for external_id, email in (
                    DB.session.query(Contact.external_id, Contact.email)
                    .filter(Contact.email.in_(emails))
                    .all()
                )
            }
            
            emails_in_chunk = set()
            clean_chunk = []
            for row in chunk:
                contact = existing.get(row["email"])
                if contact and contact != row["external_id"]:
                    _logger.warning(f'Skipping row: email {row["email"]} from external_id {row["external_id"]} already linked to external_id {contact}')
                    continue
                
                if row['email'] in emails_in_chunk:
                    _logger.warning(f'Skipping row: email {row["email"]} appears more than once in chunk')
                    continue
                emails_in_chunk.add(row['email'])
                clean_chunk.append(row)
            
            # Attempt to upsert, and rollback the last transaction if any problem occurs
            try:
                sql = (
                    statement.values(clean_chunk)
                    .on_conflict_do_update(
                        index_elements=['external_id'],
                        set_={
                            'email': statement.excluded.email,
                            'first_name': statement.excluded.first_name,
                            'last_name': statement.excluded.last_name,
                            'company': statement.excluded.company
                        }
                    )
                    .returning(Contact.external_id)
                )
                result = DB.session.execute(sql)
                DB.session.commit()
                batch_count = len(result.all())
                total_upsert += batch_count
                _logger.debug(f'Upserted {batch_count} contacts from chunk {chunk_number}')
                chunk_number += 1
            
            except Exception as e:
                DB.session.rollback()
                _logger.error(f'error on import for chunk {chunk_number}: {str(e)}')
                chunk_number += 1
        
        return total_upsert