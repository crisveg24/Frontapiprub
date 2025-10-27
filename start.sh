#!/bin/bash
# Script de inicio para el frontend de FlaskAPI

echo "🚀 Iniciando Frontend de FlaskAPI..."
echo ""

# Verificar si existe el entorno virtual
if [ ! -d ".venv" ]; then
    echo "📦 Creando entorno virtual..."
    python3 -m venv .venv
fi

# Activar entorno virtual
echo "🔧 Activando entorno virtual..."
source .venv/bin/activate

# Instalar/actualizar dependencias
echo "📥 Instalando dependencias..."
pip install -r requirements.txt > /dev/null 2>&1

# Verificar archivo .env
if [ ! -f ".env" ]; then
    echo "⚠️  Archivo .env no encontrado. Copiando desde .env.example..."
    cp .env.example .env
    echo "✅ Archivo .env creado. Por favor configura tus variables de entorno."
fi

echo ""
echo "✨ Iniciando aplicación Streamlit..."
echo "🌐 La aplicación se abrirá en tu navegador"
echo ""

# Ejecutar Streamlit
streamlit run app.py
