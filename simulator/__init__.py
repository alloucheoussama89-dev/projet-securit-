import logging
import os
from datetime import datetime

class Logger:
    def __init__(self):
        # Création du dossier logs s'il n'existe pas
        if not os.path.exists("logs"):
            os.makedirs("logs")
        
        # Configuration du logging
        log_file = f"logs/activity_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
        
        logging.basicConfig(
            level=logging.INFO,
            format='[%(asctime)s] [%(levelname)s] %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S',
            handlers=[
                logging.FileHandler(log_file),
                logging.StreamHandler()
            ]
        )
        
        self.logger = logging.getLogger("MalwareSimulator")
        self.log_file = log_file
    
    def log(self, level, message, module=""):
        if module:
            message = f"[{module}] {message}"
        
        if level == "info":
            self.logger.info(message)
        elif level == "warning":
            self.logger.warning(message)
        elif level == "error":
            self.logger.error(message)
        elif level == "debug":
            self.logger.debug(message)
    
    def get_log_path(self):
        return self.log_file