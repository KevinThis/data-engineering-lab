
"""
Configuración centralizada del sistema de logging
"""

import logging
from pathlib import Path

def setup_logging (
    project_root: Path
)-> None:

    """
        Configurar la salida a consola y archivo
    """

    log_directory = project_root / "logs"

    log_direcctory.mkdir(parents=True, exist_ok=True)

    log_file = log_direcctory / "pipeline.log"

    formatter = logging.Formatter(
        "%(asctime)s |"
        "%(levelname)s |"
        "%(name)s |"
        "%(message)s "
    )