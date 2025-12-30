"""
FastAPI Application - Film Recommender System
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import logging
from contextlib import asynccontextmanager

from .models import (
    RecommendationRequest,
    RecommendationResponse,
    MovieRecommendation,
    GenresResponse,
    StatsResponse
)
from .data_loader import DataLoader
from .recommender import FilmRecommender

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Variabili globali per dataset e recommender
data_loader = None
recommender = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Gestione startup e shutdown dell'applicazione"""
    # Startup
    global data_loader, recommender
    logger.info("Avvio applicazione...")

    try:
        # Carica dataset
        data_loader = DataLoader()
        df = data_loader.load_data()

        # Inizializza recommender
        recommender = FilmRecommender(df)

        logger.info("Applicazione pronta!")

    except Exception as e:
        logger.error(f"Errore durante l'inizializzazione: {e}")
        raise

    yield

    # Shutdown
    logger.info("Shutdown applicazione...")


# Crea app FastAPI
app = FastAPI(
    title="Film Recommender API",
    description="API per raccomandazioni film personalizzate",
    version="1.0.0",
    lifespan=lifespan
)

# Configura CORS per permettere richieste dal frontend Angular
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],  # URL frontend Angular
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "status": "ok",
        "message": "Film Recommender API is running",
        "version": "1.0.0"
    }


@app.post("/api/recommend", response_model=RecommendationResponse)
async def get_recommendations(request: RecommendationRequest):
    """
    Genera raccomandazioni film basate sulle preferenze utente

    Args:
        request: Oggetto con parametri di ricerca

    Returns:
        Lista di 10 film raccomandati

    Raises:
        HTTPException: Se si verificano errori durante la generazione
    """
    try:
        logger.info(f"Richiesta raccomandazioni: {request.model_dump()}")

        # Valida evening type
        valid_evening_types = ['romantic', 'action', 'family', 'horror', 'comedy', 'drama', 'relaxing', 'intense']
        if request.eveningType not in valid_evening_types:
            raise HTTPException(
                status_code=400,
                detail=f"eveningType deve essere uno tra: {', '.join(valid_evening_types)}"
            )

        # Genera raccomandazioni
        recommendations, total_found = recommender.recommend(
            num_people=request.numPeople,
            evening_type=request.eveningType,
            genres=request.genres,
            min_rating=request.minRating,
            min_year=request.minYear,
            max_runtime=request.maxRuntime
        )

        # Converti in modelli Pydantic
        movie_models = [MovieRecommendation(**movie) for movie in recommendations]

        return RecommendationResponse(
            recommendations=movie_models,
            totalFound=total_found
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Errore nella generazione raccomandazioni: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Errore interno: {str(e)}")


@app.get("/api/genres", response_model=GenresResponse)
async def get_genres():
    """
    Restituisce la lista di tutti i generi disponibili nel dataset

    Returns:
        Lista di generi ordinata alfabeticamente
    """
    try:
        genres = data_loader.get_genres()
        return GenresResponse(genres=genres)

    except Exception as e:
        logger.error(f"Errore nel recupero generi: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/stats", response_model=StatsResponse)
async def get_stats():
    """
    Restituisce statistiche sul dataset

    Returns:
        Statistiche generali (numero film, generi, rating medio, etc.)
    """
    try:
        stats = data_loader.get_stats()
        return StatsResponse(**stats)

    except Exception as e:
        logger.error(f"Errore nel recupero statistiche: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/evening-types")
async def get_evening_types():
    """
    Restituisce i tipi di serata disponibili con descrizioni

    Returns:
        Dizionario con tipi di serata e generi associati
    """
    return {
        "eveningTypes": [
            {
                "value": "romantic",
                "label": "Serata Romantica",
                "description": "Film perfetti per una serata romantica a due",
                "suggestedGenres": ["Romance", "Drama", "Comedy"]
            },
            {
                "value": "action",
                "label": "Serata Adrenalinica",
                "description": "Film d'azione e avventura mozzafiato",
                "suggestedGenres": ["Action", "Adventure", "Thriller", "Science Fiction"]
            },
            {
                "value": "family",
                "label": "Serata in Famiglia",
                "description": "Film adatti a tutta la famiglia",
                "suggestedGenres": ["Family", "Animation", "Adventure", "Comedy"]
            },
            {
                "value": "horror",
                "label": "Serata da Brividi",
                "description": "Film horror e thriller per i più coraggiosi",
                "suggestedGenres": ["Horror", "Thriller", "Mystery"]
            },
            {
                "value": "comedy",
                "label": "Serata Divertente",
                "description": "Commedie per ridere e rilassarsi",
                "suggestedGenres": ["Comedy", "Romance"]
            },
            {
                "value": "drama",
                "label": "Serata Riflessiva",
                "description": "Drammi intensi e storie coinvolgenti",
                "suggestedGenres": ["Drama", "History", "Biography", "War"]
            },
            {
                "value": "relaxing",
                "label": "Serata Relax",
                "description": "Film leggeri per rilassarsi",
                "suggestedGenres": ["Comedy", "Animation", "Family", "Romance"]
            },
            {
                "value": "intense",
                "label": "Serata Intensa",
                "description": "Thriller e misteri che tengono col fiato sospeso",
                "suggestedGenres": ["Thriller", "Crime", "Mystery", "War"]
            }
        ]
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
