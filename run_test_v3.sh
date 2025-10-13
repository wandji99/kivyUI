#!/bin/bash
# Script pour lancer le test UDataTable V3

echo "🧪 Lancement du test UDataTable V3..."
echo ""

# Activer l'environnement virtuel si présent
if [ -d ".venv" ]; then
    source .venv/bin/activate
fi

# Lancer le test
python3 tests/test_datatable_v3.py

echo ""
echo "✅ Test terminé"
