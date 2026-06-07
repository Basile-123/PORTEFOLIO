import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'libs'))

from PyQt5.QtWidgets import QApplication, QFileDialog
from pathlib import Path

def selectionner_dossier():
    app = QApplication(sys.argv)
    dossier = QFileDialog.getExistingDirectory(None, "Selectionnez un repertoire à analyser")
    
    if dossier:
        p = Path(dossier).resolve()
        print(p)
    
if __name__ == "__main__":
    selectionner_dossier()