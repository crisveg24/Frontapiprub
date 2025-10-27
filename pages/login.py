"""
Página de Login
"""
import streamlit as st
from services.api_client import api_client
from utils.helpers import show_error, show_success, validate_username
from config.logger import setup_logger

logger = setup_logger(__name__)


def render_login_page():
    """Renderiza la página de login con diseño moderno"""
    logger.info("Renderizando página de login")
    
    # Header simple
    st.markdown("""
        <div style='text-align: center; padding: 1rem 0 2rem 0;'>
            <div style='font-size: 3.5rem; margin-bottom: 1rem;'>🔐</div>
            <h1 style='margin-bottom: 0.5rem;'>Bienvenido</h1>
            <p style='color: rgba(255, 255, 255, 0.7);'>Inicia sesión para continuar</p>
        </div>
    """, unsafe_allow_html=True)
    
    # Formulario de login
    with st.form("login_form", clear_on_submit=False):
        username = st.text_input(
            "Usuario",
            placeholder="Ingresa tu usuario",
            key="login_username"
        )
        
        password = st.text_input(
            "Contraseña",
            type="password",
            placeholder="Ingresa tu contraseña",
            key="login_password"
        )
        
        st.markdown("<div style='height: 1rem;'></div>", unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            submit_button = st.form_submit_button(
                "Ingresar",
                use_container_width=True,
                type="primary"
            )
        
        with col2:
            register_button = st.form_submit_button(
                "Crear Cuenta",
                use_container_width=True
            )
    
    # Procesar login
    if submit_button:
        if not username or not password:
            show_error("Por favor completa todos los campos")
        else:
            is_valid, error_msg = validate_username(username)
            if not is_valid:
                show_error(error_msg)
            else:
                with st.spinner("Iniciando sesión..."):
                    success, data, error = api_client.login_user(username, password)
                    
                    if success:
                        token = data.get('access_token') or data.get('token')
                        
                        if token:
                            st.session_state.authenticated = True
                            st.session_state.token = token
                            st.session_state.username = username
                            st.session_state.page = 'dashboard'
                            
                            show_success(f"¡Bienvenido {username}!")
                            st.rerun()
                        else:
                            show_error("Error al procesar el token")
                    else:
                        error_message = error or "Credenciales incorrectas"
                        show_error(f"{error_message}")
    
    if register_button:
        st.session_state.page = 'register'
        st.rerun()
    
    # Footer
    st.markdown("""
        <div style='text-align: center; padding: 2rem 0 0.5rem 0;'>
            <p style='color: rgba(255, 255, 255, 0.4); font-size: 0.85rem;'>
                FlaskAPI Frontend © 2025
            </p>
        </div>
    """, unsafe_allow_html=True)
