"""
Modulo per caricare e preprocessare il dataset TMDB
"""
import pandas as pd
import logging
from pathlib import Path

logger = logging.getLogger(__name__)


class DataLoader:
    """Caricatore e gestore del dataset TMDB"""

    def __init__(self, csv_path: str = "../TMDB_all_movies.csv"):
        self.csv_path = csv_path
        self.df = None
        self.genres_set = set()

    def load_data(self) -> pd.DataFrame:
        """
        Carica il dataset CSV e applica preprocessing di base

        Returns:
            DataFrame con i dati preprocessati
        """
        logger.info(f"Caricamento dataset da {self.csv_path}")

        # Leggi CSV
        self.df = pd.read_csv(self.csv_path, low_memory=False)

        logger.info(f"Dataset caricato: {len(self.df)} film")

        # Preprocessing
        self._preprocess_data()

        return self.df

    def _preprocess_data(self):
        """Preprocessing del dataset"""

        # Converti colonne numeriche
        self.df['vote_average'] = pd.to_numeric(self.df['vote_average'], errors='coerce')
        self.df['imdb_rating'] = pd.to_numeric(self.df['imdb_rating'], errors='coerce')
        self.df['runtime'] = pd.to_numeric(self.df['runtime'], errors='coerce')
        self.df['vote_count'] = pd.to_numeric(self.df['vote_count'], errors='coerce')
        self.df['popularity'] = pd.to_numeric(self.df['popularity'], errors='coerce')

        # Converti release_date in datetime e estrai anno
        self.df['release_date'] = pd.to_datetime(self.df['release_date'], errors='coerce')
        self.df['year'] = self.df['release_date'].dt.year

        # Rimuovi film senza titolo o con status non 'Released'
        self.df = self.df[self.df['status'] == 'Released']
        self.df = self.df[self.df['title'].notna()]

        # Gestisci generi mancanti
        self.df['genres'] = self.df['genres'].fillna('')

        # Estrai tutti i generi unici
        self._extract_genres()

        # Rimuovi duplicati basati su title + year
        self.df = self.df.drop_duplicates(subset=['title', 'year'], keep='first')

        logger.info(f"Preprocessing completato: {len(self.df)} film validi")
        logger.info(f"Generi trovati: {len(self.genres_set)}")

    def _extract_genres(self):
        """Estrae tutti i generi unici dal dataset"""
        for genres_str in self.df['genres'].dropna():
            if genres_str:
                genres_list = [g.strip() for g in str(genres_str).split(',')]
                self.genres_set.update(genres_list)

        # Rimuovi stringhe vuote
        self.genres_set.discard('')

    def get_genres(self) -> list:
        """
        Restituisce lista di tutti i generi disponibili

        Returns:
            Lista di generi ordinata alfabeticamente
        """
        return sorted(list(self.genres_set))

    def get_stats(self) -> dict:
        """
        Calcola statistiche sul dataset

        Returns:
            Dizionario con statistiche
        """
        return {
            'totalMovies': len(self.df),
            'totalGenres': len(self.genres_set),
            'avgRating': float(self.df['vote_average'].mean()),
            'avgRuntime': float(self.df['runtime'].mean()),
            'yearRange': {
                'min': int(self.df['year'].min()) if self.df['year'].notna().any() else 0,
                'max': int(self.df['year'].max()) if self.df['year'].notna().any() else 0
            }
        }
