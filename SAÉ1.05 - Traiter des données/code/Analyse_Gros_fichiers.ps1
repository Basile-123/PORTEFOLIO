Set-Location $PSScriptRoot

Write-Output "--- Etape 1 : Selection du repertoire ---"

$rep_base = python select_folder.py

if (-not [string]::IsNullOrWhiteSpace($rep_base) -and (Test-Path $rep_base)) {
    Write-Output "Repertoire selectionne : $rep_base"
    
    Write-Output "--- Etape 2 : Analyse des fichiers (patience...) ---"
    python scan_files.py "$rep_base"

    Write-Output "--- Etape 3 : Affichage des resultats ---"
    python display_results.py "$rep_base"
    
    Write-Output "Fin du programme."
}
else {
    Write-Output "Aucun repertoire selectionne ou repertoire invalide."
}