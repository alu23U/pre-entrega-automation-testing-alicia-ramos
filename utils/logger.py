import logging
import os
from datetime import datetime

os.makedirs("logs", exist_ok=True)

fecha = datetime.now().strftime("%d%m%Y_%H%M%S")
archivo_log = f"logs/log_{fecha}.log"

logging.basicConfig(
    filename=archivo_log,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    force=True
)


logger = logging.getLogger("preentrega")