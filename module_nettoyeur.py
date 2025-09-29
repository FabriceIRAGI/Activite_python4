import os
import time

class FileCleaner:
    def __init__(self, directory):
        """
        Initialise le nettoyeur de fichiers avec le répertoire spécifié.
        
        :param directory: Le chemin du répertoire à nettoyer.
        """
        self.directory = directory

    def clean_old_files(self, age_in_days):
        """
        Supprime les fichiers dans le répertoire qui sont plus vieux que l'âge spécifié.
        
        :param age_in_days: L'âge en jours au-delà duquel les fichiers seront supprimés.
        """
        # Temps actuel
        current_time = time.time()
        
        # Convertir l'âge en secondes
        age_in_seconds = age_in_days * 86400
        
        # Vérifier si le répertoire existe
        if not os.path.exists(self.directory):
            print(f"Le répertoire '{self.directory}' n'existe pas.")
            return
        
        # Parcourir les fichiers dans le répertoire
        for filename in os.listdir(self.directory):
            file_path = os.path.join(self.directory, filename)
            
            # Vérifier si c'est un fichier
            if os.path.isfile(file_path):
                file_age = current_time - os.path.getmtime(file_path)
                
                # Si le fichier est plus vieux que l'âge spécifié, le supprimer
                if file_age > age_in_seconds:
                    os.remove(file_path)
                    print(f"Fichier supprimé: {filename}")
        
        print("Nettoyage terminé.")

# Exemple d'utilisation
if __name__ == "__main__":
    directory_to_clean = input("Entrez le chemin du dossier à nettoyer: ")
    age_limit = int(input("Entrez l'âge des fichiers à supprimer (en jours): "))
    
    cleaner = FileCleaner(directory_to_clean)
    cleaner.clean_old_files(age_limit)
