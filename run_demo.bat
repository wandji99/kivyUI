@echo off
REM Script de lancement de la démo KivyUI pour Windows

echo 🎨 Lancement de la démo KivyUI...
echo.

REM Vérifier si l'environnement virtuel existe
if not exist ".venv" (
    echo ❌ Environnement virtuel non trouvé
    echo Création de l'environnement virtuel...
    python -m venv .venv
)

REM Activer l'environnement virtuel
echo ✅ Activation de l'environnement virtuel...
call .venv\Scripts\activate.bat

REM Installer les dépendances si nécessaire
python -c "import kivy" 2>nul
if errorlevel 1 (
    echo 📦 Installation des dépendances...
    pip install -e .
)

REM Lancer la démo
echo 🚀 Démarrage de la démo...
echo.
python main.py

pause
