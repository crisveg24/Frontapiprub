"""
Frontend de FlaskAPI
Aplicación web para consumir la API Flask con autenticación JWT
"""
import streamlit as st
from dotenv import load_dotenv
from config.logger import setup_logger
from utils.helpers import init_session_state
from pages import render_login_page, render_register_page, render_dashboard_page

# Cargar variables de entorno
load_dotenv()

# Configurar logger
logger = setup_logger(__name__)

# Configuración de la página de Streamlit
st.set_page_config(
    page_title="FlaskAPI Frontend",
    page_icon="🚀",
    layout="centered",
    initial_sidebar_state="expanded",
    menu_items=None
)

# Estilos CSS modernos con animaciones mejoradas
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap');
    
    :root {
        --primary: #10B981;
        --primary-dark: #059669;
        --bg-dark: #0F172A;
    }
    
    * {
        font-family: 'Poppins', sans-serif;
    }
    
    /* Fondo base con gradiente animado */
    .stApp {
        background: linear-gradient(135deg, #0a0e27 0%, #0f1419 25%, #064e3b 50%, #0a1f1f 75%, #0a0e27 100%);
        background-size: 400% 400%;
        animation: megaGradient 20s ease infinite;
        position: relative;
        overflow-x: hidden;
        min-height: 100vh;
    }
    
    @keyframes megaGradient {
        0% { background-position: 0% 50%; }
        25% { background-position: 50% 80%; }
        50% { background-position: 100% 50%; }
        75% { background-position: 50% 20%; }
        100% { background-position: 0% 50%; }
    }
    
    /* Capa 1: Ondas de luz */
    .stApp::before {
        content: '';
        position: fixed;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: 
            radial-gradient(ellipse at 30% 40%, rgba(16, 185, 129, 0.15) 0%, transparent 50%),
            radial-gradient(ellipse at 70% 60%, rgba(5, 150, 105, 0.12) 0%, transparent 50%),
            radial-gradient(ellipse at 50% 80%, rgba(16, 185, 129, 0.08) 0%, transparent 40%);
        animation: waveMotion 25s ease-in-out infinite;
        pointer-events: none;
        z-index: 0;
    }
    
    @keyframes waveMotion {
        0%, 100% { 
            transform: translate(0, 0) rotate(0deg) scale(1);
            opacity: 0.6;
        }
        33% { 
            transform: translate(-5%, 5%) rotate(10deg) scale(1.05);
            opacity: 0.8;
        }
        66% { 
            transform: translate(5%, -5%) rotate(-10deg) scale(0.95);
            opacity: 0.7;
        }
    }
    
    /* Capa 2: Partículas flotantes múltiples */
    .stApp::after {
        content: '';
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background-image: 
            radial-gradient(circle at 15% 25%, rgba(16, 185, 129, 0.12) 0%, transparent 25%),
            radial-gradient(circle at 85% 75%, rgba(5, 150, 105, 0.1) 0%, transparent 30%),
            radial-gradient(circle at 50% 50%, rgba(6, 78, 59, 0.08) 0%, transparent 35%),
            radial-gradient(circle at 35% 85%, rgba(16, 185, 129, 0.09) 0%, transparent 28%),
            radial-gradient(circle at 65% 15%, rgba(5, 150, 105, 0.11) 0%, transparent 32%);
        animation: floatingParticles 30s ease-in-out infinite;
        pointer-events: none;
        z-index: 1;
    }
    
    @keyframes floatingParticles {
        0%, 100% { 
            transform: translate(0, 0) scale(1);
            opacity: 0.5;
        }
        20% { 
            transform: translate(3%, -3%) scale(1.08);
            opacity: 0.7;
        }
        40% { 
            transform: translate(-2%, 4%) scale(0.95);
            opacity: 0.6;
        }
        60% { 
            transform: translate(4%, 2%) scale(1.05);
            opacity: 0.8;
        }
        80% { 
            transform: translate(-3%, -2%) scale(0.98);
            opacity: 0.65;
        }
    }
    
    .main .block-container {
        padding: 2rem 1rem;
        max-width: 480px;
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(20px);
        position: relative;
        z-index: 10;
        border-radius: 30px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4);
        margin: 3rem auto;
    }
    
    h1 {
        color: #10B981 !important;
        font-weight: 700 !important;
        text-align: center !important;
        margin-bottom: 1.5rem !important;
    }
    
    h2, h3 {
        color: #34D399 !important;
        font-weight: 600 !important;
    }
    
    p {
        color: rgba(255, 255, 255, 0.8) !important;
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #10B981 0%, #059669 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 16px !important;
        padding: 0.9rem 2rem !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 15px rgba(16, 185, 129, 0.3) !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(16, 185, 129, 0.5) !important;
    }
    
    .stButton > button[kind="secondary"] {
        background: rgba(255, 255, 255, 0.1) !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
    }
    
    .stTextInput > div > div > input {
        background: rgba(255, 255, 255, 0.08) !important;
        backdrop-filter: blur(10px) !important;
        border: 2px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 14px !important;
        padding: 0.9rem 1.2rem !important;
        color: white !important;
        transition: all 0.3s ease !important;
    }
    
    .stTextInput > div > div > input::placeholder {
        color: rgba(255, 255, 255, 0.5) !important;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #10B981 !important;
        box-shadow: 0 0 0 3px rgba(16, 185, 129, 0.2) !important;
    }
    
    .stTextInput > label {
        color: rgba(255, 255, 255, 0.9) !important;
        font-weight: 600 !important;
        margin-bottom: 0.5rem !important;
    }
    
    .stSuccess {
        background: rgba(16, 185, 129, 0.15) !important;
        backdrop-filter: blur(10px) !important;
        border-radius: 12px !important;
        border-left: 4px solid #10B981 !important;
    }
    
    .stError {
        background: rgba(239, 68, 68, 0.15) !important;
        backdrop-filter: blur(10px) !important;
        border-radius: 12px !important;
        border-left: 4px solid #EF4444 !important;
    }
    
    .stInfo {
        background: rgba(59, 130, 246, 0.15) !important;
        backdrop-filter: blur(10px) !important;
        border-radius: 12px !important;
        border-left: 4px solid #3B82F6 !important;
    }
    
    .stForm {
        background: rgba(255, 255, 255, 0.03) !important;
        padding: 1.5rem !important;
        border-radius: 20px !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
    }
    
    hr {
        border: none !important;
        height: 1px !important;
        background: rgba(255, 255, 255, 0.1) !important;
        margin: 2rem 0 !important;
    }
    
    ::-webkit-scrollbar {
        width: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: rgba(255, 255, 255, 0.05);
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, #10B981 0%, #059669 100%);
        border-radius: 10px;
    }
    
    @media (max-width: 768px) {
        .main .block-container {
            max-width: 95%;
            margin: 1.5rem auto;
        }
    }
    
    /* Sidebar mejorado con animación */
    section[data-testid="stSidebar"] {
        background: rgba(10, 14, 39, 0.95) !important;
        backdrop-filter: blur(20px);
        border-right: 2px solid rgba(16, 185, 129, 0.3);
        position: relative;
        z-index: 100;
        box-shadow: 5px 0 30px rgba(16, 185, 129, 0.1);
    }
    
    section[data-testid="stSidebar"]::before {
        content: '';
        position: absolute;
        top: 0;
        right: 0;
        width: 2px;
        height: 100%;
        background: linear-gradient(180deg, 
            transparent 0%, 
            rgba(16, 185, 129, 0.5) 50%, 
            transparent 100%);
        animation: borderGlow 3s ease-in-out infinite;
    }
    
    @keyframes borderGlow {
        0%, 100% { opacity: 0.3; }
        50% { opacity: 1; }
    }
    
    section[data-testid="stSidebar"] .stButton button {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.08) 0%, rgba(5, 150, 105, 0.12) 100%) !important;
        color: #10B981 !important;
        border: 1px solid rgba(16, 185, 129, 0.3) !important;
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        margin-bottom: 0.5rem;
        position: relative;
        overflow: hidden;
    }
    
    section[data-testid="stSidebar"] .stButton button::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(16, 185, 129, 0.3), transparent);
        transition: left 0.5s;
    }
    
    section[data-testid="stSidebar"] .stButton button:hover::before {
        left: 100%;
    }
    
    section[data-testid="stSidebar"] .stButton button:hover {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.15) 0%, rgba(5, 150, 105, 0.25) 100%) !important;
        border-color: #10B981 !important;
        transform: translateX(8px) scale(1.02);
        box-shadow: 
            0 0 20px rgba(16, 185, 129, 0.4),
            inset 0 0 15px rgba(16, 185, 129, 0.1);
    }
    
    /* Brillo central pulsante mejorado */
    .main::before {
        content: '';
        position: fixed;
        top: 50%;
        left: 50%;
        width: 1000px;
        height: 1000px;
        background: radial-gradient(
            circle, 
            rgba(16, 185, 129, 0.2) 0%, 
            rgba(16, 185, 129, 0.1) 30%,
            rgba(5, 150, 105, 0.05) 50%,
            transparent 70%
        );
        border-radius: 50%;
        transform: translate(-50%, -50%);
        animation: megaPulse 10s ease-in-out infinite;
        pointer-events: none;
        z-index: 2;
        filter: blur(40px);
    }
    
    @keyframes megaPulse {
        0%, 100% { 
            opacity: 0.3; 
            transform: translate(-50%, -50%) scale(0.7) rotate(0deg);
        }
        33% { 
            opacity: 0.6; 
            transform: translate(-50%, -50%) scale(1.1) rotate(120deg);
        }
        66% { 
            opacity: 0.5; 
            transform: translate(-50%, -50%) scale(0.9) rotate(240deg);
        }
    }
    
    /* Destellos aleatorios */
    h1::after, h2::after {
        content: '';
        position: absolute;
        top: 50%;
        left: 0;
        width: 100%;
        height: 2px;
        background: linear-gradient(90deg, transparent, #10B981, transparent);
        animation: shimmer 3s ease-in-out infinite;
        opacity: 0;
    }
    
    @keyframes shimmer {
        0%, 100% { opacity: 0; transform: translateX(-100%); }
        50% { opacity: 0.5; transform: translateX(100%); }
    }
    
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    </style>
""", unsafe_allow_html=True)


def main():
    """Función principal de la aplicación"""
    logger.info("Iniciando aplicación")
    
    # Inicializar estado de sesión
    init_session_state()
    
    # Sidebar para navegación
    with st.sidebar:
        st.markdown("### 🚀 Navegación")
        
        if st.session_state.get('authenticated', False):
            st.success(f"👤 {st.session_state.get('username', 'Usuario')}")
            
            if st.button("📊 Dashboard", use_container_width=True, key="nav_dashboard"):
                st.session_state.page = 'dashboard'
                st.rerun()
            
            if st.button("🚪 Cerrar Sesión", use_container_width=True, key="nav_logout"):
                # Limpiar sesión
                st.session_state.authenticated = False
                st.session_state.token = None
                st.session_state.username = None
                st.session_state.page = 'login'
                logger.info("Sesión cerrada")
                st.rerun()
        else:
            if st.button("🔐 Iniciar Sesión", use_container_width=True, key="nav_login"):
                st.session_state.page = 'login'
                st.rerun()
            
            if st.button("📝 Registrarse", use_container_width=True, key="nav_register"):
                st.session_state.page = 'register'
                st.rerun()
    
    # Lógica de navegación
    if st.session_state.get('authenticated', False):
        logger.info("Usuario autenticado, mostrando dashboard")
        render_dashboard_page()
    else:
        # Mostrar página según selección
        page = st.session_state.get('page', 'login')
        logger.info(f"Renderizando página: {page}")
        
        if page == 'login':
            render_login_page()
        elif page == 'register':
            render_register_page()
        else:
            render_login_page()


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        logger.critical(f"Error crítico en la aplicación: {e}", exc_info=True)
        st.error("❌ Ha ocurrido un error crítico. Por favor recarga la página.")
        st.exception(e)
