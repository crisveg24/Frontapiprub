"""
Componentes adicionales para mejorar la UI
"""
import streamlit as st


def render_loading_animation():
    """Renderiza una animación de carga moderna"""
    st.markdown("""
        <div class="loading-container">
            <div class="loader">
                <div class="circle"></div>
                <div class="circle"></div>
                <div class="circle"></div>
            </div>
            <p class="loading-text">Cargando...</p>
        </div>
        
        <style>
        .loading-container {
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            padding: 3rem 0;
        }
        
        .loader {
            display: flex;
            gap: 12px;
        }
        
        .circle {
            width: 15px;
            height: 15px;
            border-radius: 50%;
            background: linear-gradient(135deg, #10B981 0%, #059669 100%);
            animation: bounce 1.4s infinite ease-in-out both;
            box-shadow: 0 0 20px rgba(16, 185, 129, 0.5);
        }
        
        .circle:nth-child(1) {
            animation-delay: -0.32s;
        }
        
        .circle:nth-child(2) {
            animation-delay: -0.16s;
        }
        
        @keyframes bounce {
            0%, 80%, 100% {
                transform: scale(0);
                opacity: 0.5;
            }
            40% {
                transform: scale(1);
                opacity: 1;
            }
        }
        
        .loading-text {
            color: rgba(255, 255, 255, 0.7);
            margin-top: 1.5rem;
            font-size: 0.95rem;
            font-weight: 500;
            letter-spacing: 1px;
        }
        </style>
    """, unsafe_allow_html=True)


def render_skeleton_card():
    """Renderiza un skeleton loader para cards"""
    st.markdown("""
        <div class="skeleton-card">
            <div class="skeleton-avatar"></div>
            <div class="skeleton-content">
                <div class="skeleton-line skeleton-title"></div>
                <div class="skeleton-line skeleton-subtitle"></div>
                <div class="skeleton-line skeleton-text"></div>
            </div>
        </div>
        
        <style>
        .skeleton-card {
            background: rgba(255, 255, 255, 0.05);
            backdrop-filter: blur(10px);
            border-radius: 20px;
            border: 1px solid rgba(255, 255, 255, 0.1);
            padding: 1.5rem;
            margin-bottom: 1rem;
            display: flex;
            gap: 1.5rem;
            animation: pulse 1.5s ease-in-out infinite;
        }
        
        .skeleton-avatar {
            width: 60px;
            height: 60px;
            border-radius: 50%;
            background: linear-gradient(90deg, 
                rgba(255, 255, 255, 0.05) 0%, 
                rgba(255, 255, 255, 0.1) 50%, 
                rgba(255, 255, 255, 0.05) 100%);
            background-size: 200% 100%;
            animation: shimmer 1.5s infinite;
        }
        
        .skeleton-content {
            flex: 1;
            display: flex;
            flex-direction: column;
            gap: 0.5rem;
        }
        
        .skeleton-line {
            height: 12px;
            border-radius: 6px;
            background: linear-gradient(90deg, 
                rgba(255, 255, 255, 0.05) 0%, 
                rgba(255, 255, 255, 0.1) 50%, 
                rgba(255, 255, 255, 0.05) 100%);
            background-size: 200% 100%;
            animation: shimmer 1.5s infinite;
        }
        
        .skeleton-title {
            width: 40%;
            height: 16px;
        }
        
        .skeleton-subtitle {
            width: 60%;
        }
        
        .skeleton-text {
            width: 30%;
        }
        
        @keyframes shimmer {
            0% {
                background-position: -200% 0;
            }
            100% {
                background-position: 200% 0;
            }
        }
        </style>
    """, unsafe_allow_html=True)


def render_success_animation():
    """Renderiza una animación de éxito"""
    st.markdown("""
        <div class="success-animation">
            <div class="checkmark-circle">
                <div class="checkmark"></div>
            </div>
        </div>
        
        <style>
        .success-animation {
            display: flex;
            justify-content: center;
            padding: 2rem 0;
        }
        
        .checkmark-circle {
            width: 80px;
            height: 80px;
            border-radius: 50%;
            background: linear-gradient(135deg, #10B981 0%, #059669 100%);
            display: flex;
            align-items: center;
            justify-content: center;
            animation: scaleIn 0.5s cubic-bezier(0.175, 0.885, 0.32, 1.275);
            box-shadow: 0 0 40px rgba(16, 185, 129, 0.6);
        }
        
        .checkmark {
            width: 30px;
            height: 50px;
            border: solid white;
            border-width: 0 5px 5px 0;
            transform: rotate(45deg);
            animation: checkmark 0.8s ease 0.3s both;
        }
        
        @keyframes scaleIn {
            from {
                transform: scale(0);
                opacity: 0;
            }
            to {
                transform: scale(1);
                opacity: 1;
            }
        }
        
        @keyframes checkmark {
            0% {
                height: 0;
                width: 0;
                opacity: 0;
            }
            20% {
                height: 0;
                width: 30px;
                opacity: 1;
            }
            40% {
                height: 50px;
                width: 30px;
                opacity: 1;
            }
            100% {
                height: 50px;
                width: 30px;
                opacity: 1;
            }
        }
        </style>
    """, unsafe_allow_html=True)


def render_particle_background():
    """Renderiza un fondo animado con partículas usando CSS puro"""
    st.markdown("""
        <div class="particle-bg">
            <div class="particle p1"></div>
            <div class="particle p2"></div>
            <div class="particle p3"></div>
            <div class="particle p4"></div>
            <div class="particle p5"></div>
        </div>
        
        <style>
        .particle-bg {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            pointer-events: none;
            z-index: 0;
            overflow: hidden;
        }
        
        .particle {
            position: absolute;
            border-radius: 50%;
            background: radial-gradient(circle, rgba(16, 185, 129, 0.3) 0%, transparent 70%);
            animation: float 20s infinite ease-in-out;
        }
        
        .p1 {
            width: 300px;
            height: 300px;
            top: 10%;
            left: 10%;
            animation-delay: 0s;
        }
        
        .p2 {
            width: 200px;
            height: 200px;
            top: 60%;
            right: 20%;
            animation-delay: -5s;
        }
        
        .p3 {
            width: 250px;
            height: 250px;
            bottom: 10%;
            left: 30%;
            animation-delay: -10s;
        }
        
        .p4 {
            width: 180px;
            height: 180px;
            top: 30%;
            right: 10%;
            animation-delay: -15s;
        }
        
        .p5 {
            width: 220px;
            height: 220px;
            bottom: 30%;
            left: 50%;
            animation-delay: -3s;
        }
        
        @keyframes float {
            0%, 100% {
                transform: translate(0, 0) scale(1);
                opacity: 0.3;
            }
            25% {
                transform: translate(30px, -30px) scale(1.1);
                opacity: 0.5;
            }
            50% {
                transform: translate(-20px, 20px) scale(0.9);
                opacity: 0.4;
            }
            75% {
                transform: translate(20px, 30px) scale(1.05);
                opacity: 0.6;
            }
        }
        </style>
    """, unsafe_allow_html=True)
