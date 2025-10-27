"""
Página de Registro
"""
import streamlit as st
from services.api_client import api_client
from utils.helpers import (
    show_error,
    show_success,
    validate_email,
    validate_password,
    validate_username
)
from config.logger import setup_logger

logger = setup_logger(__name__)


def render_register_page():
    """Renderiza la página de registro con diseño moderno"""
    logger.info("Renderizando página de registro")
    
    # Header simple
    st.markdown("""
        <div style='text-align: center; padding: 1rem 0 2rem 0;'>
            <div style='font-size: 3.5rem; margin-bottom: 1rem;'>✨</div>
            <h1 style='margin-bottom: 0.5rem;'>Crear Cuenta</h1>
            <p style='color: rgba(255, 255, 255, 0.7);'>Únete a nuestra comunidad</p>
        </div>
    """, unsafe_allow_html=True)
    
    # Formulario de registro
    with st.form("register_form", clear_on_submit=False):
        username = st.text_input(
            "Usuario",
            placeholder="Elige un nombre de usuario",
            key="register_username"
        )
        
        email = st.text_input(
            "Email",
            placeholder="tu.email@ejemplo.com",
            key="register_email"
        )
        
        password = st.text_input(
            "Contraseña",
            type="password",
            placeholder="Mínimo 6 caracteres",
            key="register_password"
        )
        
        password_confirm = st.text_input(
            "Confirmar Contraseña",
            type="password",
            placeholder="Repite tu contraseña",
            key="register_password_confirm"
        )
        
        st.markdown("<div style='height: 1rem;'></div>", unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            submit_button = st.form_submit_button(
                "Registrarse",
                use_container_width=True,
                type="primary"
            )
        
        with col2:
            back_button = st.form_submit_button(
                "Volver",
                use_container_width=True
            )
    
    # Procesar registro
    if submit_button:
        if not username or not email or not password or not password_confirm:
            show_error("Por favor completa todos los campos")
        elif password != password_confirm:
            show_error("Las contraseñas no coinciden")
        else:
            is_valid_user, error_user = validate_username(username)
            if not is_valid_user:
                show_error(f"{error_user}")
            elif not validate_email(email):
                show_error("El formato del email no es válido")
            else:
                is_valid_pass, error_pass = validate_password(password)
                if not is_valid_pass:
                    show_error(f"{error_pass}")
                else:
                    with st.spinner("Registrando usuario..."):
                        success, data, error = api_client.register_user(
                            username=username,
                            email=email,
                            password=password
                        )
                        
                        if success:
                            show_success(f"¡Usuario {username} registrado!")
                            st.balloons()
                            
                            import time
                            time.sleep(1)
                            st.session_state.page = 'login'
                            st.rerun()
                        else:
                            error_message = error or "No se pudo completar el registro"
                            show_error(f"{error_message}")
    
    if back_button:
        st.session_state.page = 'login'
        st.rerun()
    
    # Footer
    st.markdown("""
        <div style='text-align: center; padding: 2rem 0 0.5rem 0;'>
            <p style='color: rgba(255, 255, 255, 0.4); font-size: 0.85rem;'>
                FlaskAPI Frontend © 2025
            </p>
        </div>
    """, unsafe_allow_html=True)
