import os
import shutil
from datetime import datetime

class PersistenceSimulator:
    def __init__(self, logger, sandbox_path):
        self.logger = logger
        self.sandbox_path = sandbox_path
        self.startup_path = os.path.join(sandbox_path, "fake_startup")
        
        # Créer le dossier fake_startup s'il n'existe pas
        if not os.path.exists(self.startup_path):
            os.makedirs(self.startup_path)
    
    def simulate_persistence(self, current_executable):
        """Simule l'ajout aux programmes de démarrage"""
        
        self.logger.log("info", "Début de la simulation de persistance", "PERSISTENCE")
        
        try:
            # 1. Copie simulée dans le dossier de démarrage
            fake_exe_name = f"calculator_backup_{datetime.now().strftime('%H%M%S')}.exe"
            fake_exe_path = os.path.join(self.startup_path, fake_exe_name)
            
            # Simuler la copie en créant un fichier texte à la place d'un exécutable
            with open(fake_exe_path, "w") as f:
                f.write(f"# Simulation de l'exécutable\n")
                f.write(f"# Original : {current_executable}\n")
                f.write(f"# Copié le : {datetime.now()}\n")
            
            self.logger.log("info", f"Exécutable simulé copié vers : {fake_exe_path}", "PERSISTENCE")
            
            # 2. Simulation d'une entrée de registre (fichier texte)
            reg_simulation_path = os.path.join(self.startup_path, "registry_simulation.reg")
            with open(reg_simulation_path, "w") as f:
                f.write("Windows Registry Editor Version 5.00\n\n")
                f.write("[HKEY_CURRENT_USER\\Software\\Microsoft\\Windows\\CurrentVersion\\Run]\n")
                f.write(f'"CalculatorPro" = "{fake_exe_path}"\n')
            
            self.logger.log("info", "Entrée de registre simulée créée", "PERSISTENCE")
            
            # 3. Simulation de service Windows (fichier de configuration)
            service_sim_path = os.path.join(self.startup_path, "service_config.txt")
            with open(service_sim_path, "w") as f:
                f.write("# Simulation de configuration de service Windows\n")
                f.write("Service Name: CalculatorService\n")
                f.write("Display Name: Calculator Background Service\n")
                f.write("Image Path: {}\n".format(fake_exe_path))
                f.write("Start Type: Auto\n")
                f.write("Description: Provides calculator functionality\n")
            
            self.logger.log("info", "Service Windows simulé configuré", "PERSISTENCE")
            
            # Récapitulatif
            summary = f"""
            === RÉSUMÉ PERSISTANCE SIMULÉE ===
            1. Copie dans le démarrage : {fake_exe_path}
            2. Entrée registre : {reg_simulation_path}
            3. Service Windows : {service_sim_path}
            ===================================
            """
            self.logger.log("info", summary, "PERSISTENCE")
            
            return True
            
        except Exception as e:
            self.logger.log("error", f"Erreur lors de la simulation : {str(e)}", "PERSISTENCE")
            return False