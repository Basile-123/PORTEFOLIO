import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'libs'))

import json
from pathlib import Path

TAILLE_MINI_MIB = 10
NB_MAXI_FICHIERS = 100

def get_files_recursively(base_path):
    """Retourne une liste de [chemin_str, taille_int]"""
    results = []
    base = Path(base_path)
    
    if not base.exists():
        return []

    for file in base.rglob('*'):
        if file.is_file():
            try:
                size = file.stat().st_size
                if size > TAILLE_MINI_MIB * 1024 * 1024:
                    results.append([str(file.resolve()), size])
            except PermissionError:
                pass
    return results

def sort_files(file_list):
    """Tri decroissant sur la taille (index 1)"""
    return sorted(file_list, key=lambda x: x[1], reverse=True)

def filter_top_files(file_list, limit):
    """Slice pour garder les N premiers"""
    return file_list[:limit]

def save_json(data, filename="resultats.json"):
    """Sauvegarde en JSON en gerant les antislashs via la lib json standard"""
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)
        print(f"Fichier JSON genere : {filename}")
    except Exception as e:
        print(f"Erreur JSON: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        rep_base = sys.argv[1]
    else:
        rep_base = "." 

    print(f"Analyse de : {rep_base}")
    files = get_files_recursively(rep_base)
    sorted_files = sort_files(files)
    top_files = filter_top_files(sorted_files, NB_MAXI_FICHIERS)
    save_json(top_files)