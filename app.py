import os
import sys
import threading
import time
from datetime import datetime

# Ajout des dossiers au path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.join(os.path.dirname(__file__), 'simulator'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'ui'))

from simulator import Logger
from simulator.persistence import PersistenceSimulator
from simulator.duplication import DuplicationSimulator
from simulator.scan import FileScanSimulator
from simulator.ransom_sim import RansomwareSimulator
from simulator.propagation import PropagationSimulator
from ui.calculator import Calculator

class MalwareSimulationApp:
    def __init__(self):
        # Configuration des chemins
        self.current_dir = os.path.dirname(os.path.abspath(__file__))
        self.sandbox_path = os.path.join(self.current_dir, "sandbox")
        
        # Initialiser le logger
        self.logger = Logger()
        
        # Initialiser les simulateurs
        self.persistence_sim = PersistenceSimulator(self.logger, self.sandbox_path)
        self.duplication_sim = DuplicationSimulator(self.logger, self.sandbox_path)
        self.scan_sim = FileScanSimulator(self.logger, self.sandbox_path)
        self.ransom_sim = RansomwareSimulator(self.logger, self.sandbox_path)
        self.propagation_sim = PropagationSimulator(self.logger, self.sandbox_path)
        
        # Interface utilisateur
        self.calculator = Calculator()
        
        # État de la simulation
        self.simulation_active = False
        
    def start_simulation(self):
        """Démarre toutes les simulations en arrière-plan"""
        
        self.simulation_active = True
        self.logger.log("info", "=== DÉMARRAGE DE LA SIMULATION MALWARE ===", "SYSTEM")
        self.logger.log("info", f"Dossier sandbox : {self.sandbox_path}", "SYSTEM")
        self.logger.log("info", f"Log file : {self.logger.get_log_path()}", "SYSTEM")
        
        # Simulation de persistance
        self.logger.log("info", "Phase 1/5 : Simulation de persistance", "SYSTEM")
        self.persistence_sim.simulate_persistence(sys.argv[0])
        time.sleep(1)
        
        # Simulation de duplication
        self.logger.log("info", "Phase 2/5 : Simulation de duplication", "SYSTEM")
        self.duplication_sim.simulate_duplication("calculator.exe")
        time.sleep(1)
        
        # Simulation de scan
        self.logger.log("info", "Phase 3/5 : Simulation de scan de fichiers", "SYSTEM")
        self.scan_sim.simulate_file_scan()
        time.sleep(1)
        
        # Simulation ransomware
        self.logger.log("info", "Phase 4/5 : Simulation ransomware", "SYSTEM")
        self.ransom_sim.simulate_ransomware()
        time.sleep(1)
        
        # Simulation de propagation
        self.logger.log("info", "Phase 5/5 : Simulation de propagation", "SYSTEM")
        self.propagation_sim.simulate_propagation()
        
        self.logger.log("info", "=== SIMULATION TERMINÉE ===", "SYSTEM")
        self.logger.log("info", "L'application légitime (calculatrice) reste fonctionnelle", "SYSTEM")
        
    def run(self):
        """Exécute l'application"""
        
        # Démarrer la simulation dans un thread séparé
        simulation_thread = threading.Thread(target=self.start_simulation)
        simulation_thread.daemon = True  # Le thread s'arrête quand le programme principal s'arrête
        simulation_thread.start()
        
        # Démarrer l'interface utilisateur
        print("\n" + "="*60)
        print("PROJET PÉDAGOGIQUE - SIMULATION MALWARE")
        print("="*60)
        print("L'application légitime (calculatrice) démarre...")
        print("La simulation s'exécute en arrière-plan.")
        print(f"Consultez les logs dans : {self.logger.get_log_path()}")
        print("="*60 + "\n")
        
        # Message de sécurité
        security_notice = """
        ⚠️  AVERTISSEMENT - PROJET PÉDAGOGIQUE ⚠️
        
        Cette application simule des comportements malveillants
        dans un environnement contrôlé pour des fins éducatives.
        
        Aucun dommage réel n'est causé au système.
        Toutes les actions sont limitées au dossier 'sandbox/'.
        
        Objectifs pédagogiques :
        1. Comprendre les mécanismes des malwares
        2. Analyser les comportements suspects
        3. Apprendre les techniques de détection
        """
        
        print(security_notice)
        
        # Démarrer la calculatrice
        self.calculator.run()

def main():
    """Fonction principale"""
    
    # Vérification de l'environnement
    if not os.path.exists("sandbox"):
        os.makedirs("sandbox")
        os.makedirs("sandbox/fake_documents")
        os.makedirs("sandbox/fake_desktop")
        os.makedirs("sandbox/fake_startup")
        os.makedirs("sandbox/fake_temp")
        print("[INFO] Dossiers sandbox créés.")
    
    # Créer l'application
    app = MalwareSimulationApp()
    
    try:
        app.run()
    except KeyboardInterrupt:
        print("\n\n[INFO] Application interrompue par l'utilisateur.")
        sys.exit(0)
    except Exception as e:
        print(f"\n[ERREUR] {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()