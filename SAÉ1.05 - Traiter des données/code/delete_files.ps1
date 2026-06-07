Write-Output "Script PowerShell pour supprimer des fichiers"
Write-Output "Attention cette suppression est definitive..."
$reponse = Read-Host "Veuillez confirmer la suppression de tous ces fichiers: (OUI)"
if ($reponse -eq "OUI") {
    $confirmation = Read-Host "Etes-vous bien certain(e) ? (OUI)"
    if ($confirmation -eq "OUI") {
        Remove-Item -Path "C:\Users\adile\Downloads\WindsurfUserSetup-x64-1.12.39.exe" -Force
        Remove-Item -Path "C:\Users\adile\Downloads\jellyfin_10.11.4_windows-x64.exe" -Force
        Remove-Item -Path "C:\Users\adile\Downloads\stacher-7.1.4-setup.exe" -Force
        Remove-Item -Path "C:\Users\adile\Downloads\habit-tracker-v1_0_0.apk" -Force
        Remove-Item -Path "C:\Users\adile\Downloads\application-e28360fd-b900-45cf-995b-eb0d4d0fa168.apk" -Force
        Remove-Item -Path "C:\Users\adile\Downloads\WannaCry__Tout_a_change.mp4" -Force
        Remove-Item -Path "C:\Users\adile\Downloads\node-v24.11.1-x64.msi" -Force
        Remove-Item -Path "C:\Users\adile\Downloads\Disk Drill Professional 4.5.616.0 Multilingual (x64) [PeskTop.com]\Disk Drill Professional 4.5.616.0 Multilingual (x64) [PeskTop.com]\Setup.exe" -Force
        Remove-Item -Path "C:\Users\adile\Downloads\ipscan-3.9.3-setup.exe" -Force
        Remove-Item -Path "C:\Users\adile\Downloads\staying whimsy at grown age.mp4" -Force
    } else {
        Write-Output "Operation annulee..."
    }
} else {
    Write-Output "Operation annulee..."
}