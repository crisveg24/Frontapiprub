"""
API Client Module
Maneja todas las peticiones HTTP a la API Flask
"""
import os
import requests
from typing import Dict, Optional, Tuple
from dotenv import load_dotenv
from config.logger import setup_logger

# Cargar variables de entorno
load_dotenv()

# Configuración
API_BASE_URL = os.getenv("API_BASE_URL", "https://flaskapiexample-production.up.railway.app")
API_TIMEOUT = int(os.getenv("API_TIMEOUT", "30"))

# Logger
logger = setup_logger(__name__)


class APIClient:
    """Cliente para interactuar con la API Flask"""
    
    def __init__(self):
        self.base_url = API_BASE_URL
        self.timeout = API_TIMEOUT
        logger.info(f"APIClient inicializado con base_url: {self.base_url}")
    
    def _make_request(
        self,
        method: str,
        endpoint: str,
        data: Optional[Dict] = None,
        token: Optional[str] = None
    ) -> Tuple[bool, Optional[Dict], Optional[str]]:
        """
        Realiza una petición HTTP genérica
        
        Args:
            method: Método HTTP (GET, POST, etc.)
            endpoint: Endpoint de la API
            data: Datos a enviar (para POST)
            token: Token JWT para autenticación
        
        Returns:
            Tupla (success, response_data, error_message)
        """
        url = f"{self.base_url}{endpoint}"
        headers = {"Content-Type": "application/json"}
        
        if token:
            headers["Authorization"] = f"Bearer {token}"
        
        try:
            logger.info(f"Realizando {method} request a {url}")
            if data:
                logger.debug(f"Datos enviados: {data}")
            
            response = requests.request(
                method=method,
                url=url,
                json=data,
                headers=headers,
                timeout=self.timeout
            )
            
            logger.info(f"Respuesta recibida con status code: {response.status_code}")
            
            # Intentar parsear JSON
            try:
                response_data = response.json()
            except ValueError:
                response_data = {"message": response.text}
            
            # Verificar si fue exitoso
            if response.status_code in [200, 201]:
                logger.info(f"Request exitoso a {endpoint}")
                return True, response_data, None
            else:
                error_msg = response_data.get("message", "Error desconocido")
                logger.warning(f"Request fallido: {response.status_code} - {error_msg}")
                return False, response_data, error_msg
                
        except requests.exceptions.Timeout:
            error_msg = "La petición ha excedido el tiempo de espera"
            logger.error(f"Timeout en {url}")
            return False, None, error_msg
            
        except requests.exceptions.ConnectionError:
            error_msg = "No se pudo conectar con el servidor"
            logger.error(f"ConnectionError en {url}")
            return False, None, error_msg
            
        except requests.exceptions.RequestException as e:
            error_msg = f"Error en la petición: {str(e)}"
            logger.error(f"RequestException en {url}: {e}")
            return False, None, error_msg
    
    def health_check(self) -> Tuple[bool, Optional[Dict], Optional[str]]:
        """
        Verifica el estado de la API
        
        Returns:
            Tupla (success, response_data, error_message)
        """
        logger.info("Ejecutando health check")
        return self._make_request("GET", "/health")
    
    def get_api_info(self) -> Tuple[bool, Optional[Dict], Optional[str]]:
        """
        Obtiene información de la API
        
        Returns:
            Tupla (success, response_data, error_message)
        """
        logger.info("Obteniendo información de la API")
        return self._make_request("GET", "/")
    
    def register_user(
        self,
        username: str,
        email: str,
        password: str
    ) -> Tuple[bool, Optional[Dict], Optional[str]]:
        """
        Registra un nuevo usuario
        
        Args:
            username: Nombre de usuario
            email: Email del usuario
            password: Contraseña
        
        Returns:
            Tupla (success, response_data, error_message)
        """
        logger.info(f"Registrando usuario: {username} ({email})")
        data = {
            "username": username,
            "email": email,
            "password": password
        }
        return self._make_request("POST", "/users/register", data=data)
    
    def login_user(
        self,
        username: str,
        password: str
    ) -> Tuple[bool, Optional[Dict], Optional[str]]:
        """
        Inicia sesión y obtiene JWT
        
        Args:
            username: Nombre de usuario
            password: Contraseña
        
        Returns:
            Tupla (success, response_data, error_message)
        """
        logger.info(f"Intentando login para usuario: {username}")
        data = {
            "username": username,
            "password": password
        }
        return self._make_request("POST", "/users/login", data=data)
    
    def get_users(self, token: str) -> Tuple[bool, Optional[Dict], Optional[str]]:
        """
        Obtiene listado de usuarios (requiere autenticación)
        
        Args:
            token: Token JWT de autenticación
        
        Returns:
            Tupla (success, response_data, error_message)
        """
        logger.info("Obteniendo listado de usuarios")
        return self._make_request("GET", "/users/", token=token)


# Instancia global del cliente
api_client = APIClient()
