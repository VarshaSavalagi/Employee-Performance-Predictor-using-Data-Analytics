import os

def create_folders():
    folders = [
        "data/synthetic",
        "data/processed",
        "outputs/plots",
        "outputs/reports",
        "outputs/predictions",
        "models"
    ]
    
    for folder in folders:
        os.makedirs(folder, exist_ok=True)