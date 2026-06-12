from os import getenv
from exceptions import ConfigException

DATABASE_SERVER = getenv('DATABASE_SERVER')
DATABASE_PORT = getenv('DATABASE_PORT', '5432')
DATABASE_DB = getenv('DATABASE_DB')
DATABASE_USER = getenv('DATABASE_USER')
DATABASE_PASSWORD = getenv('DATABASE_PASSWORD')
LOG_LEVEL = getenv('LOG_LEVEL', 'INFO')
CHUNK_SIZE = getenv('CHUNK_SIZE', '100')

def __validate():
    if DATABASE_SERVER == '':
        raise ConfigException('DATABASE_SERVER value missing')

    try:
        int(DATABASE_PORT)
    except ValueError:
        raise ConfigException(f'DATABASE_PORT value: {DATABASE_PORT} cannot be parsed into an integer') from ValueError
    
    if DATABASE_DB == '':
        raise ConfigException('DATABASE_DB value missing')

    if DATABASE_USER == '':
        raise ConfigException('DATABASE_USER value missing')

    if DATABASE_PASSWORD == '':
        raise ConfigException('DATABASE_PASSWORD value missing')

    if LOG_LEVEL not in ('INFO', 'DEBUG', 'WARN', 'CRITICAL'):
        raise ConfigException('DATABASE_DB value missing')
    
    try:
        int(CHUNK_SIZE)
    except ValueError:
        raise ConfigException(f'CHUNK_SIZE value: {CHUNK_SIZE} cannot be parsed into an integer') from ValueError


__validate()
CHUNK_SIZE = int(CHUNK_SIZE)