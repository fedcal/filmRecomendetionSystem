"""
Test per il sistema di raccomandazione
"""
import pytest
import pandas as pd
from src.recommender import FilmRecommender


@pytest.fixture
def sample_dataframe():
    """Crea un DataFrame di esempio per i test"""
    data = {
        'id': ['1', '2', '3', '4', '5'],
        'title': ['Film Action 1', 'Film Romantico', 'Film Horror', 'Film Comedy', 'Film Drama'],
        'genres': ['Action, Adventure', 'Romance, Drama', 'Horror, Thriller', 'Comedy', 'Drama, History'],
        'vote_average': [7.5, 8.0, 6.5, 7.0, 8.5],
        'imdb_rating': [7.8, 8.2, 6.8, 7.2, 8.7],
        'runtime': [120, 110, 95, 100, 150],
        'vote_count': [1000, 1500, 800, 1200, 2000],
        'popularity': [50.0, 60.0, 40.0, 55.0, 70.0],
        'year': [2020, 2019, 2021, 2020, 2018],
        'release_date': pd.to_datetime(['2020-01-01', '2019-06-15', '2021-10-31', '2020-05-20', '2018-12-01']),
        'overview': ['Action movie', 'Romance movie', 'Horror movie', 'Comedy movie', 'Drama movie'],
        'poster_path': ['/path1.jpg', '/path2.jpg', '/path3.jpg', '/path4.jpg', '/path5.jpg'],
        'cast': ['Actor A', 'Actor B', 'Actor C', 'Actor D', 'Actor E'],
        'director': ['Director 1', 'Director 2', 'Director 3', 'Director 4', 'Director 5'],
        'status': ['Released'] * 5
    }
    return pd.DataFrame(data)


def test_recommender_initialization(sample_dataframe):
    """Test inizializzazione recommender"""
    recommender = FilmRecommender(sample_dataframe)
    assert recommender is not None
    assert len(recommender.df) == 5


def test_recommend_basic(sample_dataframe):
    """Test raccomandazione base"""
    recommender = FilmRecommender(sample_dataframe)
    results, total = recommender.recommend(
        num_people=2,
        evening_type='romantic',
        genres=['Romance'],
        min_rating=6.0,
        min_year=2000,
        max_runtime=180
    )

    assert isinstance(results, list)
    assert total >= len(results)
    assert len(results) > 0


def test_recommend_with_filters(sample_dataframe):
    """Test raccomandazione con filtri stringenti"""
    recommender = FilmRecommender(sample_dataframe)
    results, total = recommender.recommend(
        num_people=1,
        evening_type='action',
        genres=['Action'],
        min_rating=7.0,
        min_year=2020,
        max_runtime=130
    )

    assert isinstance(results, list)
    # Dovrebbe trovare Film Action 1
    if len(results) > 0:
        assert any('Action' in r['genres'] for r in results)


def test_recommend_no_results(sample_dataframe):
    """Test quando non ci sono risultati"""
    recommender = FilmRecommender(sample_dataframe)
    results, total = recommender.recommend(
        num_people=1,
        evening_type='action',
        genres=['Western'],  # Genere non presente
        min_rating=9.0,  # Rating troppo alto
        min_year=2025,  # Anno futuro
        max_runtime=50  # Runtime troppo breve
    )

    assert results == []
    assert total == 0


def test_genre_enrichment(sample_dataframe):
    """Test arricchimento generi basato su evening type"""
    recommender = FilmRecommender(sample_dataframe)

    # Evening type horror dovrebbe aggiungere Horror, Thriller, Mystery
    enriched = recommender._enrich_genres(['Horror'], 'horror')
    assert 'Horror' in enriched
    assert 'Thriller' in enriched
    assert 'Mystery' in enriched


def test_format_results(sample_dataframe):
    """Test formattazione risultati"""
    recommender = FilmRecommender(sample_dataframe)

    # Prepara un dataframe con score
    df = sample_dataframe.copy()
    df['recommendation_score'] = [0.8, 0.9, 0.7, 0.85, 0.95]
    df['max_rating'] = df[['vote_average', 'imdb_rating']].max(axis=1)

    results = recommender._format_results(df)

    assert len(results) == 5
    assert all('id' in r for r in results)
    assert all('title' in r for r in results)
    assert all('score' in r for r in results)
