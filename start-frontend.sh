#!/bin/bash

# Script per avviare il frontend Angular

echo "🚀 Avvio Frontend Film Recommender System..."
echo ""

# Vai alla directory frontend
cd "$(dirname "$0")/frontend"

# Controlla se node_modules esiste
if [ ! -d "node_modules" ]; then
    echo "⚠️  Dipendenze non trovate. Installazione in corso..."
    npm install
    echo "✅ Dipendenze installate!"
    echo ""
fi

echo "✅ Frontend pronto!"
echo "🌐 Applicazione disponibile su: http://localhost:4200"
echo ""
echo "Premi Ctrl+C per fermare il server"
echo ""

# Avvia il server di sviluppo
ng serve --open
