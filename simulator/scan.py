import os
import json
from datetime import datetime

class FileScanSimulator:
    def __init__(self, logger, sandbox_path):
        self.logger = logger
        self.sandbox_path = sandbox_path
        self.documents_path = os.path.join(sandbox_path, "fake_documents")
        
        # Créer des fichiers de test si nécessaire
        self.create_test_files()
    
    def create_test_files(self):
        """Crée des fichiers de test pour la simulation"""
        
        test_files = [
            ("rapport_financier_2024.txt", "Ceci est un rapport financier simulé."),
            ("mots_de_passe.txt", "user: admin, password: ********"),
            ("contrat_confidentiel.pdf.txt", "CONTRAT CONFIDENTIEL - SIMULATION"),
            ("photos_vacances.jpg.txt", "Métadonnées de photo simulées"),
            ("budget_entreprise.xlsx.txt", "Données budgétaires simulées"),
            ("carte_credit.txt", "XXXX-XXXX-XXXX-1234"),
            ("journal_personnel.txt", "Entrées de journal personnelles simulées")
        ]
        
        if not os.path.exists(self.documents_path):
            os.makedirs(self.documents_path)
        
        for filename, content in test_files:
            filepath = os.path.join(self.documents_path, filename)
            if not os.path.exists(filepath):
                with open(filepath, "w", encoding="utf-8") as f:
                    f.write(content)
    
    def simulate_file_scan(self):
        """Simule l'analyse des fichiers utilisateur"""
        
        self.logger.log("info", "Début du scan simulé des fichiers", "SCAN")
        
        try:
            scan_results = {
                "scan_date": datetime.now().isoformat(),
                "total_files": 0,
                "sensitive_files": [],
                "file_types": {},
                "largest_files": []
            }
            
            # Parcourir les fichiers de test
            for root, dirs, files in os.walk(self.documents_path):
                for file in files:
                    filepath = os.path.join(root, file)
                    
                    # Informations sur le fichier
                    stat_info = os.stat(filepath)
                    scan_results["total_files"] += 1
                    
                    # Détecter les fichiers "sensibles"
                    sensitive_keywords = ["mot de passe", "credit", "contrat", "confidentiel", "budget", "financier"]
                    file_lower = file.lower()
                    
                    is_sensitive = any(keyword in file_lower for keyword in sensitive_keywords)
                    
                    if is_sensitive:
                        scan_results["sensitive_files"].append({
                            "filename": file,
                            "path": filepath,
                            "size": stat_info.st_size,
                            "last_modified": datetime.fromtimestamp(stat_info.st_mtime).isoformat(),
                            "sensitive_reason": "Contient des informations potentiellement sensibles"
                        })
                    
                    # Statistiques par type
                    file_ext = os.path.splitext(file)[1].lower()
                    if file_ext:
                        scan_results["file_types"][file_ext] = scan_results["file_types"].get(file_ext, 0) + 1
                    
                    # Fichiers les plus gros
                    scan_results["largest_files"].append({
                        "filename": file,
                        "size": stat_info.st_size
                    })
            
            # Trier les fichiers par taille
            scan_results["largest_files"].sort(key=lambda x: x["size"], reverse=True)
            scan_results["largest_files"] = scan_results["largest_files"][:5]
            
            # Enregistrer les résultats
            results_file = os.path.join(self.sandbox_path, "scan_results.json")
            with open(results_file, "w", encoding="utf-8") as f:
                json.dump(scan_results, f, indent=2, ensure_ascii=False)
            
            # Log des résultats
            self.logger.log("info", f"Scan terminé : {scan_results['total_files']} fichiers analysés", "SCAN")
            self.logger.log("info", f"Fichiers sensibles détectés : {len(scan_results['sensitive_files'])}", "SCAN")
            
            for sensitive in scan_results["sensitive_files"][:3]:  # Log les 3 premiers
                self.logger.log("warning", f"Fichier sensible : {sensitive['filename']}", "SCAN")
            
            return scan_results
            
        except Exception as e:
            self.logger.log("error", f"Erreur lors du scan : {str(e)}", "SCAN")
            return None