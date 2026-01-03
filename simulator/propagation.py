import os
import json
import random
from datetime import datetime

class PropagationSimulator:
    def __init__(self, logger, sandbox_path):
        self.logger = logger
        self.sandbox_path = sandbox_path
    
    def simulate_propagation(self):
        """Simule la propagation du malware"""
        
        self.logger.log("info", "Début de la simulation de propagation", "PROPAGATION")
        
        try:
            # Créer un graphe de propagation simulé
            propagation_graph = {
                "nodes": [],
                "edges": [],
                "infection_paths": []
            }
            
            # Nœuds (machines simulées)
            nodes = [
                {"id": "PC_01", "type": "Utilisateur", "os": "Windows 10", "infected": True},
                {"id": "PC_02", "type": "Serveur", "os": "Windows Server 2019", "infected": False},
                {"id": "PC_03", "type": "Utilisateur", "os": "Windows 11", "infected": True},
                {"id": "NAS_01", "type": "Stockage", "os": "Linux", "infected": False},
                {"id": "PC_04", "type": "Admin", "os": "Windows 10", "infected": True},
            ]
            
            propagation_graph["nodes"] = nodes
            
            # Arêtes (connexions)
            edges = [
                {"from": "PC_01", "to": "PC_02", "type": "Réseau local", "success": True},
                {"from": "PC_01", "to": "NAS_01", "type": "Partage", "success": False},
                {"from": "PC_03", "to": "PC_04", "type": "USB", "success": True},
                {"from": "PC_04", "to": "PC_02", "type": "RDP", "success": True},
            ]
            
            propagation_graph["edges"] = edges
            
            # Chemins d'infection simulés
            infection_paths = [
                {
                    "path_id": "PATH_001",
                    "steps": [
                        "Infection initiale (PC_01) via pièce jointe",
                        "Exploration du réseau local",
                        "Tentative de connexion à PC_02",
                        "Connexion réussie via SMB",
                        "Copie sur PC_02",
                        "Exécution sur PC_02"
                    ],
                    "success_rate": "75%",
                    "time_simulation": "2 heures"
                }
            ]
            
            propagation_graph["infection_paths"] = infection_paths
            
            # Simulation de propagation par USB
            usb_devices = [
                {"name": "USB_Kingston_16GB", "infected": True, "files_copied": 3},
                {"name": "USB_Sandisk_32GB", "infected": False, "files_copied": 0},
                {"name": "DisqueExterne_1TB", "infected": True, "files_copied": 5},
            ]
            
            propagation_graph["usb_propagation"] = usb_devices
            
            # Simulation de propagation réseau
            network_scan = {
                "hosts_discovered": 12,
                "vulnerable_hosts": 3,
                "successful_infections": 2,
                "ports_scanned": [445, 3389, 22, 80],
                "protocols_used": ["SMB", "RDP", "SSH"]
            }
            
            propagation_graph["network_scan"] = network_scan
            
            # Enregistrer le graphe
            graph_file = os.path.join(self.sandbox_path, "propagation_graph.json")
            with open(graph_file, "w", encoding="utf-8") as f:
                json.dump(propagation_graph, f, indent=2, ensure_ascii=False)
            
            # Créer un rapport de propagation
            report = f"""
            === RAPPORT DE PROPAGATION SIMULÉ ===
            Machines dans le réseau : {len(nodes)}
            Machines infectées : {sum(1 for n in nodes if n['infected'])}
            Taux d'infection : {(sum(1 for n in nodes if n['infected']) / len(nodes)) * 100:.1f}%
            Connexions tentées : {len(edges)}
            Connexions réussies : {sum(1 for e in edges if e['success'])}
            Dispositifs USB infectés : {sum(1 for u in usb_devices if u['infected'])}
            =====================================
            """
            
            self.logger.log("info", report, "PROPAGATION")
            self.logger.log("info", f"Graphe de propagation enregistré : {graph_file}", "PROPAGATION")
            
            return propagation_graph
            
        except Exception as e:
            self.logger.log("error", f"Erreur simulation propagation : {str(e)}", "PROPAGATION")
            return None