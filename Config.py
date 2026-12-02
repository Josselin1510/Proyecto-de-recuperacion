import os
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    MYSQL_HOST = os.getenv('MYSQL_HOST')
    MYSQL_USER = os.getenv('MYSQL_USER')
    MYSQL_PASSWORD = os.getenv('MYSQL_PASSWORD')
    MYSQL_DB = os.getenv('MYSQL_DB')
    MYSQL_PORT = int(os.getenv('MYSQL_PORT', 3306))
    MYSQL_CURSORCLASS = 'DictCursor'

    # Configuración SSL para Aiven (funciona en Render y en local)
    
    CA_PATH = "/etc/secrets/ca.pem" if os.path.exists("/etc/secrets/ca.pem") else os.path.join(BASE_DIR, "ca.pem")

    MYSQL_CUSTOM_OPTIONS = {
        "ssl": {
            "ca": CA_PATH
        }
    }