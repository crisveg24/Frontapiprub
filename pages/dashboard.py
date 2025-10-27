"""
Página del Dashboard - Listado de Usuarios
"""
import streamlit as st
from services.api_client import api_client
from utils.helpers import show_error, show_success, show_info, logout
from config.logger import setup_logger

logger = setup_logger(__name__)


def render_dashboard_page():
    """Renderiza el dashboard con listado de usuarios - diseño moderno"""
    logger.info(f"Renderizando dashboard para usuario: {st.session_state.username}")
    
    # Cambiar max-width para el dashboard
    st.markdown("""
        <style>
        .main .block-container {
            max-width: 900px !important;
        }
        </style>
    """, unsafe_allow_html=True)
    
    # Header elegante
    col1, col2 = st.columns([3, 1])
    
    with col1:
        st.markdown(f"""
            <div style='padding: 0.5rem 0 1rem 0;'>
                <h1 style='margin-bottom: 0.3rem; font-size: 2rem;'>Dashboard</h1>
                <p style='color: rgba(255, 255, 255, 0.7); margin: 0; font-size: 0.95rem;'>
                    Hola, <strong>{st.session_state.username}</strong> 👋
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        if st.button("Cerrar Sesión", use_container_width=True, type="secondary"):
            logger.info(f"Usuario {st.session_state.username} cerró sesión")
            logout()
            st.rerun()
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Botón para cargar usuarios
    if st.button("🔄 Cargar Usuarios", use_container_width=True, type="primary"):
        load_users()
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Mostrar usuarios si existen
    if 'users_data' in st.session_state and st.session_state.users_data:
        display_users(st.session_state.users_data)
    else:
        # Mensaje inicial cuando no hay datos
        st.markdown("""
            <div style='
                text-align: center; 
                padding: 3rem 2rem;
                background: rgba(255, 255, 255, 0.05);
                backdrop-filter: blur(10px);
                border-radius: 20px;
                border: 1px solid rgba(255, 255, 255, 0.1);
            '>
                <div style='font-size: 4rem; margin-bottom: 1rem; opacity: 0.6;'>📋</div>
                <h3 style='color: rgba(255, 255, 255, 0.9); margin-bottom: 0.5rem;'>No hay datos cargados</h3>
                <p style='color: rgba(255, 255, 255, 0.6); margin: 0;'>
                    Haz clic en "Cargar Usuarios" para ver el listado
                </p>
            </div>
        """, unsafe_allow_html=True)


def load_users():
    """Carga los usuarios desde la API"""
    logger.info("Cargando usuarios desde la API")
    
    with st.spinner("Cargando usuarios..."):
        token = st.session_state.token
        success, data, error = api_client.get_users(token)
        
        if success:
            users = None
            
            if isinstance(data, list):
                users = data
            elif isinstance(data, dict):
                users = data.get('users') or data.get('data') or [data]
            
            if users:
                st.session_state.users_data = users
                show_success(f"✅ Se cargaron {len(users)} usuario(s)")
                logger.info(f"Se cargaron {len(users)} usuarios correctamente")
            else:
                show_info("No hay usuarios para mostrar")
                st.session_state.users_data = []
        else:
            error_message = error or "Error desconocido"
            show_error(f"No se pudieron cargar los usuarios: {error_message}")
            logger.error(f"Error al cargar usuarios: {error_message}")
            
            if "401" in str(error_message) or "token" in str(error_message).lower():
                show_error("Tu sesión ha expirado. Por favor inicia sesión nuevamente.")
                import time
                time.sleep(2)
                logout()
                st.rerun()


def display_users(users):
    """
    Muestra los usuarios en formato de cards modernas
    
    Args:
        users: Lista de usuarios
    """
    logger.info(f"Mostrando {len(users)} usuarios")
    
    # Estadística con componentes nativos de Streamlit
    st.success(f"**{len(users)}** usuario(s) registrado(s)")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Mostrar usuarios usando componentes nativos
    for user in users:
        username = user.get('username', 'N/A')
        user_id = user.get('id', 'N/A')
        email = user.get('email', 'N/A')
        created = user.get('created_at', user.get('created', 'N/A'))
        
        # Usar contenedor de Streamlit
        with st.container():
            col1, col2 = st.columns([1, 5])
            
            with col1:
                st.markdown("""
                    <div style='
                        width: 50px;
                        height: 50px;
                        background: linear-gradient(135deg, #10B981 0%, #059669 100%);
                        border-radius: 50%;
                        display: flex;
                        align-items: center;
                        justify-content: center;
                        font-size: 1.5rem;
                        margin: 0 auto;
                    '>👤</div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.markdown(f"""
                    <div style='padding: 0.5rem 0;'>
                        <h3 style='color: #10B981; margin: 0 0 0.3rem 0; font-size: 1.1rem;'>{username}</h3>
                        <p style='color: rgba(255, 255, 255, 0.7); margin: 0 0 0.2rem 0; font-size: 0.85rem;'>📧 {email}</p>
                        <p style='color: rgba(255, 255, 255, 0.5); margin: 0; font-size: 0.8rem;'>ID: {user_id} • 📅 {created}</p>
                    </div>
                """, unsafe_allow_html=True)
            
            st.markdown("""
                <div style='
                    height: 1px;
                    background: rgba(255, 255, 255, 0.1);
                    margin: 1rem 0;
                '></div>
            """, unsafe_allow_html=True)
