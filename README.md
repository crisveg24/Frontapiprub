# 🚀 Frontend FlaskAPI

<div align="center">

![Python](https://img.shields.io/badge/Python-3.12+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.39.0-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

**Frontend web moderno y responsive para consumir la API Flask con autenticación JWT**

[Características](#-características) • [Instalación](#-instalación) • [Uso](#-uso) • [Arquitectura](#-arquitectura) • [API](#-api-endpoints)

</div>

---

## 📋 Descripción

Este proyecto es un **frontend completo** desarrollado en Python usando **Streamlit** para consumir la [FlaskAPIExample](https://github.com/afmirandad/FlaskAPIExample). Proporciona una interfaz web intuitiva y amigable para:

- 🔐 **Autenticación de usuarios** (Login/Registro)
- 👥 **Gestión de usuarios** (Listado protegido con JWT)
- 🎨 **Diseño moderno** con colores degradados verdes a negros
- 📱 **100% Responsive** - funciona en todos los dispositivos
- 🚨 **Manejo inteligente de errores** con mensajes amigables
- 📊 **Logging completo** para debugging y monitoreo

---

## ✨ Características

### 🔒 Autenticación y Seguridad
- ✅ Sistema de login con validación de credenciales
- ✅ Registro de nuevos usuarios con validaciones robustas
- ✅ Gestión de tokens JWT para sesiones seguras
- ✅ Redirección automática al login en caso de errores de autenticación
- ✅ Variables de entorno para almacenar secretos

### 🎨 Diseño y UX
- ✅ Interfaz moderna con gradientes verdes a negros animados
- ✅ Sistema de animaciones en múltiples capas (CSS puro)
- ✅ Efectos visuales avanzados: ondas de luz, partículas flotantes, pulsos
- ✅ Sidebar interactivo con efectos de brillo y hover
- ✅ Diseño responsive que se adapta a móviles, tablets y desktop
- ✅ Animaciones suaves sin impacto en rendimiento
- ✅ Mensajes de error/éxito visuales y amigables
- ✅ Scrollbar personalizado
- ✅ Formularios con validación en tiempo real
- ✅ Glassmorphism y efectos de blur modernos

### 🛠️ Funcionalidades Técnicas
- ✅ Cliente API modularizado con manejo de errores
- ✅ Sistema de logging con rotación de archivos
- ✅ Logs colorizados en consola para mejor debugging
- ✅ Validación de inputs (email, username, password)
- ✅ Gestión de estado de sesión
- ✅ Health check de la API
- ✅ Manejo de timeouts y errores de conexión

---

## 🏗️ Arquitectura

```
Frontapiprub/
├── app.py                      # Aplicación principal de Streamlit
├── requirements.txt            # Dependencias del proyecto
├── .env                        # Variables de entorno (no versionado)
├── .env.example               # Plantilla de variables de entorno
├── .gitignore                 # Archivos ignorados por Git
├── start.sh                   # Script de inicio rápido
├── README.md                  # Esta documentación
│
├── config/                    # Configuraciones
│   ├── __init__.py
│   └── logger.py              # Sistema de logging
│
├── services/                  # Servicios de la aplicación
│   ├── __init__.py
│   └── api_client.py          # Cliente para consumir la API
│
├── pages/                     # Páginas/Vistas de la aplicación
│   ├── __init__.py
│   ├── login.py               # Página de login
│   ├── register.py            # Página de registro
│   └── dashboard.py           # Dashboard de usuarios
│
├── utils/                     # Utilidades
│   ├── __init__.py
│   └── helpers.py             # Funciones auxiliares
│
└── logs/                      # Directorio de logs (auto-generado)
    └── app.log
```

---

## 🔧 Instalación

### Prerequisitos

- **Python 3.12+** instalado
- **pip** (gestor de paquetes de Python)
- Conexión a internet para instalar dependencias

### Pasos de Instalación

1. **Clonar el repositorio**
```bash
git clone <URL_DEL_REPOSITORIO>
cd Frontapiprub
```

2. **Crear entorno virtual**
```bash
python3 -m venv .venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate
```

3. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

4. **Configurar variables de entorno**
```bash
cp .env.example .env
# Editar .env con tus configuraciones
```

5. **Iniciar la aplicación**
```bash
# Opción 1: Usando el script de inicio
./start.sh

# Opción 2: Manualmente
streamlit run app.py
```

---

## 🚀 Uso

### Inicio Rápido

```bash
./start.sh
```

La aplicación se abrirá automáticamente en tu navegador en `http://localhost:8501`

### Flujo de Usuario

#### 1️⃣ Registro
1. Abre la aplicación
2. Haz clic en **"Registrarse"**
3. Completa el formulario:
   - **Usuario**: mínimo 3 caracteres, solo letras, números y guión bajo
   - **Email**: formato válido (ejemplo@dominio.com)
   - **Contraseña**: mínimo 6 caracteres
4. Confirma tu contraseña
5. Haz clic en **"Registrarse"**

#### 2️⃣ Login
1. Ingresa tu **usuario** y **contraseña**
2. Haz clic en **"Ingresar"**
3. Serás redirigido al dashboard

#### 3️⃣ Dashboard
1. Visualiza tu nombre de usuario en el header
2. Haz clic en **"Cargar Usuarios"** para ver el listado
3. Explora la información de la API
4. Cierra sesión cuando termines

---

## 📡 API Endpoints

La aplicación consume los siguientes endpoints de la API Flask:

| Método | Endpoint | Descripción | Requiere Auth |
|--------|----------|-------------|---------------|
| `GET` | `/` | Información de la API | ❌ No |
| `GET` | `/health` | Health check del servidor | ❌ No |
| `POST` | `/users/register` | Registro de nuevo usuario | ❌ No |
| `POST` | `/users/login` | Login y obtención de JWT | ❌ No |
| `GET` | `/users/` | Listado de usuarios | ✅ Sí (JWT) |

### API Base URL
```
https://flaskapiexample-production.up.railway.app
```

---

## 🔐 Variables de Entorno

Configura estas variables en tu archivo `.env`:

```bash
# API Configuration
API_BASE_URL=https://flaskapiexample-production.up.railway.app
API_TIMEOUT=30

# App Configuration
APP_NAME=FlaskAPI Frontend
SECRET_KEY=your-secret-key-here-change-in-production

# Logging Configuration
LOG_LEVEL=INFO
LOG_FILE=app.log
```

---

## 📊 Logging

El sistema de logging incluye:

- **Logs en consola** con colores para facilitar el debugging
- **Logs en archivo** con rotación automática (máx. 10MB, 5 backups)
- **Niveles configurables**: DEBUG, INFO, WARNING, ERROR, CRITICAL

### Ver logs en tiempo real

```bash
tail -f logs/app.log
```

---

## 🎨 Personalización

### Cambiar Colores del Tema

Edita el archivo `app.py` en la sección de estilos CSS:

```css
:root {
    --primary-green: #10B981;    /* Color verde principal */
    --dark-green: #065F46;       /* Verde oscuro */
    --light-green: #34D399;      /* Verde claro */
    --dark-bg: #1F2937;          /* Fondo oscuro */
    --darker-bg: #111827;        /* Fondo más oscuro */
}
```

### Modificar Validaciones

Edita el archivo `utils/helpers.py`:

- `validate_email()`: Validación de formato de email
- `validate_password()`: Requisitos de contraseña
- `validate_username()`: Requisitos de nombre de usuario

---

## 🧪 Testing

### Probar conexión con la API

```python
from services.api_client import api_client

# Health check
success, data, error = api_client.health_check()
print(f"API Status: {data}")

# Obtener info de la API
success, data, error = api_client.get_api_info()
print(f"API Info: {data}")
```

---

## 🐛 Solución de Problemas

### La aplicación no inicia

```bash
# Verificar que el entorno virtual está activado
which python  # Debe mostrar ruta a .venv/bin/python

# Reinstalar dependencias
pip install -r requirements.txt --force-reinstall
```

### Error de conexión con la API

1. Verifica que la API esté en línea: https://flaskapiexample-production.up.railway.app
2. Revisa tu archivo `.env` para confirmar la `API_BASE_URL`
3. Usa el botón "Verificar Conexión" en la página de login

### Errores de autenticación

- Verifica que el usuario existe (regístralo si es necesario)
- Confirma que la contraseña es correcta
- Revisa los logs en `logs/app.log` para más detalles

---

## 📦 Dependencias Principales

| Librería | Versión | Propósito |
|----------|---------|-----------|
| streamlit | 1.39.0 | Framework web para Python |
| requests | 2.32.3 | Cliente HTTP para consumir APIs |
| python-dotenv | 1.0.1 | Gestión de variables de entorno |
| pyjwt | 2.9.0 | Manejo de tokens JWT |
| colorlog | 6.9.0 | Logging con colores |

### Instalar dependencias adicionales

```bash
pip install <nombre-paquete>
# Actualizar requirements.txt
pip freeze > requirements.txt
```

---

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

---

## 📝 Notas Importantes

- ✅ **NO uses `print()`** - utiliza el logger en su lugar
- ✅ **Secretos en .env** - nunca versiones el archivo `.env`
- ✅ **Manejo de errores** - todos los endpoints tienen try/except
- ✅ **Responsive** - probado en diferentes tamaños de pantalla
- ✅ **Logs detallados** - revisa `logs/app.log` para debugging

---

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver archivo `LICENSE` para más detalles.

---

## 👨‍💻 Autor

Desarrollado con ❤️ para consumir la [FlaskAPIExample](https://github.com/afmirandad/FlaskAPIExample)

**API Backend**: [afmirandad](https://github.com/afmirandad)

---

## 🔗 Links Útiles

- 📚 [Documentación de Streamlit](https://docs.streamlit.io/)
- 🔐 [JWT.io](https://jwt.io/) - Decodificador de JWT
- 🎨 [TailwindCSS Colors](https://tailwindcss.com/docs/customizing-colors) - Paleta de colores usada
- 🐍 [Python Requests](https://requests.readthedocs.io/) - Documentación de requests

---

<div align="center">

**⭐ Si te gustó este proyecto, dale una estrella en GitHub ⭐**

[Reportar Bug](https://github.com/crisveg24/Frontapiprub/issues) • [Solicitar Feature](https://github.com/crisveg24/Frontapiprub/issues)

</div>