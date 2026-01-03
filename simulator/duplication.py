import os
import random
from datetime import datetime

class DuplicationSimulator:
    def __init__(self, logger, sandbox_path):
        self.logger = logger
        self.sandbox_path = sandbox_path
        
        # Dossiers cibles pour la duplication
        self.target_dirs = [
            os.path.join(sandbox_path, "fake_desktop"),
            os.path.join(sandbox_path, "fake_documents"),
            os.path.join(sandbox_path, "fake_temp"),
            os.path.join(sandbox_path, "fake_downloads")
        ]
        
        # Créer les dossiers s'ils n'existent pas
        for directory in self.target_dirs:
            if not os.path.exists(directory):
                os.makedirs(directory)
    
    def simulate_duplication(self, original_name="calculator.exe"):
        """Simule la duplication du malware dans plusieurs emplacements"""
        
        self.logger.log("info", "Début de la simulation de duplication", "DUPLICATION")
        
        try:
            duplicate_count = 0
            fake_names = [
                "calc.exe", "calculator.exe", "calc_pro.exe",
                "windows_update.exe", "system_tool.exe",
                "help_center.exe", "support_assistant.exe"
            ]
            
            for target_dir in self.target_dirs:
                # Choisir un nom aléatoire
                fake_name = random.choice(fake_names)
                fake_path = os.path.join(target_dir, fake_name)
                
                # Créer un fichier de simulation
                with open(fake_path, "w") as f:
                    f.write(f"# Simulation de duplication\n")
                    f.write(f"# Original : {original_name}\n")
                    f.write(f"# Emplacement : {target_dir}\n")
                    f.write(f"# Date : {datetime.now()}\n")
                    f.write(f"# Taille simulée : {random.randint(1024, 5120)} KB\n")
                
                duplicate_count += 1
                self.logger.log("info", f"Duplication simulée vers : {fake_path}", "DUPLICATION")
            
            # Créer des fichiers cachés
            hidden_files = [
                ".system_cache.dat",
                "thumbs.db",
                "desktop.ini"
            ]
            
            for hidden_file in hidden_files:
                hidden_path = os.path.join(self.target_dirs[0], hidden_file)
                with open(hidden_path, "w") as f:
                    f.write("# Fichier système caché (simulation)\n")
                
                self.logger.log("info", f"Fichier caché créé : {hidden_path}", "DUPLICATION")
            
            self.logger.log("info", f"Duplication terminée : {duplicate_count} copies créées", "DUPLICATION")
            return duplicate_count
            
        except Exception as e:
            self.logger.log("error", f"Erreur lors de la duplication : {str(e)}", "DUPLICATION")
            return 0