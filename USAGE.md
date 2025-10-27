# 🎯 Guía Rápida de Uso

## Para Usuarios Nuevos

### 1. Primera Vez - Registro
```
1. Abre http://localhost:8501
2. Haz clic en "📝 Registrarse"
3. Completa:
   - Usuario: miusuario123
   - Email: micorreo@ejemplo.com
   - Contraseña: mipass123 (mínimo 6 caracteres)
   - Confirmar Contraseña: mipass123
4. Clic en "✅ Registrarse"
5. Espera la confirmación y redirección automática
```

### 2. Login
```
1. Ingresa tu usuario y contraseña
2. Clic en "🚀 Ingresar"
3. Accederás al dashboard automáticamente
```

### 3. Dashboard - Ver Usuarios
```
1. En el dashboard, haz clic en "🔄 Cargar Usuarios"
2. Verás una lista de todos los usuarios registrados
3. Cada usuario muestra:
   - Avatar
   - Nombre de usuario
   - ID
   - Email
   - Fecha de creación
```

### 4. Cerrar Sesión
```
1. Haz clic en "🚪 Cerrar Sesión" (esquina superior derecha)
2. Regresarás a la página de login
```

---

## Características Especiales

### ✅ Validaciones Automáticas

**Usuario:**
- ✔️ Mínimo 3 caracteres
- ✔️ Solo letras, números y guión bajo (_)
- ✔️ Máximo 50 caracteres

**Email:**
- ✔️ Formato válido: usuario@dominio.com

**Contraseña:**
- ✔️ Mínimo 6 caracteres
- ✔️ Debe coincidir en confirmación

### 🎨 Interfaz Amigable

- 💚 **Colores**: Degradados verdes a negros
- 📱 **Responsive**: Funciona en móvil, tablet y desktop
- ✨ **Animaciones**: Transiciones suaves
- 🎯 **UX**: Mensajes claros y amigables

### 🔒 Seguridad

- 🔐 JWT para autenticación
- 🚨 Redirección automática si el token expira
- 🛡️ Validaciones tanto en frontend como backend

---

## Casos de Uso Comunes

### Caso 1: Registro Fallido - Email Inválido
```
Entrada: email sin @
Error: "El formato del email no es válido"
Solución: Usa formato correcto (ejemplo@dominio.com)
```

### Caso 2: Login Fallido - Credenciales Incorrectas
```
Entrada: Usuario o contraseña incorrectos
Error: "No se pudo iniciar sesión: Credenciales incorrectas"
Solución: Verifica tu usuario y contraseña o regístrate
```

### Caso 3: Token Expirado
```
Escenario: Sesión antigua
Error: "Tu sesión ha expirado"
Acción: Redirección automática al login
Solución: Inicia sesión nuevamente
```

### Caso 4: API No Disponible
```
Escenario: Servidor caído
Error: "No se pudo conectar con el servidor"
Solución: 
  1. Verifica conexión a internet
  2. Usa "Verificar Conexión" en login
  3. Espera y reintenta
```

---

## Tips de Desarrollador

### Ver Logs en Tiempo Real
```bash
# Terminal 1 - App corriendo
./start.sh

# Terminal 2 - Ver logs
tail -f logs/app.log
```

### Probar API Manualmente
```bash
# Health check
curl https://flaskapiexample-production.up.railway.app/health

# Info de la API
curl https://flaskapiexample-production.up.railway.app/

# Registro
curl -X POST https://flaskapiexample-production.up.railway.app/users/register \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser","email":"test@test.com","password":"test123"}'

# Login
curl -X POST https://flaskapiexample-production.up.railway.app/users/login \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser","password":"test123"}'
```

### Cambiar Puerto de Streamlit
```bash
streamlit run app.py --server.port 8080
```

### Modo Debug
```bash
# En .env cambiar:
LOG_LEVEL=DEBUG

# Reiniciar la app para ver logs detallados
```

---

## Atajos de Teclado (Streamlit)

- `Ctrl/Cmd + R` - Recargar la app
- `Ctrl/Cmd + K` - Limpiar caché
- `F11` - Pantalla completa

---

## Contacto y Soporte

Si encuentras algún problema:
1. Revisa los logs: `logs/app.log`
2. Verifica la conexión con la API
3. Consulta el README.md completo
4. Abre un issue en GitHub

---

¡Disfruta usando la aplicación! 🚀
