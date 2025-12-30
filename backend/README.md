# Backend - Film Recommender System

Backend Python per il sistema di raccomandazione film basato su FastAPI.

## Installazione

```bash
# Creare ambiente virtuale
python -m venv venv

# Attivare ambiente virtuale
# Linux/Mac:
source venv/bin/activate
# Windows:
# venv\Scripts\activate

# Installare dipendenze
pip install -r requirements.txt
```

## Esecuzione

```bash
# Dalla directory backend
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

Il server sarà disponibile su `http://localhost:8000`

Documentazione API interattiva: `http://localhost:8000/docs`

## Struttura

```
backend/
├── src/
│   ├── main.py              # Entry point FastAPI
│   ├── recommender.py       # Logica raccomandazione
│   ├── models.py            # Modelli Pydantic
│   └── data_loader.py       # Caricamento dataset
├── tests/
│   └── test_recommender.py  # Test unitari
└── requirements.txt         # Dipendenze Python
```

## API Endpoints

### POST /api/recommend
Ottiene raccomandazioni film basate sulle preferenze utente.

**Request Body:**
```json
{
  "numPeople": 2,
  "eveningType": "romantic",
  "genres": ["Romance", "Comedy"],
  "minRating": 6.0,
  "minYear": 2000,
  "maxRuntime": 150
}
```

**Response:**
```json
{
  "recommendations": [
    {
      "id": "123",
      "title": "Film Title",
      "overview": "Description...",
      "genres": "Romance, Comedy",
      "voteAverage": 7.5,
      "imdbRating": 7.8,
      "runtime": 120,
      "releaseDate": "2020-01-01",
      "posterPath": "/path.jpg",
      "cast": "Actor 1, Actor 2",
      "director": "Director Name"
    }
  ]
}
```

### GET /api/genres
Restituisce la lista di tutti i generi disponibili nel dataset.

### GET /api/stats
Restituisce statistiche sul dataset (numero film, generi più comuni, etc.)

## Testing

```bash
pytest tests/ -v
```

## Algoritmo di Raccomandazione

Il sistema utilizza un approccio basato su:
1. **Filtri obbligatori**: generi, rating minimo, anno, durata
2. **Scoring pesato**:
   - Rating IMDB/TMDB (40%)
   - Popolarità (30%)
   - Numero di voti (20%)
   - Match generi multipli (10%)
3. **Ordinamento** per score decrescente
4. **Selezione top 10** risultati
