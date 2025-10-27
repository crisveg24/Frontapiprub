"""
Pages package
"""
from .login import render_login_page
from .register import render_register_page
from .dashboard import render_dashboard_page

__all__ = [
    'render_login_page',
    'render_register_page',
    'render_dashboard_page'
]
