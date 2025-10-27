"""
Utilidades para la aplicación
"""
import streamlit as st
from typing import Optional
from config.logger import setup_logger

logger = setup_logger(__name__)


def init_session_state():
    """Inicializa el estado de la sesión de Streamlit"""
    if 'authenticated' not in st.session_state:
        st.session_state.authenticated = False
        logger.debug("Estado de autenticación inicializado")
    
    if 'token' not in st.session_state:
        st.session_state.token = None
        logger.debug("Token inicializado")
    
    if 'username' not in st.session_state:
        st.session_state.username = None
        logger.debug("Username inicializado")
    
    if 'page' not in st.session_state:
        st.session_state.page = 'login'
        logger.debug("Página inicial establecida: login")


def logout():
    """Cierra la sesión del usuario"""
    logger.info(f"Usuario {st.session_state.get('username')} cerrando sesión")
    st.session_state.authenticated = False
    st.session_state.token = None
    st.session_state.username = None
    st.session_state.page = 'login'


def show_error(message: str, icon: str = "🚨"):
    """
    Muestra un mensaje de error amigable
    
    Args:
        message: Mensaje de error
        icon: Icono a mostrar
    """
    logger.error(f"Mostrando error al usuario: {message}")
    st.error(f"{icon} **Error:** {message}", icon="🚨")


def show_success(message: str, icon: str = "✅"):
    """
    Muestra un mensaje de éxito
    
    Args:
        message: Mensaje de éxito
        icon: Icono a mostrar
    """
    logger.info(f"Mostrando éxito al usuario: {message}")
    st.success(f"{icon} {message}", icon="✅")


def show_warning(message: str, icon: str = "⚠️"):
    """
    Muestra un mensaje de advertencia
    
    Args:
        message: Mensaje de advertencia
        icon: Icono a mostrar
    """
    logger.warning(f"Mostrando advertencia al usuario: {message}")
    st.warning(f"{icon} {message}", icon="⚠️")


def show_info(message: str, icon: str = "ℹ️"):
    """
    Muestra un mensaje informativo
    
    Args:
        message: Mensaje informativo
        icon: Icono a mostrar
    """
    logger.info(f"Mostrando info al usuario: {message}")
    st.info(f"{icon} {message}", icon="ℹ️")


def validate_email(email: str) -> bool:
    """
    Valida formato de email
    
    Args:
        email: Email a validar
    
    Returns:
        True si es válido, False en caso contrario
    """
    import re
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    is_valid = bool(re.match(pattern, email))
    logger.debug(f"Validación de email {email}: {is_valid}")
    return is_valid


def validate_password(password: str) -> tuple[bool, Optional[str]]:
    """
    Valida la contraseña
    
    Args:
        password: Contraseña a validar
    
    Returns:
        Tupla (es_válida, mensaje_error)
    """
    if len(password) < 6:
        return False, "La contraseña debe tener al menos 6 caracteres"
    
    return True, None


def validate_username(username: str) -> tuple[bool, Optional[str]]:
    """
    Valida el nombre de usuario
    
    Args:
        username: Username a validar
    
    Returns:
        Tupla (es_válido, mensaje_error)
    """
    if len(username) < 3:
        return False, "El nombre de usuario debe tener al menos 3 caracteres"
    
    if len(username) > 50:
        return False, "El nombre de usuario no puede tener más de 50 caracteres"
    
    import re
    if not re.match(r'^[a-zA-Z0-9_]+$', username):
        return False, "El nombre de usuario solo puede contener letras, números y guiones bajos"
    
    return True, None
