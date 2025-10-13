#!/bin/bash

# Script de lancement du test UButton V2
# Usage: ./run_test_ubutton_v2.sh

echo "🎨 Lancement du test UButton V2..."
echo ""

# Activer l'environnement virtuel si présent
if [ -d ".venv" ]; then
    echo "📦 Activation de l'environnement virtuel..."
    source .venv/bin/activate
fi

# Lancer le test
echo "🚀 Démarrage de l'application de test..."
python tests/test_ubutton_v2.py

echo ""
echo "✅ Test terminé"
