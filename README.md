# 🎬 Film Recommender System

<div align="center">

![Film Recommender](https://img.shields.io/badge/Film-Recommender-purple?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.9+-blue?style=for-the-badge&logo=python)
![Angular](https://img.shields.io/badge/Angular-21-red?style=for-the-badge&logo=angular)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109-green?style=for-the-badge&logo=fastapi)

Un sistema di raccomandazione film intelligente che suggerisce il film perfetto in base al numero di persone, al tipo di serata e ai generi preferiti.

[Demo](#-come-utilizzare-il-sistema) • [Installazione](#-installazione) • [Features](#-funzionalità-implementate) • [API](#-api-documentation)

</div>

---

## 📋 Indice

- [Descrizione](#-descrizione)
- [Architettura](#%EF%B8%8F-architettura)
- [Installazione](#-installazione)
- [Come Utilizzare il Sistema](#-come-utilizzare-il-sistema)
- [Funzionalità Implementate](#-funzionalità-implementate)
- [API Documentation](#-api-documentation)
- [Dataset](#-dataset)
- [Funzionalità Future](#-funzionalità-future-potenziali)
- [Tecnologie Utilizzate](#-tecnologie-utilizzate)
- [Repository](#-repository)

---

## 🎯 Descrizione

Il **Film Recommender System** è un'applicazione web moderna che aiuta gli utenti a trovare il film perfetto per ogni occasione. Attraverso un'interfaccia intuitiva e accattivante, il sistema:

- 📊 Analizza oltre **1 milione di film** dal dataset TMDB
- 🎭 Suggerisce film basati su **numero di persone**, **tipo di serata** e **generi preferiti**
- ⭐ Utilizza **rating IMDB e TMDB** per garantire qualità
- 🎨 Offre un'**interfaccia moderna** e responsive
- 🚀 Fornisce raccomandazioni **in tempo reale**

---

## 🏗️ Architettura

```
┌─────────────────────────────────────────────────────────────┐
│                    Frontend (Angular 21)                     │
│  ┌─────────────────────────────────────────────────────┐   │
│  │  • Form di ricerca interattivo                      │   │
│  │  • Visualizzazione card film con poster            │   │
│  │  • Filtri avanzati (rating, anno, durata)          │   │
│  │  • Design moderno e responsive                      │   │
│  └─────────────────────────────────────────────────────┘   │
└────────────────────────┬────────────────────────────────────┘
                         │ HTTP REST API
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                    Backend (FastAPI)                         │
│  ┌─────────────────────────────────────────────────────┐   │
│  │  • Motore di raccomandazione intelligente           │   │
│  │  • Algoritmo di scoring pesato                      │   │
│  │  • API RESTful documentata (OpenAPI)                │   │
│  │  • CORS configurato per Angular                     │   │
│  └─────────────────────────────────────────────────────┘   │
└────────────────────────┬────────────────────────────────────┘
                         │ Pandas
                         ▼
┌─────────────────────────────────────────────────────────────┐
│               Dataset TMDB (1M+ film)                        │
│  • 28 colonne con metadati completi                         │
│  • Rating IMDB e TMDB                                       │
│  • Cast, registi, generi                                   │
│  • Poster e informazioni produzione                        │
└─────────────────────────────────────────────────────────────┘
```

---

## 🚀 Installazione

### Prerequisiti

- **Python 3.9+**
- **Node.js 18+** e **npm**
- **Angular CLI 21+**

### 1. Clone del Repository

```bash
git clone https://github.com/fedcal/filmRecomendetionSystem.git
cd filmRecomendetionSystem
```

### 2. Setup Backend (Python/FastAPI)

```bash
# Vai nella directory backend
cd backend

# Crea ambiente virtuale
python -m venv venv

# Attiva l'ambiente virtuale
# Su Linux/Mac:
source venv/bin/activate
# Su Windows:
# venv\Scripts\activate

# Installa le dipendenze
pip install -r requirements.txt

# Avvia il server FastAPI
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

Il backend sarà disponibile su: `http://localhost:8000`
Documentazione API interattiva: `http://localhost:8000/docs`

### 3. Setup Frontend (Angular)

```bash
# Apri un nuovo terminale e vai nella directory frontend
cd frontend

# Installa le dipendenze
npm install

# Avvia il server di sviluppo
ng serve
```

Il frontend sarà disponibile su: `http://localhost:4200`

---

## 🎮 Come Utilizzare il Sistema

### Passo 1: Configura le Preferenze

1. **Seleziona il numero di persone** che guarderanno il film (1-20)
2. **Scegli il tipo di serata**:
   - 🌹 Serata Romantica
   - ⚡ Serata Adrenalinica
   - 👨‍👩‍👧‍👦 Serata in Famiglia
   - 😱 Serata da Brividi
   - 😄 Serata Divertente
   - 🎭 Serata Riflessiva
   - 😌 Serata Relax
   - 🔥 Serata Intensa

3. **Seleziona i generi preferiti** (multipli):
   - Action, Adventure, Animation, Comedy, Crime, Documentary, Drama, Family, Fantasy, History, Horror, Music, Mystery, Romance, Science Fiction, Thriller, War, Western, e molti altri

### Passo 2: Filtri Avanzati (Opzionale)

Espandi la sezione "Filtri Avanzati" per personalizzare ulteriormente:
- ⭐ **Rating minimo**: 0-10 (default: 6.0)
- 📅 **Anno minimo**: 1950-2025 (default: 2000)
- ⏱️ **Durata massima**: 60-240 minuti (default: 180)

### Passo 3: Ottieni Raccomandazioni

Clicca sul pulsante **"🔍 Trova Film"** e il sistema analizzerà il dataset per fornirti i 10 film più adatti!

### Risultati

Ogni film mostrato include:
- 🖼️ **Poster** ad alta risoluzione
- ⭐ **Rating** (IMDB e TMDB)
- 📅 **Anno di uscita**
- ⏱️ **Durata**
- 🎭 **Generi**
- 📝 **Trama**
- 🎬 **Regista**
- 📊 **Match score** personalizzato

---

## ✨ Funzionalità Implementate

### Frontend (Angular)
- ✅ Form interattivo e user-friendly
- ✅ Selezione multipla generi con chips dinamici
- ✅ Filtri avanzati con slider
- ✅ Visualizzazione card film con design moderno
- ✅ Loading spinner durante la ricerca
- ✅ Scroll automatico ai risultati
- ✅ Design responsive (mobile, tablet, desktop)
- ✅ Gradient UI moderno con animazioni
- ✅ Error handling con messaggi utente

### Backend (FastAPI)
- ✅ API RESTful con documentazione automatica
- ✅ Sistema di scoring intelligente basato su:
  - Matching generi (30%)
  - Rating medio (20-50% in base al numero di persone)
  - Popolarità (20-50% in base al numero di persone)
  - Numero di voti (20%)
- ✅ Filtri multipli: rating, anno, durata, generi
- ✅ Suggerimenti generi basati sul tipo serata
- ✅ CORS configurato per sviluppo
- ✅ Logging strutturato
- ✅ Preprocessing dataset ottimizzato

### Algoritmo di Raccomandazione
- ✅ **Adattamento al gruppo**: Più persone → preferenza per film popolari
- ✅ **Arricchimento generi**: Suggerimenti automatici basati sul tipo serata
- ✅ **Qualità garantita**: Filtro minimo 100 voti per evitare film oscuri
- ✅ **Normalizzazione metriche**: Score 0-1 per confronto equo
- ✅ **Multi-criteri**: Combina rating, popolarità e match generi

---

## 📡 API Documentation

### Endpoints Disponibili

#### `POST /api/recommend`
Ottiene raccomandazioni film personalizzate.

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
      "title": "La La Land",
      "overview": "...",
      "genres": "Romance, Comedy, Drama",
      "voteAverage": 7.9,
      "imdbRating": 8.0,
      "runtime": 128,
      "releaseDate": "2016-12-09",
      "posterPath": "/path.jpg",
      "cast": "Ryan Gosling, Emma Stone...",
      "director": "Damien Chazelle",
      "score": 0.87
    }
  ],
  "totalFound": 245
}
```

#### `GET /api/genres`
Restituisce tutti i generi disponibili.

#### `GET /api/stats`
Statistiche sul dataset (numero film, rating medio, etc.).

#### `GET /api/evening-types`
Lista tipi di serata con descrizioni e generi suggeriti.

**Documentazione interattiva completa:** `http://localhost:8000/docs`

---

## 📊 Dataset

**Fonte:** [TMDB Movies Dataset (Kaggle)](https://www.kaggle.com/datasets/alanvourch/tmdb-movies-daily-updates)

**Caratteristiche:**
- **Film totali:** 1.144.550
- **Dimensione:** ~670 MB
- **Formato:** CSV UTF-8

**Colonne principali:**
- `id`, `title`, `overview`, `genres`
- `vote_average`, `vote_count`, `imdb_rating`, `imdb_votes`
- `release_date`, `runtime`, `budget`, `revenue`
- `cast`, `director`, `writers`, `producers`
- `poster_path`, `production_companies`, `production_countries`

---

## 🔮 Funzionalità Future Potenziali

<details>
<summary>Clicca per espandere le funzionalità pianificate</summary>

### Filtri Avanzati
- Filtro per lingua originale
- Filtro per paese di produzione
- Preferenze per decade specifica

### Personalizzazione
- Profili utente con storico
- Blacklist/Whitelist attori e registi
- Marcatura "Film già visti"

### Informazioni Dettagliate
- Integrazione trailer YouTube
- Link diretti a piattaforme streaming
- Informazioni budget e incassi

### Raccomandazioni Avanzate
- Collaborative filtering
- Sistema di feedback (like/dislike)
- Raccomandazioni "Film simili"

### Social
- Condivisione liste film
- Votazione di gruppo
- Export PDF raccomandazioni

### Analytics
- Dashboard statistiche personali
- Cronologia ricerche
- Generi più visti

</details>

---

## 🛠️ Tecnologie Utilizzate

### Backend
- **FastAPI** - Web framework moderno per API
- **Python 3.9+** - Linguaggio di programmazione
- **Pandas** - Data manipulation e analysis
- **Numpy** - Calcoli numerici
- **Scikit-learn** - Machine learning utilities
- **Uvicorn** - ASGI server
- **Pydantic** - Data validation

### Frontend
- **Angular 21** - Framework web
- **TypeScript** - Superset di JavaScript
- **SCSS** - CSS preprocessor
- **RxJS** - Reactive programming

### Dataset
- **TMDB** - The Movie Database

---

## 📦 Repository

**GitHub:** [https://github.com/fedcal/filmRecomendetionSystem](https://github.com/fedcal/filmRecomendetionSystem)

---

## 👨‍💻 Sviluppo

### Test Backend
```bash
cd backend
pytest tests/ -v
```

### Build Frontend
```bash
cd frontend
ng build --configuration production
```

### Linting
```bash
# Frontend
ng lint

# Backend
flake8 src/
```

---

## 📄 Licenza

Questo progetto è rilasciato sotto licenza MIT.

---

## 🙏 Credits

- Dataset: [TMDB Movies Daily Updates](https://www.kaggle.com/datasets/alanvourch/tmdb-movies-daily-updates)
- Poster Images: [The Movie Database (TMDB)](https://www.themoviedb.org/)

---

<div align="center">

**Made with ❤️ using Angular & FastAPI**

⭐ Se ti piace questo progetto, lascia una stella su GitHub!

</div>
