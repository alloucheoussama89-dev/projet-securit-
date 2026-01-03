import os
import json
from datetime import datetime

class RansomwareSimulator:
    def __init__(self, logger, sandbox_path):
        self.logger = logger
        self.sandbox_path = sandbox_path
        self.target_folder = os.path.join(sandbox_path, "fake_documents")
    
    def simulate_ransomware(self):
        """Simule un comportement de type ransomware"""
        
        self.logger.log("warning", "Début de la simulation ransomware", "RANSOMWARE")
        
        try:
            # 1. Créer une note de rançon
            ransom_note = f"""ATTENTION !

Vos fichiers ont été verrouillés par un ransomware pédagogique.

Ceci est une SIMULATION dans le cadre d'un projet éducatif.
Aucun fichier n'a réellement été chiffré ou endommagé.

=== INFORMATIONS DE SIMULATION ===
Date : {datetime.now()}
Nombre de fichiers affectés : [SIMULATION]
Clé de déverrouillage : EDUCATIONAL-PROJECT-2024
Contact : aucun (simulation)
Montant demandé : 0 BTC (simulation)

Ce projet a pour but d'étudier le comportement des ransomware
sans causer de dommages réels.
"""
            
            note_path = os.path.join(self.sandbox_path, "README_RANSOMWARE.txt")
            with open(note_path, "w", encoding="utf-8") as f:
                f.write(ransom_note)
            
            self.logger.log("warning", f"Note de rançon créée : {note_path}", "RANSOMWARE")
            
            # 2. Simuler le "verrouillage" de fichiers
            locked_files = []
            
            # Parcourir les fichiers de test
            for root, dirs, files in os.walk(self.target_folder):
                for file in files[:5]:  # Limiter à 5 fichiers pour la démo
                    if file.endswith(".txt"):
                        original_path = os.path.join(root, file)
                        
                        # Simuler le renommage
                        new_name = file + ".locked_simulation"
                        new_path = os.path.join(root, new_name)
                        
                        # En réalité, on ne renomme pas pour garder les fichiers accessibles
                        # On crée juste un fichier de métadonnées
                        lock_info = {
                            "original_file": file,
                            "simulated_locked_name": new_name,
                            "original_path": original_path,
                            "locked_path": new_path,
                            "lock_date": datetime.now().isoformat(),
                            "simulation_key": "EDUCATIONAL-SIMULATION-12345",
                            "is_simulation": True,
                            "note": "Ce fichier n'est PAS réellement chiffré"
                        }
                        
                        locked_files.append(lock_info)
                        
                        # Log de la simulation
                        self.logger.log("warning", f"Fichier marqué comme 'verrouillé' : {file}", "RANSOMWARE")
            
            # 3. Enregistrer les métadonnées du verrouillage
            lock_data = {
                "simulation": True,
                "total_files_locked": len(locked_files),
                "lock_date": datetime.now().isoformat(),
                "decryption_key_simulation": "PROJECT-SECURITY-2024",
                "locked_files": locked_files
            }
            
            lock_file = os.path.join(self.sandbox_path, "ransomware_simulation_data.json")
            with open(lock_file, "w", encoding="utf-8") as f:
                json.dump(lock_data, f, indent=2, ensure_ascii=False)
            
            # 4. Simuler un compte à rebours
            countdown_file = os.path.join(self.sandbox_path, "countdown_simulation.txt")
            with open(countdown_file, "w") as f:
                f.write("=== SIMULATION COMPTE À REBOURS ===\n")
                f.write("Temps restant : 71:59:59\n")
                f.write("Prix initial : 0.5 BTC (simulation)\n")
                f.write("Prix après 72h : 1.0 BTC (simulation)\n")
                f.write("====================================\n")
                f.write("CE N'EST QU'UNE SIMULATION !\n")
            
            self.logger.log("warning", "Simulation ransomware terminée", "RANSOMWARE")
            
            summary = f"""
            === RÉSUMÉ RANSOMWARE SIMULÉ ===
            Fichiers 'verrouillés' : {len(locked_files)}
            Note de rançon : {note_path}
            Fichier de données : {lock_file}
            Compte à rebours : {countdown_file}
            =================================
            """
            self.logger.log("info", summary, "RANSOMWARE")
            
            return lock_data
            
        except Exception as e:
            self.logger.log("error", f"Erreur simulation ransomware : {str(e)}", "RANSOMWARE")
            return None