"""
Logger Configuration Module
Configura el sistema de logging para toda la aplicación
"""
import logging
import os
from pathlib import Path
from logging.handlers import RotatingFileHandler
import colorlog
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

# Crear directorio de logs si no existe
LOGS_DIR = Path("logs")
LOGS_DIR.mkdir(exist_ok=True)

# Configuración desde .env
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()
LOG_FILE = os.getenv("LOG_FILE", "app.log")


def setup_logger(name: str = __name__) -> logging.Logger:
    """
    Configura y retorna un logger con formato colorizado para consola
    y archivo rotativo para persistencia.
    
    Args:
        name: Nombre del logger (usualmente __name__ del módulo)
    
    Returns:
        Logger configurado
    """
    logger = logging.getLogger(name)
    
    # Evitar duplicación de handlers
    if logger.handlers:
        return logger
    
    logger.setLevel(getattr(logging, LOG_LEVEL))
    
    # Formato para consola (con colores)
    console_formatter = colorlog.ColoredFormatter(
        "%(log_color)s%(asctime)s - %(name)s - %(levelname)s - %(message)s%(reset)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        log_colors={
            'DEBUG': 'cyan',
            'INFO': 'green',
            'WARNING': 'yellow',
            'ERROR': 'red',
            'CRITICAL': 'red,bg_white',
        }
    )
    
    # Formato para archivo (sin colores)
    file_formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )
    
    # Handler para consola
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.DEBUG)
    console_handler.setFormatter(console_formatter)
    
    # Handler para archivo con rotación
    file_handler = RotatingFileHandler(
        LOGS_DIR / LOG_FILE,
        maxBytes=10*1024*1024,  # 10MB
        backupCount=5,
        encoding='utf-8'
    )
    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(file_formatter)
    
    # Agregar handlers
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)
    
    return logger


# Logger global para el módulo
logger = setup_logger(__name__)
