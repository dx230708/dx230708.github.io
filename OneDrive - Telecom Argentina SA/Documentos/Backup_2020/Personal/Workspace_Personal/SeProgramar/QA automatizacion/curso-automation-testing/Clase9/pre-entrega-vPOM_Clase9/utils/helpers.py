import os

def asegurar_carpeta_reportes():
    """Asegura que exista la carpeta para reportes y capturas."""
    if not os.path.exists("reports"):
        os.makedirs("reports")