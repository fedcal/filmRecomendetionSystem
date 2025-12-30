"""
Motore di raccomandazione film
"""
import pandas as pd
import numpy as np
from typing import List, Dict
import logging

logger = logging.getLogger(__name__)


class FilmRecommender:
    """Sistema di raccomandazione film basato su filtri e scoring"""

    # Mapping tipo serata -> generi suggeriti
    EVENING_TYPE_MAPPING = {
        'romantic': ['Romance', 'Drama', 'Comedy'],
        'action': ['Action', 'Adventure', 'Thriller', 'Science Fiction'],
        'family': ['Family', 'Animation', 'Adventure', 'Comedy'],
        'horror': ['Horror', 'Thriller', 'Mystery'],
        'comedy': ['Comedy', 'Romance'],
        'drama': ['Drama', 'History', 'Biography', 'War'],
        'relaxing': ['Comedy', 'Animation', 'Family', 'Romance'],
        'intense': ['Thriller', 'Crime', 'Mystery', 'War']
    }

    # Peso per il numero di persone (più persone = preferenza per film più universali)
    PEOPLE_WEIGHT = {
        1: {'popularity_weight': 0.2, 'rating_weight': 0.5},
        2: {'popularity_weight': 0.3, 'rating_weight': 0.4},
        range(3, 5): {'popularity_weight': 0.4, 'rating_weight': 0.3},
        range(5, 100): {'popularity_weight': 0.5, 'rating_weight': 0.2}
    }

    def __init__(self, df: pd.DataFrame):
        """
        Inizializza il recommender con il dataset

        Args:
            df: DataFrame pandas con i dati dei film
        """
        self.df = df.copy()

    def recommend(
        self,
        num_people: int,
        evening_type: str,
        genres: List[str],
        min_rating: float = 6.0,
        min_year: int = 1990,
        max_runtime: int = 180
    ) -> List[Dict]:
        """
        Genera raccomandazioni basate sui parametri

        Args:
            num_people: Numero di persone
            evening_type: Tipo di serata
            genres: Lista generi preferiti dall'utente
            min_rating: Rating minimo
            min_year: Anno minimo
            max_runtime: Durata massima in minuti

        Returns:
            Lista di dizionari con le raccomandazioni
        """
        logger.info(f"Generazione raccomandazioni: people={num_people}, type={evening_type}, genres={genres}")

        # Step 1: Filtraggio base
        filtered_df = self._apply_filters(min_rating, min_year, max_runtime)

        # Step 2: Arricchisci generi con suggerimenti basati sul tipo serata
        enriched_genres = self._enrich_genres(genres, evening_type)

        # Step 3: Filtra per generi
        filtered_df = self._filter_by_genres(filtered_df, enriched_genres)

        if len(filtered_df) == 0:
            logger.warning("Nessun film trovato con i filtri specificati")
            return []

        # Step 4: Calcola score
        scored_df = self._calculate_score(filtered_df, num_people, enriched_genres)

        # Step 5: Ordina per score e prendi top 10
        top_movies = scored_df.nlargest(10, 'recommendation_score')

        # Step 6: Converti in formato output
        recommendations = self._format_results(top_movies)

        logger.info(f"Trovati {len(filtered_df)} film, restituiti top {len(recommendations)}")

        return recommendations, len(filtered_df)

    def _apply_filters(self, min_rating: float, min_year: int, max_runtime: int) -> pd.DataFrame:
        """Applica filtri base al dataset"""
        df = self.df.copy()

        # Filtra per rating (usa il massimo tra IMDB e TMDB)
        df['max_rating'] = df[['vote_average', 'imdb_rating']].max(axis=1)
        df = df[df['max_rating'] >= min_rating]

        # Filtra per anno
        df = df[df['year'] >= min_year]

        # Filtra per runtime
        df = df[(df['runtime'] > 0) & (df['runtime'] <= max_runtime)]

        # Rimuovi film con troppo pochi voti (< 100)
        df = df[df['vote_count'] >= 100]

        return df

    def _enrich_genres(self, user_genres: List[str], evening_type: str) -> List[str]:
        """
        Arricchisce i generi utente con suggerimenti basati sul tipo serata

        Args:
            user_genres: Generi selezionati dall'utente
            evening_type: Tipo di serata

        Returns:
            Lista di generi arricchita
        """
        enriched = set(user_genres)

        # Aggiungi generi suggeriti dal tipo serata
        if evening_type in self.EVENING_TYPE_MAPPING:
            suggested_genres = self.EVENING_TYPE_MAPPING[evening_type]
            enriched.update(suggested_genres)

        return list(enriched)

    def _filter_by_genres(self, df: pd.DataFrame, genres: List[str]) -> pd.DataFrame:
        """
        Filtra film che contengono almeno uno dei generi specificati

        Args:
            df: DataFrame da filtrare
            genres: Lista generi da cercare

        Returns:
            DataFrame filtrato
        """
        if not genres:
            return df

        # Crea una maschera per ogni genere
        mask = pd.Series([False] * len(df), index=df.index)

        for genre in genres:
            genre_mask = df['genres'].str.contains(genre, case=False, na=False, regex=False)
            mask = mask | genre_mask

        return df[mask]

    def _calculate_score(self, df: pd.DataFrame, num_people: int, genres: List[str]) -> pd.DataFrame:
        """
        Calcola score di raccomandazione per ogni film

        Args:
            df: DataFrame con film filtrati
            num_people: Numero persone
            genres: Lista generi da favorire

        Returns:
            DataFrame con colonna 'recommendation_score'
        """
        df = df.copy()

        # Normalizza metriche (0-1)
        df['norm_rating'] = df['max_rating'] / 10.0
        df['norm_popularity'] = (df['popularity'] - df['popularity'].min()) / (
            df['popularity'].max() - df['popularity'].min() + 0.001
        )
        df['norm_votes'] = np.log1p(df['vote_count']) / np.log1p(df['vote_count'].max() + 1)

        # Calcola bonus generi (quanti generi richiesti ha il film)
        df['genre_match_bonus'] = df['genres'].apply(
            lambda x: sum(1 for g in genres if g in str(x)) / max(len(genres), 1)
        )

        # Ottieni pesi basati sul numero persone
        weights = self._get_weights_for_people(num_people)

        # Calcola score finale
        df['recommendation_score'] = (
            df['norm_rating'] * weights['rating_weight'] +
            df['norm_popularity'] * weights['popularity_weight'] +
            df['norm_votes'] * 0.2 +
            df['genre_match_bonus'] * 0.3
        )

        return df

    def _get_weights_for_people(self, num_people: int) -> Dict[str, float]:
        """Ottiene pesi per lo scoring basati sul numero di persone"""
        if num_people == 1:
            return self.PEOPLE_WEIGHT[1]
        elif num_people == 2:
            return self.PEOPLE_WEIGHT[2]
        elif 3 <= num_people < 5:
            return self.PEOPLE_WEIGHT[range(3, 5)]
        else:
            return self.PEOPLE_WEIGHT[range(5, 100)]

    def _format_results(self, df: pd.DataFrame) -> List[Dict]:
        """
        Formatta risultati per l'output API

        Args:
            df: DataFrame con i film raccomandati

        Returns:
            Lista di dizionari con i dati formattati
        """
        results = []

        for _, row in df.iterrows():
            movie = {
                'id': str(row['id']),
                'title': str(row['title']),
                'overview': str(row['overview']) if pd.notna(row['overview']) else '',
                'genres': str(row['genres']) if pd.notna(row['genres']) else '',
                'voteAverage': float(row['vote_average']) if pd.notna(row['vote_average']) else 0.0,
                'imdbRating': float(row['imdb_rating']) if pd.notna(row['imdb_rating']) else None,
                'runtime': float(row['runtime']) if pd.notna(row['runtime']) else None,
                'releaseDate': str(row['release_date'].date()) if pd.notna(row['release_date']) else '',
                'posterPath': str(row['poster_path']) if pd.notna(row['poster_path']) else None,
                'cast': str(row['cast'])[:200] if pd.notna(row['cast']) else None,  # Limita lunghezza
                'director': str(row['director']) if pd.notna(row['director']) else None,
                'score': float(row['recommendation_score'])
            }
            results.append(movie)

        return results
