@echo off
REM Script pour lancer le test UDataTable V3 (Windows)

echo 🧪 Lancement du test UDataTable V3...
echo.

REM Activer l'environnement virtuel si présent
if exist .venv\Scripts\activate.bat (
    call .venv\Scripts\activate.bat
)

REM Lancer le test
python tests\test_datatable_v3.py

echo.
echo ✅ Test terminé
pause
