@echo off
REM Script de lancement du test UPopover V2 (Windows)
REM Usage: run_test_upopover_v2.bat

echo 🎯 Lancement du test UPopover V2...
echo.

REM Activer l'environnement virtuel si présent
if exist ".venv\Scripts\activate.bat" (
    echo 📦 Activation de l'environnement virtuel...
    call .venv\Scripts\activate.bat
)

REM Lancer le test
echo 🚀 Démarrage de l'application de test...
python tests\test_upopover_v2.py

echo.
echo ✅ Test terminé
pause
