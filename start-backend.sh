#!/bin/bash

# Script per avviare il backend FastAPI

echo "🚀 Avvio Backend Film Recommender System..."
echo ""

# Vai alla directory backend
cd "$(dirname "$0")/backend"

# Controlla se esiste l'ambiente virtuale
if [ ! -d "venv" ]; then
    echo "⚠️  Ambiente virtuale non trovato. Creazione in corso..."
    python -m venv venv
    echo "✅ Ambiente virtuale creato!"
    echo ""
fi

# Attiva l'ambiente virtuale
echo "📦 Attivazione ambiente virtuale..."
source venv/bin/activate

# Installa/aggiorna dipendenze
echo "📥 Installazione dipendenze..."
pip install -r requirements.txt --quiet

echo ""
echo "✅ Backend pronto!"
echo "🌐 Server disponibile su: http://localhost:8000"
echo "📚 Documentazione API: http://localhost:8000/docs"
echo ""
echo "Premi Ctrl+C per fermare il server"
echo ""

# Avvia il server
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
