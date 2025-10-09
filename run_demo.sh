#!/bin/bash

# Script de lancement de la démo KivyUI

echo "🎨 Lancement de la démo KivyUI..."
echo ""

# Vérifier si l'environnement virtuel existe
if [ ! -d ".venv" ]; then
    echo "❌ Environnement virtuel non trouvé"
    echo "Création de l'environnement virtuel..."
    python3 -m venv .venv
fi

# Activer l'environnement virtuel
echo "✅ Activation de l'environnement virtuel..."
source .venv/bin/activate

# Installer les dépendances si nécessaire
if ! python -c "import kivy" 2>/dev/null; then
    echo "📦 Installation des dépendances..."
    pip install -e .
fi

# Lancer la démo
echo "🚀 Démarrage de la démo..."
echo ""
python main.py
