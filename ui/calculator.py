import tkinter as tk
from tkinter import ttk

class Calculator:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Super Calculatrice Pro")
        self.window.geometry("300x400")
        self.window.configure(bg="#f0f0f0")
        
        # Message d'accueil (pour légitimité)
        self.label = ttk.Label(
            self.window, 
            text="Calculatrice Professionnelle v1.0",
            font=("Arial", 12),
            background="#f0f0f0"
        )
        self.label.pack(pady=10)
        
        # Affichage
        self.display_var = tk.StringVar()
        self.display = ttk.Entry(
            self.window,
            textvariable=self.display_var,
            font=("Arial", 14),
            justify="right"
        )
        self.display.pack(pady=10, padx=20, fill="x")
        
        # Cadre pour les boutons
        button_frame = ttk.Frame(self.window)
        button_frame.pack(pady=10)
        
        # Boutons
        buttons = [
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            '0', '.', '=', '+',
            'C'
        ]
        
        row = 0
        col = 0
        for button in buttons:
            if button == '=':
                cmd = self.calculate
                bg = "#4CAF50"
            elif button == 'C':
                cmd = self.clear
                bg = "#f44336"
            else:
                cmd = lambda x=button: self.add_to_display(x)
                bg = "#e0e0e0"
            
            btn = tk.Button(
                button_frame,
                text=button,
                width=5,
                height=2,
                command=cmd,
                bg=bg,
                font=("Arial", 10)
            )
            btn.grid(row=row, column=col, padx=2, pady=2)
            
            col += 1
            if col > 3:
                col = 0
                row += 1
        
        # Bouton "À propos" pour plus de légitimité
        about_btn = ttk.Button(
            self.window,
            text="À propos",
            command=self.show_about
        )
        about_btn.pack(pady=10)
        
        # Menu
        menubar = tk.Menu(self.window)
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Nouveau calcul", command=self.clear)
        file_menu.add_separator()
        file_menu.add_command(label="Quitter", command=self.window.quit)
        menubar.add_cascade(label="Fichier", menu=file_menu)
        
        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="Aide", command=self.show_help)
        help_menu.add_command(label="À propos", command=self.show_about)
        menubar.add_cascade(label="Aide", menu=help_menu)
        
        self.window.config(menu=menubar)
    
    def add_to_display(self, value):
        current = self.display_var.get()
        self.display_var.set(current + str(value))
    
    def clear(self):
        self.display_var.set("")
    
    def calculate(self):
        try:
            result = eval(self.display_var.get())
            self.display_var.set(str(result))
        except:
            self.display_var.set("Erreur")
    
    def show_about(self):
        about_window = tk.Toplevel(self.window)
        about_window.title("À propos")
        about_window.geometry("300x200")
        
        text = """Super Calculatrice Pro v1.0
        
Une calculatrice simple et efficace
pour tous vos besoins mathématiques.

Développé par : Étudiant en Cybersécurité
Projet pédagogique - Simulation malware"""
        
        label = ttk.Label(about_window, text=text, justify="left")
        label.pack(pady=20, padx=20)
    
    def show_help(self):
        help_window = tk.Toplevel(self.window)
        help_window.title("Aide")
        help_window.geometry("400x300")
        
        text = """Comment utiliser la calculatrice :
        
1. Cliquez sur les chiffres
2. Utilisez les opérateurs (+, -, *, /)
3. Cliquez sur = pour le résultat
4. C pour effacer

Cette application est un projet pédagogique
de simulation de comportements malware."""
        
        label = ttk.Label(help_window, text=text, justify="left")
        label.pack(pady=20, padx=20)
    
    def run(self):
        self.window.mainloop()