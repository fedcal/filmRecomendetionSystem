"""
Modelli Pydantic per request/response API
"""
from pydantic import BaseModel, Field
from typing import List, Optional


class RecommendationRequest(BaseModel):
    """Request model per ottenere raccomandazioni"""
    numPeople: int = Field(ge=1, le=20, description="Numero di persone che guarderanno il film")
    eveningType: str = Field(description="Tipo di serata (romantic, action, family, horror, comedy, drama)")
    genres: List[str] = Field(description="Lista di generi preferiti")
    minRating: Optional[float] = Field(default=6.0, ge=0, le=10, description="Rating minimo (IMDB/TMDB)")
    minYear: Optional[int] = Field(default=1990, description="Anno minimo di uscita")
    maxRuntime: Optional[int] = Field(default=180, description="Durata massima in minuti")


class MovieRecommendation(BaseModel):
    """Model per singola raccomandazione film"""
    id: str
    title: str
    overview: str
    genres: str
    voteAverage: float
    imdbRating: Optional[float]
    runtime: Optional[float]
    releaseDate: str
    posterPath: Optional[str]
    cast: Optional[str]
    director: Optional[str]
    score: float = Field(description="Score interno di raccomandazione")


class RecommendationResponse(BaseModel):
    """Response model con lista raccomandazioni"""
    recommendations: List[MovieRecommendation]
    totalFound: int = Field(description="Numero totale di film trovati prima del limit a 10")


class GenresResponse(BaseModel):
    """Response con lista generi disponibili"""
    genres: List[str]


class StatsResponse(BaseModel):
    """Response con statistiche dataset"""
    totalMovies: int
    totalGenres: int
    avgRating: float
    avgRuntime: float
    yearRange: dict
